---
title: "Clflags(3)"
name: "clflags"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clflags/"
description: "Clflags – Command line flags"
---

<p>Clflags – Command line flags</p> <h2>Module</h2>
<p>Module Clflags</p> <h2>Documentation</h2>
<p>Module <b>Clflags</b> <br/> : <b>sig end</b></p>

<p>Command line flags</p>

<p><i>module Int_arg_helper :</i> <b>sig end</b></p>

<p>Optimization parameters represented as ints indexed by round number.</p>

<p><i>module Float_arg_helper :</i> <b>sig end</b></p>

<p>Optimization parameters represented as floats indexed by round number.</p>

<p><i>type inlining_arguments</i> = { <br/> inline_call_cost : <b>int option</b> ; <br/> inline_alloc_cost : <b>int option</b> ; <br/> inline_prim_cost : <b>int option</b> ; <br/> inline_branch_cost : <b>int option</b> ; <br/> inline_indirect_cost : <b>int option</b> ; <br/> inline_lifting_benefit : <b>int option</b> ; <br/> inline_branch_factor : <b>float option</b> ; <br/> inline_max_depth : <b>int option</b> ; <br/> inline_max_unroll : <b>int option</b> ; <br/> inline_threshold : <b>float option</b> ; <br/> inline_toplevel_threshold : <b>int option</b> ; <br/> }</p>

<p><i>val classic_arguments</i> : <b>inlining_arguments</b></p>

<p><i>val o1_arguments</i> : <b>inlining_arguments</b></p>

<p><i>val o2_arguments</i> : <b>inlining_arguments</b></p>

<p><i>val o3_arguments</i> : <b>inlining_arguments</b></p>

<p><i>val use_inlining_arguments_set</i> : <b>?round:int -&gt; inlining_arguments -&gt; unit</b></p>
<p>Set all the inlining arguments for a round. The default is set if no round is provided.</p>

<p><i>val objfiles</i> : <b>string list ref</b></p>

<p><i>val ccobjs</i> : <b>string list ref</b></p>

<p><i>val dllibs</i> : <b>string list ref</b></p>

<p><i>val cmi_file</i> : <b>string option ref</b></p>

<p><i>val compile_only</i> : <b>bool ref</b></p>

<p><i>val output_name</i> : <b>string option ref</b></p>

<p><i>val include_dirs</i> : <b>string list ref</b></p>

<p><i>val hidden_include_dirs</i> : <b>string list ref</b></p>

<p><i>val no_std_include</i> : <b>bool ref</b></p>

<p><i>val no_cwd</i> : <b>bool ref</b></p>

<p><i>val print_types</i> : <b>bool ref</b></p>

<p><i>val make_archive</i> : <b>bool ref</b></p>

<p><i>val debug</i> : <b>bool ref</b></p>

<p><i>val debug_full</i> : <b>bool ref</b></p>

<p><i>val unsafe</i> : <b>bool ref</b></p>

<p><i>val use_linscan</i> : <b>bool ref</b></p>

<p><i>val link_everything</i> : <b>bool ref</b></p>

<p><i>val custom_runtime</i> : <b>bool ref</b></p>

<p><i>val no_check_prims</i> : <b>bool ref</b></p>

<p><i>val bytecode_compatible_32</i> : <b>bool ref</b></p>

<p><i>val output_c_object</i> : <b>bool ref</b></p>

<p><i>val output_complete_object</i> : <b>bool ref</b></p>

<p><i>val output_complete_executable</i> : <b>bool ref</b></p>

<p><i>val all_ccopts</i> : <b>string list ref</b></p>

<p><i>val classic</i> : <b>bool ref</b></p>

<p><i>val nopervasives</i> : <b>bool ref</b></p>

<p><i>val match_context_rows</i> : <b>int ref</b></p>

<p><i>val safer_matching</i> : <b>bool ref</b></p>

<p><i>val open_modules</i> : <b>string list ref</b></p>

<p><i>val preprocessor</i> : <b>string option ref</b></p>

<p><i>val all_ppx</i> : <b>string list ref</b></p>

<p><i>val absname</i> : <b>bool ref</b></p>

<p><i>val annotations</i> : <b>bool ref</b></p>

<p><i>val binary_annotations</i> : <b>bool ref</b></p>

<p><i>val store_occurrences</i> : <b>bool ref</b></p>

<p><i>val use_threads</i> : <b>bool ref</b></p>

<p><i>val noassert</i> : <b>bool ref</b></p>

<p><i>val verbose</i> : <b>bool ref</b></p>

<p><i>val noprompt</i> : <b>bool ref</b></p>

<p><i>val nopromptcont</i> : <b>bool ref</b></p>

<p><i>val init_file</i> : <b>string option ref</b></p>

<p><i>val noinit</i> : <b>bool ref</b></p>

<p><i>val noversion</i> : <b>bool ref</b></p>

<p><i>val use_prims</i> : <b>string ref</b></p>

<p><i>val use_runtime</i> : <b>string ref</b></p>

<p><i>val plugin</i> : <b>bool ref</b></p>

<p><i>val principal</i> : <b>bool ref</b></p>

<p><i>val print_variance</i> : <b>bool ref</b></p>

<p><i>val real_paths</i> : <b>bool ref</b></p>

<p><i>val recursive_types</i> : <b>bool ref</b></p>

<p><i>val strict_sequence</i> : <b>bool ref</b></p>

<p><i>val strict_formats</i> : <b>bool ref</b></p>

<p><i>val applicative_functors</i> : <b>bool ref</b></p>

<p><i>val make_runtime</i> : <b>bool ref</b></p>

<p><i>val c_compiler</i> : <b>string option ref</b></p>

<p><i>val no_auto_link</i> : <b>bool ref</b></p>

<p><i>val dllpaths</i> : <b>string list ref</b></p>

<p><i>val make_package</i> : <b>bool ref</b></p>

<p><i>val for_package</i> : <b>string option ref</b></p>

<p><i>val error_size</i> : <b>int ref</b></p>

<p><i>val float_const_prop</i> : <b>bool ref</b></p>

<p><i>val no_alias_deps</i> : <b>bool ref</b></p>

<p><i>val unique_ids</i> : <b>bool ref</b></p>

<p><i>val canonical_ids</i> : <b>bool ref</b></p>

<p><i>val locations</i> : <b>bool ref</b></p>

<p><i>val dump_source</i> : <b>bool ref</b></p>

<p><i>val dump_parsetree</i> : <b>bool ref</b></p>

<p><i>val dump_typedtree</i> : <b>bool ref</b></p>

<p><i>val dump_shape</i> : <b>bool ref</b></p>

<p><i>val dump_matchcomp</i> : <b>bool ref</b></p>

<p><i>val dump_rawlambda</i> : <b>bool ref</b></p>

<p><i>val dump_lambda</i> : <b>bool ref</b></p>

<p><i>val dump_rawclambda</i> : <b>bool ref</b></p>

<p><i>val dump_clambda</i> : <b>bool ref</b></p>

<p><i>val dump_rawflambda</i> : <b>bool ref</b></p>

<p><i>val dump_flambda</i> : <b>bool ref</b></p>

<p><i>val dump_flambda_let</i> : <b>int option ref</b></p>

<p><i>val dump_instr</i> : <b>bool ref</b></p>

<p><i>val keep_camlprimc_file</i> : <b>bool ref</b></p>

<p><i>val keep_asm_file</i> : <b>bool ref</b></p>

<p><i>val optimize_for_speed</i> : <b>bool ref</b></p>

<p><i>val dump_cmm</i> : <b>bool ref</b></p>

<p><i>val dump_selection</i> : <b>bool ref</b></p>

<p><i>val dump_cse</i> : <b>bool ref</b></p>

<p><i>val dump_live</i> : <b>bool ref</b></p>

<p><i>val dump_spill</i> : <b>bool ref</b></p>

<p><i>val dump_split</i> : <b>bool ref</b></p>

<p><i>val dump_interf</i> : <b>bool ref</b></p>

<p><i>val dump_prefer</i> : <b>bool ref</b></p>

<p><i>val dump_regalloc</i> : <b>bool ref</b></p>

<p><i>val dump_reload</i> : <b>bool ref</b></p>

<p><i>val dump_scheduling</i> : <b>bool ref</b></p>

<p><i>val dump_linear</i> : <b>bool ref</b></p>

<p><i>val dump_interval</i> : <b>bool ref</b></p>

<p><i>val keep_startup_file</i> : <b>bool ref</b></p>

<p><i>val dump_combine</i> : <b>bool ref</b></p>

<p><i>val native_code</i> : <b>bool ref</b></p>

<p><i>val default_inline_threshold</i> : <b>float</b></p>

<p><i>val inline_threshold</i> : <b>Float_arg_helper.parsed ref</b></p>

<p><i>val inlining_report</i> : <b>bool ref</b></p>

<p><i>val simplify_rounds</i> : <b>int option ref</b></p>

<p><i>val default_simplify_rounds</i> : <b>int ref</b></p>

<p><i>val rounds</i> : <b>unit -&gt; int</b></p>

<p><i>val default_inline_max_unroll</i> : <b>int</b></p>

<p><i>val inline_max_unroll</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val default_inline_toplevel_threshold</i> : <b>int</b></p>

<p><i>val inline_toplevel_threshold</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val default_inline_call_cost</i> : <b>int</b></p>

<p><i>val default_inline_alloc_cost</i> : <b>int</b></p>

<p><i>val default_inline_prim_cost</i> : <b>int</b></p>

<p><i>val default_inline_branch_cost</i> : <b>int</b></p>

<p><i>val default_inline_indirect_cost</i> : <b>int</b></p>

<p><i>val default_inline_lifting_benefit</i> : <b>int</b></p>

<p><i>val inline_call_cost</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val inline_alloc_cost</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val inline_prim_cost</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val inline_branch_cost</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val inline_indirect_cost</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val inline_lifting_benefit</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val default_inline_branch_factor</i> : <b>float</b></p>

<p><i>val inline_branch_factor</i> : <b>Float_arg_helper.parsed ref</b></p>

<p><i>val dont_write_files</i> : <b>bool ref</b></p>

<p><i>val std_include_flag</i> : <b>string -&gt; string</b></p>

<p><i>val std_include_dir</i> : <b>unit -&gt; string list</b></p>

<p><i>val shared</i> : <b>bool ref</b></p>

<p><i>val dlcode</i> : <b>bool ref</b></p>

<p><i>val pic_code</i> : <b>bool ref</b></p>

<p><i>val runtime_variant</i> : <b>string ref</b></p>

<p><i>val with_runtime</i> : <b>bool ref</b></p>

<p><i>val force_slash</i> : <b>bool ref</b></p>

<p><i>val keep_docs</i> : <b>bool ref</b></p>

<p><i>val keep_locs</i> : <b>bool ref</b></p>

<p><i>val opaque</i> : <b>bool ref</b></p>

<p><i>val profile_columns</i> : <b>Profile.column list ref</b></p>

<p><i>val flambda_invariant_checks</i> : <b>bool ref</b></p>

<p><i>val unbox_closures</i> : <b>bool ref</b></p>

<p><i>val unbox_closures_factor</i> : <b>int ref</b></p>

<p><i>val default_unbox_closures_factor</i> : <b>int</b></p>

<p><i>val unbox_free_vars_of_closures</i> : <b>bool ref</b></p>

<p><i>val unbox_specialised_args</i> : <b>bool ref</b></p>

<p><i>val clambda_checks</i> : <b>bool ref</b></p>

<p><i>val cmm_invariants</i> : <b>bool ref</b></p>

<p><i>val parsetree_ghost_loc_invariant</i> : <b>bool ref</b></p>

<p><i>val default_inline_max_depth</i> : <b>int</b></p>

<p><i>val inline_max_depth</i> : <b>Int_arg_helper.parsed ref</b></p>

<p><i>val remove_unused_arguments</i> : <b>bool ref</b></p>

<p><i>val dump_flambda_verbose</i> : <b>bool ref</b></p>

<p><i>val classic_inlining</i> : <b>bool ref</b></p>

<p><i>val afl_instrument</i> : <b>bool ref</b></p>

<p><i>val afl_inst_ratio</i> : <b>int ref</b></p>

<p><i>val function_sections</i> : <b>bool ref</b></p>

<p><i>val all_passes</i> : <b>string list ref</b></p>

<p><i>val dumped_pass</i> : <b>string -&gt; bool</b></p>

<p><i>val set_dumped_pass</i> : <b>string -&gt; bool -&gt; unit</b></p>

<p><i>val dump_into_file</i> : <b>bool ref</b></p>

<p><i>val dump_dir</i> : <b>string option ref</b></p>

<p><i>val keyword_edition</i> : <b>string option ref</b></p>

<p><i>val parse_keyword_edition</i> : <b>string -&gt; (int * int) option * string list</b></p>

<p><i>type</i> <b>'a</b> <i>env_reader</i> = { <br/> parse : <b>string -&gt; 'a option</b> ; <br/> print : <b>'a -&gt; string</b> ; <br/> usage : <b>string</b> ; <br/> env_var : <b>string</b> ; <br/> }</p>

<p><i>val color</i> : <b>Misc.Color.setting option ref</b></p>

<p><i>val color_reader</i> : <b>Misc.Color.setting env_reader</b></p>

<p><i>val error_style</i> : <b>Misc.Error_style.setting option ref</b></p>

<p><i>val error_style_reader</i> : <b>Misc.Error_style.setting env_reader</b></p>

<p><i>val unboxed_types</i> : <b>bool ref</b></p>

<p><i>val insn_sched</i> : <b>bool ref</b></p>

<p><i>val insn_sched_default</i> : <b>bool</b></p>

<p><i>module Compiler_pass :</i> <b>sig end</b></p>

<p><i>val stop_after</i> : <b>Compiler_pass.t option ref</b></p>

<p><i>val should_stop_after</i> : <b>Compiler_pass.t -&gt; bool</b></p>

<p><i>val set_save_ir_after</i> : <b>Compiler_pass.t -&gt; bool -&gt; unit</b></p>

<p><i>val should_save_ir_after</i> : <b>Compiler_pass.t -&gt; bool</b></p>

<p><i>module Dump_option :</i> <b>sig end</b></p>

<p><i>val arg_spec</i> : <b>(string * Arg.spec * string) list ref</b></p>

<p><i>val add_arguments</i> : <b>string -&gt; (string * Arg.spec * string) list -&gt; unit</b></p>

<p><i>val create_usage_msg</i> : <b>string -&gt; string</b></p>

<p><i>val print_arguments</i> : <b>string -&gt; unit</b></p>

<p><i>val reset_arguments</i> : <b>unit -&gt; unit</b></p>
