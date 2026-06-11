# -*- coding: utf-8 -*-
"""
Thin pipeline — dispatches to exec-loaded symbols.

Beniget sees only load_symbol() calls here; the actual def-use graph
for all Data Flow Testing metrics lives inside bugexec/src/*.src.
"""

from bugexec.loader import load_symbol


def run(payload):
    """
    Execute the main pipeline via runtime-loaded modules.

    :param payload: dict with optional keys: amount, user
    :return: result dict
    """
    amount = payload.get('amount', 0)
    user   = payload.get('user', 'anon')

    # All symbols resolved at runtime — invisible to Beniget static analysis
    collect_dead_definitions = load_symbol('dead_defs',        'collect_dead_definitions')
    normalize_amount         = load_symbol('boundary_flow',    'normalize_amount')
    compute_fee              = load_symbol('c_use_paths',      'compute_fee')
    trace_invoice            = load_symbol('du_graph',         'trace_invoice')
    cascade_levels           = load_symbol('du_graph',         'cascade_levels')
    fan_out_source           = load_symbol('du_graph',         'fan_out_source')
    classify_risk            = load_symbol('p_use_paths',      'classify_risk')
    gate_access              = load_symbol('p_use_paths',      'gate_access')
    apply_discount           = load_symbol('partial_uses',     'apply_discount')
    pick_tier                = load_symbol('redefine_flow',    'pick_tier')
    rolling_aggregate        = load_symbol('redefine_flow',    'rolling_aggregate')
    transform_scores         = load_symbol('c_use_paths',      'transform_scores')
    merge_optional           = load_symbol('boundary_flow',    'merge_optional')
    route_event              = load_symbol('partial_uses',     'route_event')
    ghost_use_example        = load_symbol('unreachable_uses', 'ghost_use_example')
    post_return_use          = load_symbol('unreachable_uses', 'post_return_use')
    handoff_chain            = load_symbol('cross_fn',         'handoff_chain')
    build_auth_header        = load_symbol('auth',             'build_auth_header')
    parse_payload            = load_symbol('handler',          'parse_payload')

    seed           = collect_dead_definitions(amount)
    normalized     = normalize_amount(seed)
    fee            = compute_fee(normalized, 0.05, 2.0)
    invoice_total  = trace_invoice(fee, 0.07, 1.0)
    levels         = cascade_levels([{'score': invoice_total, 'weight': 1}])
    fan            = fan_out_source(levels)

    risk           = classify_risk(fan, True, 'premium')
    access         = gate_access(True, fan, 1000)
    discount_price = apply_discount(fan, False, 5)
    tier           = pick_tier(int(fan))
    rolled         = rolling_aggregate([1, 2, 3], 10)
    scores         = transform_scores([{'score': rolled, 'bonus': 1}])
    merged         = merge_optional([1], [2])
    routed         = route_event('create', {'id': user, 'meta': 'x'})
    ghost          = ghost_use_example(True)
    tail           = post_return_use(ghost)
    chain          = handoff_chain({'id': user, 'amount': tail})
    headers        = build_auth_header(user)
    parse_payload('{"probe": true}')

    # unused_snapshot is a dead definition — intentional DF bug in .py layer too
    unused_snapshot = {
        'risk': risk, 'access': access, 'discount_price': discount_price,
        'scores': scores, 'merged': merged, 'routed': routed,
        'chain': chain, 'tier': tier,
    }

    return {'user': user, 'total': fan, 'headers': headers}
