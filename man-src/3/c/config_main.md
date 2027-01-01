---
title: "Config_main(3)"
name: "config_main"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config_main/"
description: "Config_main – System configuration"
---

<p>Config_main – System configuration</p> <h2>Module</h2>
<p>Module Config_main</p> <h2>Documentation</h2>
<p>Module <b>Config_main</b> <br/> : <b>sig end</b></p>

<p>System configuration</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val version</i> : <b>string</b></p>
<p>The current version number of the system</p>

<p><i>val bindir</i> : <b>string</b></p>
<p>The directory containing the binary programs</p>

<p><i>val standard_library</i> : <b>string</b></p>
<p>The directory containing the standard libraries</p>

<p><i>val ccomp_type</i> : <b>string</b></p>
<p>The &quot;kind&quot; of the C compiler, assembler and linker used: one of &quot;cc&quot; (for Unix-style C compilers) &quot;msvc&quot; (for Microsoft Visual C++ and MASM)</p>

<p><i>val c_compiler</i> : <b>string</b></p>
<p>The compiler to use for compiling C files</p>

<p><i>val c_output_obj</i> : <b>string</b></p>
<p>Name of the option of the C compiler for specifying the output file</p>

<p><i>val c_has_debug_prefix_map</i> : <b>bool</b></p>
<p>Whether the C compiler supports -fdebug-prefix-map</p>

<p><i>val as_has_debug_prefix_map</i> : <b>bool</b></p>
<p>Whether the assembler supports --debug-prefix-map</p>

<p><i>val bytecode_cflags</i> : <b>string</b></p>
<p>The flags ocamlc should pass to the C compiler</p>

<p><i>val bytecode_cppflags</i> : <b>string</b></p>
<p>The flags ocamlc should pass to the C preprocessor</p>

<p><i>val native_cflags</i> : <b>string</b></p>
<p>The flags ocamlopt should pass to the C compiler</p>

<p><i>val native_cppflags</i> : <b>string</b></p>
<p>The flags ocamlopt should pass to the C preprocessor</p>

<p><i>val bytecomp_c_libraries</i> : <b>string</b></p>
<p>The C libraries to link with custom runtimes</p>

<p><i>val native_c_libraries</i> : <b>string</b></p>
<p>The C libraries to link with native-code programs</p>

<p><i>val compression_c_libraries</i> : <b>string</b></p>
<p>The C libraries needed with -lcomprmarsh (should appear before <b>Config_main.native_c_libraries</b> in a call to the C compiler)</p>

<p><b>Since</b> 5.4</p>

<p><i>val native_ldflags</i> : <b>string</b></p>

<p><i>val with_nonexecstack_note</i> : <b>bool</b></p>
<p>Whether an explicit &quot;.note.GNU-stack&quot; section is to be added to indicate the stack should not be executable</p>

<p><b>Since</b> 5.4</p>

<p><i>val native_pack_linker</i> : <b>string</b></p>
<p>The linker to use for packaging (ocamlopt -pack) and for partial links (ocamlopt -output-obj).</p>

<p><i>val mkdll</i> : <b>string</b></p>
<p>The linker command line to build dynamic libraries.</p>

<p><i>val mkexe</i> : <b>string</b></p>
<p>The linker command line to build executables.</p>

<p><i>val mkmaindll</i> : <b>string</b></p>
<p>The linker command line to build main programs as dlls.</p>

<p><i>val default_rpath</i> : <b>string</b></p>
<p>Option to add a directory to be searched for libraries at runtime (used by ocamlmklib)</p>

<p><i>val mksharedlibrpath</i> : <b>string</b></p>
<p>Option to add a directory to be searched for shared libraries at runtime (used by ocamlmklib)</p>

<p><i>val ar</i> : <b>string</b></p>
<p>Name of the ar command, or &quot;&quot; if not needed (MSVC)</p>

<p><i>val interface_suffix</i> : <b>string ref</b></p>
<p>Suffix for interface file names</p>

<p><i>val exec_magic_number</i> : <b>string</b></p>
<p>Magic number for bytecode executable files</p>

<p><i>val cmi_magic_number</i> : <b>string</b></p>
<p>Magic number for compiled interface files</p>

<p><i>val cmo_magic_number</i> : <b>string</b></p>
<p>Magic number for object bytecode files</p>

<p><i>val cma_magic_number</i> : <b>string</b></p>
<p>Magic number for archive files</p>

<p><i>val cmx_magic_number</i> : <b>string</b></p>
<p>Magic number for compilation unit descriptions</p>

<p><i>val cmxa_magic_number</i> : <b>string</b></p>
<p>Magic number for libraries of compilation unit descriptions</p>

<p><i>val ast_intf_magic_number</i> : <b>string</b></p>
<p>Magic number for file holding an interface syntax tree</p>

<p><i>val ast_impl_magic_number</i> : <b>string</b></p>
<p>Magic number for file holding an implementation syntax tree</p>

<p><i>val cmxs_magic_number</i> : <b>string</b></p>
<p>Magic number for dynamically-loadable plugins</p>

<p><i>val cmt_magic_number</i> : <b>string</b></p>
<p>Magic number for compiled interface files</p>

<p><i>val linear_magic_number</i> : <b>string</b></p>
<p>Magic number for Linear internal representation files</p>

<p><i>val max_tag</i> : <b>int</b></p>
<p>Biggest tag that can be stored in the header of a regular block.</p>

<p><i>val lazy_tag</i> : <b>int</b></p>
<p>Normally the same as Obj.lazy_tag. Separate definition because of technical reasons for bootstrapping.</p>

<p><i>val max_young_wosize</i> : <b>int</b></p>
<p>Maximal size of arrays that are directly allocated in the minor heap</p>

<p><i>val stack_threshold</i> : <b>int</b></p>
<p>Size in words of safe area at bottom of VM stack, see runtime/caml/config.h</p>

<p><i>val stack_safety_margin</i> : <b>int</b></p>
<p>Size in words of the safety margin between the bottom of the stack and the stack pointer. This margin can be used by intermediate computations of some instructions, or the event handler.</p>

<p><i>val native_compiler</i> : <b>bool</b></p>
<p>Whether the native compiler is available or not</p>

<p><b>Since</b> 5.1</p>

<p><i>val architecture</i> : <b>string</b></p>
<p>Name of processor type for the native-code compiler</p>

<p><i>val model</i> : <b>string</b></p>
<p>Name of processor submodel for the native-code compiler</p>

<p><i>val system</i> : <b>string</b></p>
<p>Name of operating system for the native-code compiler</p>

<p><i>val target_os_type</i> : <b>string</b></p>
<p>Operating system targetted by the native-code compiler. One of</p>
<p>- <b>&quot;Unix&quot;</b> (for all Unix versions, including Linux and macOS),</p>
<p>- <b>&quot;Win32&quot;</b> (for MS-Windows, OCaml compiled with MSVC++ or MinGW-w64),</p>
<p>- <b>&quot;Cygwin&quot;</b> (for MS-Windows, OCaml compiled with Cygwin).</p>

<p><i>val asm</i> : <b>string</b></p>
<p>The assembler (and flags) to use for assembling ocamlopt-generated code.</p>

<p><i>val asm_cfi_supported</i> : <b>bool</b></p>
<p>Whether assembler understands CFI directives</p>

<p><i>val asm_size_type_directives</i> : <b>bool</b></p>
<p>Whether the <b>.size</b> and <b>.type</b> assembler directives can be used</p>

<p><b>Since</b> 5.4</p>

<p><i>val with_frame_pointers</i> : <b>bool</b></p>
<p>Whether assembler should maintain frame pointers</p>

<p><i>val ext_obj</i> : <b>string</b></p>
<p>Extension for object files, e.g. <b>.o</b> under Unix.</p>

<p><i>val ext_asm</i> : <b>string</b></p>
<p>Extension for assembler files, e.g. <b>.s</b> under Unix.</p>

<p><i>val ext_lib</i> : <b>string</b></p>
<p>Extension for library files, e.g. <b>.a</b> under Unix.</p>

<p><i>val ext_dll</i> : <b>string</b></p>
<p>Extension for dynamically-loaded libraries, e.g. <b>.so</b> under Unix.</p>

<p><i>val ext_exe</i> : <b>string</b></p>
<p>Extension for executable programs, e.g. <b>.exe</b> under Windows.</p>

<p><b>Since</b> 4.12</p>

<p><i>val default_executable_name</i> : <b>string</b></p>
<p>Name of executable produced by linking if none is given with -o, e.g. <b>a.out</b> under Unix.</p>

<p><i>val systhread_supported</i> : <b>bool</b></p>
<p>Whether the system thread library is implemented</p>

<p><i>val flexdll_dirs</i> : <b>string list</b></p>
<p>Directories needed for the FlexDLL objects</p>

<p><i>val host</i> : <b>string</b></p>
<p>Whether the compiler is a cross-compiler</p>

<p><i>val target</i> : <b>string</b></p>
<p>Whether the compiler is a cross-compiler</p>

<p><i>val flambda</i> : <b>bool</b></p>
<p>Whether the compiler was configured for flambda</p>

<p><i>val with_flambda_invariants</i> : <b>bool</b></p>
<p>Whether the invariants checks for flambda are enabled</p>

<p><i>val with_cmm_invariants</i> : <b>bool</b></p>
<p>Whether the invariants checks for Cmm are enabled</p>

<p><i>val with_codegen_invariants</i> : <b>bool</b></p>
<p>Whether the invariant checks for native code generation are enabled.</p>

<p><i>val reserved_header_bits</i> : <b>int</b></p>
<p>How many bits of a block's header are reserved</p>

<p><i>val flat_float_array</i> : <b>bool</b></p>
<p>Whether the compiler and runtime automagically flatten float arrays</p>

<p><i>val align_double</i> : <b>bool</b></p>
<p>Whether the compiler and runtime need to align double values. If <b>false</b> , a <b>floatarray</b> value can be cast to a C array of doubles.</p>

<p><i>val align_int64</i> : <b>bool</b></p>
<p>Whether the compiler and runtime need to align int64 values</p>

<p><i>val function_sections</i> : <b>bool</b></p>
<p>Whether the compiler was configured to generate each function in a separate section</p>

<p><i>val windows_unicode</i> : <b>bool</b></p>
<p>Whether Windows Unicode runtime is enabled</p>

<p><i>val naked_pointers</i> : <b>bool</b></p>
<p>Whether the runtime supports naked pointers</p>

<p><b>Since</b> 4.14</p>

<p><i>val supports_shared_libraries</i> : <b>bool</b></p>
<p>Whether shared libraries are supported</p>

<p><b>Since</b> 4.08</p>

<p><i>val native_dynlink</i> : <b>bool</b></p>
<p>Whether native shared libraries are supported</p>

<p><b>Since</b> 5.1</p>

<p><i>val afl_instrument</i> : <b>bool</b></p>
<p>Whether afl-fuzz instrumentation is generated by default</p>

<p><i>val ar_supports_response_files</i> : <b>bool</b></p>
<p>Whether ar supports @FILE arguments.</p>

<p><i>val tsan</i> : <b>bool</b></p>
<p>Whether ThreadSanitizer instrumentation is enabled</p>

<p><i>val print_config</i> : <b>out_channel -&gt; unit</b></p>
<p>Access to configuration values</p>

<p><i>val config_var</i> : <b>string -&gt; string option</b></p>
<p>the configuration value of a variable, if it exists</p>
