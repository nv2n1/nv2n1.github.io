---
title: "Domainstate(3)"
name: "domainstate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domainstate/"
description: "Domainstate – no description"
---

<p>Domainstate – no description</p> <h2>Module</h2>
<p>Module Domainstate</p> <h2>Documentation</h2>
<p>Module <b>Domainstate</b> <br/> : <b>sig end</b></p>

<p><i>val stack_ctx_words</i> : <b>int</b></p>

<p><i>type t</i> = <br/> | Domain_young_limit <br/> | Domain_young_ptr <br/> | Domain_young_start <br/> | Domain_young_end <br/> | Domain_young_trigger <br/> | Domain_current_stack <br/> | Domain_exn_handler <br/> | Domain_action_pending <br/> | Domain_c_stack <br/> | Domain_stack_cache <br/> | Domain_gc_regs_buckets <br/> | Domain_gc_regs <br/> | Domain_minor_tables <br/> | Domain_mark_stack <br/> | Domain_marking_done <br/> | Domain_sweeping_done <br/> | Domain_allocated_words <br/> | Domain_allocated_words_direct <br/> | Domain_allocated_words_suspended <br/> | Domain_allocated_words_resumed <br/> | Domain_current_ramp_up_allocated_words_diff <br/> | Domain_swept_words <br/> | Domain_gc_policy <br/> | Domain_major_slice_epoch <br/> | Domain_local_roots <br/> | Domain_ephe_info <br/> | Domain_final_info <br/> | Domain_backtrace_pos <br/> | Domain_backtrace_active <br/> | Domain_backtrace_buffer <br/> | Domain_backtrace_last_exn <br/> | Domain_compare_unordered <br/> | Domain_oo_next_id_local <br/> | Domain_requested_major_slice <br/> | Domain_requested_global_major_slice <br/> | Domain_requested_minor_gc <br/> | Domain_requested_external_interrupt <br/> | Domain_parser_trace <br/> | Domain_minor_heap_wsz <br/> | Domain_shared_heap <br/> | Domain_id <br/> | Domain_unique_id <br/> | Domain_dls_root <br/> | Domain_extra_heap_resources <br/> | Domain_extra_heap_resources_minor <br/> | Domain_dependent_size <br/> | Domain_dependent_allocated <br/> | Domain_slice_target <br/> | Domain_slice_budget <br/> | Domain_major_work_done_between_slices <br/> | Domain_extern_state <br/> | Domain_intern_state <br/> | Domain_stat_minor_words <br/> | Domain_stat_promoted_words <br/> | Domain_stat_major_words <br/> | Domain_stat_forced_major_collections <br/> | Domain_stat_blocks_marked <br/> | Domain_inside_stw_handler <br/> | Domain_trap_sp_off <br/> | Domain_trap_barrier_off <br/> | Domain_trap_barrier_block <br/> | Domain_external_raise <br/> | Domain_memprof <br/> | Domain_memprof_young_trigger <br/> | Domain_extra_params</p>

<p><i>val idx_of_field</i> : <b>t -&gt; int</b></p>
