---
title: "Ast_mapper(3)"
name: "ast_mapper"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_mapper/"
description: "Ast_mapper – The interface of a -ppx rewriter"
---

<p>Ast_mapper – The interface of a -ppx rewriter</p> <h2>Module</h2>
<p>Module Ast_mapper</p> <h2>Documentation</h2>
<p>Module <b>Ast_mapper</b> <br/> : <b>sig end</b></p>

<p>The interface of a -ppx rewriter</p>
<p>A -ppx rewriter is a program that accepts a serialized abstract syntax tree and outputs another, possibly modified, abstract syntax tree. This module encapsulates the interface between the compiler and the -ppx rewriters, handling such details as the serialization format, forwarding of command-line flags, and storing state.</p>

<p><b>Ast_mapper.mapper</b> enables AST rewriting using open recursion. A typical mapper would be based on <b>Ast_mapper.default_mapper</b> , a deep identity mapper, and will fall back on it for handling the syntax it does not modify. For example:</p>

<pre>open Asttypes
open Parsetree
open Ast_mapper

let test_mapper argv =
  { default_mapper with
    expr = fun mapper expr -&gt;
      match expr with
      | { pexp_desc = Pexp_extension ({ txt = &quot;test&quot; }, PStr [])} -&gt;
        Ast_helper.Exp.constant (Pconst_integer (&quot;42&quot;, None))
      | other -&gt; default_mapper.expr mapper other; }

let () =
  register &quot;ppx_test&quot; test_mapper
</pre>
<p>This -ppx rewriter, which replaces <b>[%test]</b> in expressions with the constant <b>42</b> , can be compiled using <b>ocamlc -o ppx_test -I +compiler-libs ocamlcommon.cma ppx_test.ml</b> .</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

 <h3>A generic Parsetree mapper</h3>
<p><i>type mapper</i> = { <br/> attribute : <b>mapper -&gt; Parsetree.attribute -&gt; Parsetree.attribute</b> ; <br/> attributes : <b>mapper -&gt; Parsetree.attribute list -&gt; Parsetree.attribute list</b> ; <br/> binding_op : <b>mapper -&gt; Parsetree.binding_op -&gt; Parsetree.binding_op</b> ; <br/> case : <b>mapper -&gt; Parsetree.case -&gt; Parsetree.case</b> ; <br/> cases : <b>mapper -&gt; Parsetree.case list -&gt; Parsetree.case list</b> ; <br/> class_declaration : <b>mapper -&gt;</b> <b>Parsetree.class_declaration -&gt; Parsetree.class_declaration</b> ; <br/> class_description : <b>mapper -&gt;</b> <b>Parsetree.class_description -&gt; Parsetree.class_description</b> ; <br/> class_expr : <b>mapper -&gt; Parsetree.class_expr -&gt; Parsetree.class_expr</b> ; <br/> class_field : <b>mapper -&gt; Parsetree.class_field -&gt; Parsetree.class_field</b> ; <br/> class_signature : <b>mapper -&gt; Parsetree.class_signature -&gt; Parsetree.class_signature</b> ; <br/> class_structure : <b>mapper -&gt; Parsetree.class_structure -&gt; Parsetree.class_structure</b> ; <br/> class_type : <b>mapper -&gt; Parsetree.class_type -&gt; Parsetree.class_type</b> ; <br/> class_type_declaration : <b>mapper -&gt;</b> <b>Parsetree.class_type_declaration -&gt; Parsetree.class_type_declaration</b> ; <br/> class_type_field : <b>mapper -&gt; Parsetree.class_type_field -&gt; Parsetree.class_type_field</b> ; <br/> constant : <b>mapper -&gt; Parsetree.constant -&gt; Parsetree.constant</b> ; <br/> constructor_declaration : <b>mapper -&gt;</b> <b>Parsetree.constructor_declaration -&gt; Parsetree.constructor_declaration</b> ; <br/> directive_argument : <b>mapper -&gt;</b> <b>Parsetree.directive_argument -&gt; Parsetree.directive_argument</b> ; <br/> expr : <b>mapper -&gt; Parsetree.expression -&gt; Parsetree.expression</b> ; <br/> extension : <b>mapper -&gt; Parsetree.extension -&gt; Parsetree.extension</b> ; <br/> extension_constructor : <b>mapper -&gt;</b> <b>Parsetree.extension_constructor -&gt; Parsetree.extension_constructor</b> ; <br/> include_declaration : <b>mapper -&gt;</b> <b>Parsetree.include_declaration -&gt; Parsetree.include_declaration</b> ; <br/> include_description : <b>mapper -&gt;</b> <b>Parsetree.include_description -&gt; Parsetree.include_description</b> ; <br/> label_declaration : <b>mapper -&gt;</b> <b>Parsetree.label_declaration -&gt; Parsetree.label_declaration</b> ; <br/> location : <b>mapper -&gt; Location.t -&gt; Location.t</b> ; <br/> module_binding : <b>mapper -&gt; Parsetree.module_binding -&gt; Parsetree.module_binding</b> ; <br/> module_declaration : <b>mapper -&gt;</b> <b>Parsetree.module_declaration -&gt; Parsetree.module_declaration</b> ; <br/> module_substitution : <b>mapper -&gt;</b> <b>Parsetree.module_substitution -&gt; Parsetree.module_substitution</b> ; <br/> module_expr : <b>mapper -&gt; Parsetree.module_expr -&gt; Parsetree.module_expr</b> ; <br/> module_type : <b>mapper -&gt; Parsetree.module_type -&gt; Parsetree.module_type</b> ; <br/> module_type_declaration : <b>mapper -&gt;</b> <b>Parsetree.module_type_declaration -&gt; Parsetree.module_type_declaration</b> ; <br/> open_declaration : <b>mapper -&gt; Parsetree.open_declaration -&gt; Parsetree.open_declaration</b> ; <br/> open_description : <b>mapper -&gt; Parsetree.open_description -&gt; Parsetree.open_description</b> ; <br/> package_type : <b>mapper -&gt; Parsetree.package_type -&gt; Parsetree.package_type</b> ; <br/> pat : <b>mapper -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b> ; <br/> payload : <b>mapper -&gt; Parsetree.payload -&gt; Parsetree.payload</b> ; <br/> signature : <b>mapper -&gt; Parsetree.signature -&gt; Parsetree.signature</b> ; <br/> signature_item : <b>mapper -&gt; Parsetree.signature_item -&gt; Parsetree.signature_item</b> ; <br/> structure : <b>mapper -&gt; Parsetree.structure -&gt; Parsetree.structure</b> ; <br/> structure_item : <b>mapper -&gt; Parsetree.structure_item -&gt; Parsetree.structure_item</b> ; <br/> toplevel_directive : <b>mapper -&gt;</b> <b>Parsetree.toplevel_directive -&gt; Parsetree.toplevel_directive</b> ; <br/> toplevel_phrase : <b>mapper -&gt; Parsetree.toplevel_phrase -&gt; Parsetree.toplevel_phrase</b> ; <br/> typ : <b>mapper -&gt; Parsetree.core_type -&gt; Parsetree.core_type</b> ; <br/> type_declaration : <b>mapper -&gt; Parsetree.type_declaration -&gt; Parsetree.type_declaration</b> ; <br/> type_extension : <b>mapper -&gt; Parsetree.type_extension -&gt; Parsetree.type_extension</b> ; <br/> type_exception : <b>mapper -&gt; Parsetree.type_exception -&gt; Parsetree.type_exception</b> ; <br/> type_kind : <b>mapper -&gt; Parsetree.type_kind -&gt; Parsetree.type_kind</b> ; <br/> value_binding : <b>mapper -&gt; Parsetree.value_binding -&gt; Parsetree.value_binding</b> ; <br/> value_description : <b>mapper -&gt;</b> <b>Parsetree.value_description -&gt; Parsetree.value_description</b> ; <br/> with_constraint : <b>mapper -&gt; Parsetree.with_constraint -&gt; Parsetree.with_constraint</b> ; <br/> }</p>

<p>A mapper record implements one &quot;method&quot; per syntactic category, using an open recursion style: each method takes as its first argument the mapper to be applied to children in the syntax tree.</p>

<p><i>val default_mapper</i> : <b>mapper</b></p>
<p>A default mapper, which implements a &quot;deep identity&quot; mapping.</p>

 <h3>Apply mappers to compilation units</h3>
<p><i>val tool_name</i> : <b>unit -&gt; string</b></p>
<p>Can be used within a ppx preprocessor to know which tool is calling it <b>&quot;ocamlc&quot;</b> , <b>&quot;ocamlopt&quot;</b> , <b>&quot;ocamldoc&quot;</b> , <b>&quot;ocamldep&quot;</b> , <b>&quot;ocaml&quot;</b> , ... Some global variables that reflect command-line options are automatically synchronized between the calling tool and the ppx preprocessor: <b>Clflags.include_dirs</b> , <b>Clflags.hidden_include_dirs</b> , <b>Load_path</b> , <b>Clflags.open_modules</b> , <b>Clflags.for_package</b> , <b>Clflags.debug</b> .</p>

<p><i>val apply</i> : <b>source:string -&gt; target:string -&gt; mapper -&gt; unit</b></p>
<p>Apply a mapper (parametrized by the unit name) to a dumped parsetree found in the <b>source</b> file and put the result in the <b>target</b> file. The <b>structure</b> or <b>signature</b> field of the mapper is applied to the implementation or interface.</p>

<p><i>val run_main</i> : <b>(string list -&gt; mapper) -&gt; unit</b></p>
<p>Entry point to call to implement a standalone -ppx rewriter from a mapper, parametrized by the command line arguments. The current unit name can be obtained from <b>Location.input_name</b> . This function implements proper error reporting for uncaught exceptions.</p>

 <h3>Registration API</h3>
<p><i>val register_function</i> : <b>(string -&gt; (string list -&gt; mapper) -&gt; unit) ref</b></p>

<p><i>val register</i> : <b>string -&gt; (string list -&gt; mapper) -&gt; unit</b></p>
<p>Apply the <b>register_function</b> . The default behavior is to run the mapper immediately, taking arguments from the process command line. This is to support a scenario where a mapper is linked as a stand-alone executable.</p>
<p>It is possible to overwrite the <b>register_function</b> to define &quot;-ppx drivers&quot;, which combine several mappers in a single process. Typically, a driver starts by defining <b>register_function</b> to a custom implementation, then lets ppx rewriters (linked statically or dynamically) register themselves, and then run all or some of them. It is also possible to have -ppx drivers apply rewriters to only specific parts of an AST.</p>
<p>The first argument to <b>register</b> is a symbolic name to be used by the ppx driver.</p>

 <h3>Convenience functions to write mappers</h3>
<p><i>val map_opt</i> : <b>('a -&gt; 'b) -&gt; 'a option -&gt; 'b option</b></p>

<p><i>val extension_of_error</i> : <b>Location.error -&gt; Parsetree.extension</b></p>
<p>Encode an error into an 'ocaml.error' extension node which can be inserted in a generated Parsetree. The compiler will be responsible for reporting the error.</p>

<p><i>val attribute_of_warning</i> : <b>Location.t -&gt; string -&gt; Parsetree.attribute</b></p>
<p>Encode a warning message into an 'ocaml.ppwarning' attribute which can be inserted in a generated Parsetree. The compiler will be responsible for reporting the warning.</p>

 <h3>Helper functions to call external mappers</h3>
<p><i>val add_ppx_context_str</i> : <b>tool_name:string -&gt; Parsetree.structure -&gt; Parsetree.structure</b></p>
<p>Extract information from the current environment and encode it into an attribute which is prepended to the list of structure items in order to pass the information to an external processor.</p>

<p><i>val add_ppx_context_sig</i> : <b>tool_name:string -&gt; Parsetree.signature -&gt; Parsetree.signature</b></p>
<p>Same as <b>add_ppx_context_str</b> , but for signatures.</p>

<p><i>val drop_ppx_context_str</i> : <b>restore:bool -&gt; Parsetree.structure -&gt; Parsetree.structure</b></p>
<p>Drop the ocaml.ppx.context attribute from a structure. If <b>restore</b> is true, also restore the associated data in the current process.</p>

<p><i>val drop_ppx_context_sig</i> : <b>restore:bool -&gt; Parsetree.signature -&gt; Parsetree.signature</b></p>
<p>Same as <b>drop_ppx_context_str</b> , but for signatures.</p>

 <h3>Cookies</h3>
<p>Cookies are used to pass information from a ppx processor to a further invocation of itself, when called from the OCaml toplevel (or other tools that support cookies).</p>
<p><i>val set_cookie</i> : <b>string -&gt; Parsetree.expression -&gt; unit</b></p>

<p><i>val get_cookie</i> : <b>string -&gt; Parsetree.expression option</b></p>
