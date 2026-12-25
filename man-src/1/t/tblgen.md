---

title: "tblgen(1)"
name: "tblgen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tblgen/"
description: "tblgen – Description to C++ Code"
---

<p>tblgen – Description to C++ Code</p> <h2>SYNOPSIS</h2>
<p>clang-tblgen [options] [filename]</p><p>lldb-tblgen [options] [filename]</p><p>llvm-tblgen [options] [filename]</p><p>mlir-tblgen [options] [filename]</p><h2>DESCRIPTION</h2>
<p><b>*-tblgen</b> is a family of programs that translates target description (<b>.td</b>) files into C++ code and other output formats. Most users of LLVM will not need to use this program. It is used only for writing parts of the compiler, debugger, and LLVM target backends.</p>
<p>The details of the input and output of the <b>*-tblgen</b> programs is beyond the scope of this short introduction; please see the TableGen Overview &lt;&gt; for an introduction and for references to additional TableGen documents.</p>
<p>The <i>filename</i> argument specifies the name of the Target Description (<b>.td</b>) file that TableGen processes.</p> <h2>OPTIONS</h2> <h3>General Options</h3> <dl> 
<dt><b>-help</b></dt> 
<dd>Print a description of the command line options.</dd>
</dl><dl> 
<dt><b>-help-list</b></dt> 
<dd>Print a description of the command line options in a simple list format.</dd>
</dl><dl> 
<dt><b>-D=macroname</b></dt> 
<dd>Specify the name of a macro to be defined. The name is defined, but it has no particular value.</dd>
</dl><dl> 
<dt><b>-d=filename</b></dt> 
<dd>Specify the name of the dependency filename.</dd>
</dl><dl> 
<dt><b>-debug</b></dt> 
<dd>Enable debug output.</dd>
</dl><dl> 
<dt><b>-dump-json</b></dt> 
<dd>Print a JSON representation of all records, suitable for further automated processing.</dd>
</dl><dl> 
<dt><b>-I directory</b></dt> 
<dd>Specify where to find other target description files for inclusion. The <b>directory</b> value should be a full or partial path to a directory that contains target description files.</dd>
</dl><dl> 
<dt><b>-null-backend</b></dt> 
<dd>Parse the source files and build the records, but do not run any backend. This is useful for timing the frontend.</dd>
</dl><dl> 
<dt><b>-o filename</b></dt> 
<dd>Specify the output file name. If <b>filename</b> is <b>-</b>, then <b>*-tblgen</b> sends its output to standard output.</dd>
</dl><dl> 
<dt><b>-print-records</b></dt> 
<dd>Print all classes and records to standard output (default backend option).</dd>
</dl><dl> 
<dt><b>-print-detailed-records</b></dt> 
<dd>Print a detailed report of all global variables, classes, and records to standard output.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Print a report with any statistics collected by the backend.</dd>
</dl><dl> 
<dt><b>-time-phases</b></dt> 
<dd>Time the parser and backend phases and print a report.</dd>
</dl><dl> 
<dt><b>-version</b></dt> 
<dd>Show the version number of the program.</dd>
</dl><dl> 
<dt><b>-write-if-changed</b></dt> 
<dd>Write the output file only if it is new or has changed.</dd>
</dl><h3>clang-tblgen Options</h3> <dl> 
<dt><b>-gen-clang-attr-classes</b></dt> 
<dd>Generate Clang attribute classes.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-parser-string-switches</b></dt> 
<dd>Generate all parser-related attribute string switches.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-subject-match-rules-parser-string-switches</b></dt> 
<dd>Generate all parser-related attribute subject match rule string switches.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-impl</b></dt> 
<dd>Generate Clang attribute implementations.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-list&quot;</b></dt> 
<dd>Generate a Clang attribute list.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-subject-match-rule-list</b></dt> 
<dd>Generate a Clang attribute subject match rule list.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-pch-read</b></dt> 
<dd>Generate Clang PCH attribute reader.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-pch-write</b></dt> 
<dd>Generate Clang PCH attribute writer.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-has-attribute-impl</b></dt> 
<dd>Generate a Clang attribute spelling list.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-spelling-index</b></dt> 
<dd>Generate a Clang attribute spelling index.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-ast-visitor</b></dt> 
<dd>Generate a recursive AST visitor for Clang attributes.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-template-instantiate</b></dt> 
<dd>Generate a Clang template instantiate code.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-parsed-attr-list</b></dt> 
<dd>Generate a Clang parsed attribute list.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-parsed-attr-impl</b></dt> 
<dd>Generate the Clang parsed attribute helpers.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-parsed-attr-kinds</b></dt> 
<dd>Generate a Clang parsed attribute kinds.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-text-node-dump</b></dt> 
<dd>Generate Clang attribute text node dumper.</dd>
</dl><dl> 
<dt><b>-gen-clang-attr-node-traverse</b></dt> 
<dd>Generate Clang attribute traverser.</dd>
</dl><dl> 
<dt><b>-gen-clang-diags-defs</b></dt> 
<dd>Generate Clang diagnostics definitions.</dd>
</dl><dl> 
<dt><b>-clang-component component</b></dt> 
<dd>Only use warnings from specified component.</dd>
</dl><dl> 
<dt><b>-gen-clang-diag-groups</b></dt> 
<dd>Generate Clang diagnostic groups.</dd>
</dl><dl> 
<dt><b>-gen-clang-diags-index-name</b></dt> 
<dd>Generate Clang diagnostic name index.</dd>
</dl><dl> 
<dt><b>-gen-clang-basic-reader</b></dt> 
<dd>Generate Clang BasicReader classes.</dd>
</dl><dl> 
<dt><b>-gen-clang-basic-writer</b></dt> 
<dd>Generate Clang BasicWriter classes.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-nodes</b></dt> 
<dd>Generate Clang AST comment nodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-decl-nodes</b></dt> 
<dd>Generate Clang AST declaration nodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-stmt-nodes</b></dt> 
<dd>Generate Clang AST statement nodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-type-nodes</b></dt> 
<dd>Generate Clang AST type nodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-type-reader</b></dt> 
<dd>Generate Clang AbstractTypeReader class.</dd>
</dl><dl> 
<dt><b>-gen-clang-type-writer</b></dt> 
<dd>Generate Clang AbstractTypeWriter class.</dd>
</dl><dl> 
<dt><b>-gen-clang-opcodes</b></dt> 
<dd>Generate Clang constexpr interpreter opcodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-sa-checkers</b></dt> 
<dd>Generate Clang static analyzer checkers.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-html-tags</b></dt> 
<dd>Generate efficient matchers for HTML tag names that are used in documentation comments.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-html-tags-properties</b></dt> 
<dd>Generate efficient matchers for HTML tag properties.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-html-named-character-references</b></dt> 
<dd>Generate function to translate named character references to UTF-8 sequences.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-command-info</b></dt> 
<dd>Generate command properties for commands that are used in documentation comments.</dd>
</dl><dl> 
<dt><b>-gen-clang-comment-command-list</b></dt> 
<dd>Generate list of commands that are used in documentation comments.</dd>
</dl><dl> 
<dt><b>-gen-clang-opencl-builtins</b></dt> 
<dd>Generate OpenCL builtin declaration handlers.</dd>
</dl><dl> 
<dt><b>-gen-arm-neon</b></dt> 
<dd>Generate <b>arm_neon.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-fp16</b></dt> 
<dd>Generate <b>arm_fp16.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-bf16</b></dt> 
<dd>Generate <b>arm_bf16.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-neon-sema</b></dt> 
<dd>Generate ARM NEON sema support for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-neon-test</b></dt> 
<dd>Generate ARM NEON tests for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-immcheck-types</b></dt> 
<dd>Generate <b>arm_immcheck_types.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-sve-header</b></dt> 
<dd>Generate <b>arm_sve.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-sve-builtins</b></dt> 
<dd>Generate <b>arm_sve_builtins.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-sve-builtin-codegen</b></dt> 
<dd>Generate <b>arm_sve_builtin_cg_map.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-sve-typeflags</b></dt> 
<dd>Generate <b>arm_sve_typeflags.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-sve-sema-rangechecks</b></dt> 
<dd>Generate <b>arm_sve_sema_rangechecks.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-mve-header</b></dt> 
<dd>Generate <b>arm_mve.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-mve-builtin-def</b></dt> 
<dd>Generate ARM MVE builtin definitions for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-mve-builtin-sema</b></dt> 
<dd>Generate ARM MVE builtin sema checks for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-mve-builtin-codegen</b></dt> 
<dd>Generate ARM MVE builtin code-generator for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-mve-builtin-aliases</b></dt> 
<dd>Generate list of valid ARM MVE builtin aliases for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-cde-header</b></dt> 
<dd>Generate <b>arm_cde.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-cde-builtin-def</b></dt> 
<dd>Generate ARM CDE builtin definitions for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-cde-builtin-sema</b></dt> 
<dd>Generate ARM CDE builtin sema checks for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-cde-builtin-codegen</b></dt> 
<dd>Generate ARM CDE builtin code-generator for Clang.</dd>
</dl><dl> 
<dt><b>-gen-arm-cde-builtin-aliases</b></dt> 
<dd>Generate list of valid ARM CDE builtin aliases for Clang.</dd>
</dl><dl> 
<dt><b>-gen-riscv-vector-header</b></dt> 
<dd>Generate <b>riscv_vector.h</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-riscv-vector-builtins</b></dt> 
<dd>Generate <b>riscv_vector_builtins.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-riscv-vector-builtin-codegen</b></dt> 
<dd>Generate <b>riscv_vector_builtin_cg.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-riscv-sifive-vector-builtins</b></dt> 
<dd>Generate <b>riscv_sifive_vector_builtins.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-riscv-sifive-vector-builtin-codegen</b></dt> 
<dd>Generate <b>riscv_sifive_vector_builtin_cg.inc</b> for Clang.</dd>
</dl><dl> 
<dt><b>-gen-attr-docs</b></dt> 
<dd>Generate attribute documentation.</dd>
</dl><dl> 
<dt><b>-gen-diag-docs</b></dt> 
<dd>Generate diagnostic documentation.</dd>
</dl><dl> 
<dt><b>-gen-opt-docs</b></dt> 
<dd>Generate option documentation.</dd>
</dl><dl> 
<dt><b>-gen-clang-data-collectors</b></dt> 
<dd>Generate data collectors for AST nodes.</dd>
</dl><dl> 
<dt><b>-gen-clang-test-pragma-attribute-supported-attributes</b></dt> 
<dd>Generate a list of attributes supported by <b>#pragma</b> Clang attribute for testing purposes.</dd>
</dl><h3>lldb-tblgen Options</h3> <dl> 
<dt><b>gen-lldb-option-defs</b></dt> 
<dd>Generate lldb OptionDefinition values.</dd>
</dl><dl> 
<dt><b>gen-lldb-property-defs</b></dt> 
<dd>Generate lldb PropertyDefinition values.</dd>
</dl><dl> 
<dt><b>gen-lldb-property-enum-defs</b></dt> 
<dd>Generate lldb PropertyDefinition enum values.</dd>
</dl><h3>llvm-tblgen Options</h3> <dl> 
<dt><b>-gen-asm-matcher</b></dt> 
<dd>Generate assembly instruction matcher.</dd>
</dl><dl> 
<dt><b>-match-prefix=prefix</b></dt> 
<dd>Make -gen-asm-matcher match only instructions with the given <i>prefix</i>.</dd>
</dl><dl> 
<dt><b>-gen-asm-parser</b></dt> 
<dd>Generate assembly instruction parser.</dd>
</dl><dl> 
<dt><b>-asmparsernum=n</b></dt> 
<dd>Make -gen-asm-parser emit assembly parser number <i>n</i>.</dd>
</dl><dl> 
<dt><b>-gen-asm-writer</b></dt> 
<dd>Generate assembly writer.</dd>
</dl><dl> 
<dt><b>-asmwriternum=n</b></dt> 
<dd>Make -gen-asm-writer emit assembly writer number <i>n</i>.</dd>
</dl><dl> 
<dt><b>-gen-attrs</b></dt> 
<dd>Generate attributes.</dd>
</dl><dl> 
<dt><b>-gen-automata</b></dt> 
<dd>Generate generic automata.</dd>
</dl><dl> 
<dt><b>-gen-callingconv</b></dt> 
<dd>Generate calling convention descriptions.</dd>
</dl><dl> 
<dt><b>-gen-compress-inst-emitter</b></dt> 
<dd>Generate RISC-V compressed instructions.</dd>
</dl><dl> 
<dt><b>-gen-ctags</b></dt> 
<dd>Generate ctags-compatible index.</dd>
</dl><dl> 
<dt><b>-gen-dag-isel</b></dt> 
<dd>Generate a DAG (directed acyclic graph) instruction selector.</dd>
</dl><dl> 
<dt><b>-instrument-coverage</b></dt> 
<dd>Make -gen-dag-isel generate tables to help identify the patterns matched.</dd>
</dl><dl> 
<dt><b>-omit-comments</b></dt> 
<dd>Make -gen-dag-isel omit comments. The default is false.</dd>
</dl><dl> 
<dt><b>-gen-dfa-packetizer</b></dt> 
<dd>Generate DFA Packetizer for VLIW targets.</dd>
</dl><dl> 
<dt><b>-gen-directive-decl</b></dt> 
<dd>Generate directive related declaration code (header file).</dd>
</dl><dl> 
<dt><b>-gen-directive-gen</b></dt> 
<dd>Generate directive related implementation code part.</dd>
</dl><dl> 
<dt><b>-gen-directive-impl</b></dt> 
<dd>Generate directive related implementation code.</dd>
</dl><dl> 
<dt><b>-gen-disassembler</b></dt> 
<dd>Generate disassembler.</dd>
</dl><dl> 
<dt><b>-gen-emitter</b></dt> 
<dd>Generate machine code emitter.</dd>
</dl><dl> 
<dt><b>-gen-exegesis</b></dt> 
<dd>Generate llvm-exegesis tables.</dd>
</dl><dl> 
<dt><b>-gen-fast-isel</b></dt> 
<dd>Generate a “fast” instruction selector.</dd>
</dl><dl> 
<dt><b>-gen-global-isel</b></dt> 
<dd>Generate GlobalISel selector.</dd>
</dl><dl> 
<dt><b>-gisel-coverage-file=filename</b></dt> 
<dd>Specify the file from which to retrieve coverage information.</dd>
</dl><dl> 
<dt><b>-instrument-gisel-coverage</b></dt> 
<dd>Make -gen-global-isel generate coverage instrumentation.</dd>
</dl><dl> 
<dt><b>-optimize-match-table</b></dt> 
<dd>Make -gen-global-isel generate an optimized version of the match table.</dd>
</dl><dl> 
<dt><b>-warn-on-skipped-patterns</b></dt> 
<dd>Make -gen-global-isel explain why a pattern was skipped for inclusion.</dd>
</dl><dl> 
<dt><b>-gen-global-isel-combiner</b></dt> 
<dd>Generate GlobalISel combiner.</dd>
</dl><dl> 
<dt><b>-combiners=list</b></dt> 
<dd>Make -gen-global-isel-combiner emit the specified combiners.</dd>
</dl><dl> 
<dt><b>-gicombiner-debug-cxxpreds</b></dt> 
<dd>Add debug comments to all C++ predicates emitted by -gen-global-isel-combiner</dd>
</dl><dl> 
<dt><b>-gicombiner-stop-after-parse</b></dt> 
<dd>Make -gen-global-isel-combiner stop processing after parsing rules and dump state.</dd>
</dl><dl> 
<dt><b>-gen-instr-info</b></dt> 
<dd>Generate instruction descriptions.</dd>
</dl><dl> 
<dt><b>-gen-instr-docs</b></dt> 
<dd>Generate instruction documentation.</dd>
</dl><dl> 
<dt><b>-gen-intrinsic-enums</b></dt> 
<dd>Generate intrinsic enums.</dd>
</dl><dl> 
<dt><b>-intrinsic-prefix=prefix</b></dt> 
<dd>Make -gen-intrinsic-enums generate intrinsics with this target <i>prefix</i>.</dd>
</dl><dl> 
<dt><b>-gen-intrinsic-impl</b></dt> 
<dd>Generate intrinsic information.</dd>
</dl><dl> 
<dt><b>-gen-opt-parser-defs</b></dt> 
<dd>Generate options definitions.</dd>
</dl><dl> 
<dt><b>-gen-opt-rst</b></dt> 
<dd>Generate option RST.</dd>
</dl><dl> 
<dt><b>-gen-pseudo-lowering</b></dt> 
<dd>Generate pseudo instruction lowering.</dd>
</dl><dl> 
<dt><b>-gen-register-bank</b></dt> 
<dd>Generate register bank descriptions.</dd>
</dl><dl> 
<dt><b>-gen-register-info</b></dt> 
<dd>Generate registers and register classes info.</dd>
</dl><dl> 
<dt><b>-register-info-debug</b></dt> 
<dd>Make -gen-register-info dump register information for debugging.</dd>
</dl><dl> 
<dt><b>-gen-searchable-tables</b></dt> 
<dd>Generate generic searchable tables. See TableGen BackEnds &lt;&gt; for a detailed description.</dd>
</dl><dl> 
<dt><b>-gen-subtarget</b></dt> 
<dd>Generate subtarget enumerations.</dd>
</dl><dl> 
<dt><b>-gen-x86-EVEX2VEX-tables</b></dt> 
<dd>Generate X86 EVEX to VEX compress tables.</dd>
</dl><dl> 
<dt><b>-gen-x86-fold-tables</b></dt> 
<dd>Generate X86 fold tables.</dd>
</dl><dl> 
<dt><b>-long-string-literals</b></dt> 
<dd>When emitting large string tables, prefer string literals over comma-separated char literals. This can be a readability and compile-time performance win, but upsets some compilers.</dd>
</dl><dl> 
<dt><b>-print-enums</b></dt> 
<dd>Print enumeration values for a class.</dd>
</dl><dl> 
<dt><b>-class=classname</b></dt> 
<dd>Make -print-enums print the enumeration list for the specified class.</dd>
</dl><dl> 
<dt><b>-print-sets</b></dt> 
<dd>Print expanded sets for testing DAG exprs.</dd>
</dl><h3>mlir-tblgen Options</h3> <dl> 
<dt><b>-gen-avail-interface-decls</b></dt> 
<dd>Generate availability interface declarations.</dd>
</dl><dl> 
<dt><b>-gen-avail-interface-defs</b></dt> 
<dd>Generate op interface definitions.</dd>
</dl><dl> 
<dt><b>-gen-dialect-doc</b></dt> 
<dd>Generate dialect documentation.</dd>
</dl><dl> 
<dt><b>-dialect</b></dt> 
<dd>The dialect to generate.</dd>
</dl><dl> 
<dt><b>-gen-directive-decl</b></dt> 
<dd>Generate declarations for directives (OpenMP, etc.).</dd>
</dl><dl> 
<dt><b>-gen-enum-decls</b></dt> 
<dd>Generate enum utility declarations.</dd>
</dl><dl> 
<dt><b>-gen-enum-defs</b></dt> 
<dd>Generate enum utility definitions.</dd>
</dl><dl> 
<dt><b>-gen-enum-from-llvmir-conversions</b></dt> 
<dd>Generate conversions of EnumAttrs from LLVM IR.</dd>
</dl><dl> 
<dt><b>-gen-enum-to-llvmir-conversions</b></dt> 
<dd>Generate conversions of EnumAttrs to LLVM IR.</dd>
</dl><dl> 
<dt><b>-gen-llvmir-conversions</b></dt> 
<dd>Generate LLVM IR conversions.</dd>
</dl><dl> 
<dt><b>-gen-llvmir-intrinsics</b></dt> 
<dd>Generate LLVM IR intrinsics.</dd>
</dl><dl> 
<dt><b>-llvmir-intrinsics-filter</b></dt> 
<dd>Only keep the intrinsics with the specified substring in their record name.</dd>
</dl><dl> 
<dt><b>-dialect-opclass-base</b></dt> 
<dd>The base class for the ops in the dialect we are to emit.</dd>
</dl><dl> 
<dt><b>-gen-op-decls</b></dt> 
<dd>Generate operation declarations.</dd>
</dl><dl> 
<dt><b>-gen-op-defs</b></dt> 
<dd>Generate operation definitions.</dd>
</dl><dl> 
<dt><b>-asmformat-error-is-fatal</b></dt> 
<dd>Emit a fatal error if format parsing fails.</dd>
</dl><dl> 
<dt><b>-op-exclude-regex</b></dt> 
<dd>Regular expression of name of ops to exclude (no filter if empty).</dd>
</dl><dl> 
<dt><b>-op-include-regex</b></dt> 
<dd>Regular expression of name of ops to include (no filter if empty).</dd>
</dl><dl> 
<dt><b>-gen-op-doc</b></dt> 
<dd>Generate operation documentation.</dd>
</dl><dl> 
<dt><b>-gen-pass-decls</b></dt> 
<dd>Generate operation documentation.</dd>
</dl><dl> 
<dt><b>-name namestring</b></dt> 
<dd>The name of this group of passes.</dd>
</dl><dl> 
<dt><b>-gen-pass-doc</b></dt> 
<dd>Generate pass documentation.</dd>
</dl><dl> 
<dt><b>-gen-rewriters</b></dt> 
<dd>Generate pattern rewriters.</dd>
</dl><dl> 
<dt><b>-gen-spirv-avail-impls</b></dt> 
<dd>Generate SPIR-V operation utility definitions.</dd>
</dl><dl> 
<dt><b>-gen-spirv-capability-implication</b></dt> 
<dd>Generate utility function to return implied capabilities for a given capability.</dd>
</dl><dl> 
<dt><b>-gen-spirv-enum-avail-decls</b></dt> 
<dd>Generate SPIR-V enum availability declarations.</dd>
</dl><dl> 
<dt><b>-gen-spirv-enum-avail-defs</b></dt> 
<dd>Generate SPIR-V enum availability definitions.</dd>
</dl><dl> 
<dt><b>-gen-spirv-op-utils</b></dt> 
<dd>Generate SPIR-V operation utility definitions.</dd>
</dl><dl> 
<dt><b>-gen-spirv-serialization</b></dt> 
<dd>Generate SPIR-V (de)serialization utilities and functions.</dd>
</dl><dl> 
<dt><b>-gen-struct-attr-decls</b></dt> 
<dd>Generate struct utility declarations.</dd>
</dl><dl> 
<dt><b>-gen-struct-attr-defs</b></dt> 
<dd>Generate struct utility definitions.</dd>
</dl><dl> 
<dt><b>-gen-typedef-decls</b></dt> 
<dd>Generate TypeDef declarations.</dd>
</dl><dl> 
<dt><b>-gen-typedef-defs</b></dt> 
<dd>Generate TypeDef definitions.</dd>
</dl><dl> 
<dt><b>-typedefs-dialect name</b></dt> 
<dd>Generate types for this dialect.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>*-tblgen</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
