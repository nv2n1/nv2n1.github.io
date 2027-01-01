---
title: "Coccilib(3)"
name: "coccilib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coccilib/"
description: "Coccilib – Library of functions for use with Coccinelle OCaml script code"
---

<p>Coccilib – Library of functions for use with Coccinelle OCaml script code</p> <h2>MODULE</h2>
<p>Module Coccilib</p> <h2>DOCUMENTATION</h2>
<p>Module <b>Coccilib</b> <br/> : <b>sig end</b></p>
<p><b>===</b> <b>Positions</b> <b>===</b></p>
<p><i>type pos</i> = { <br/> current_element : <b>string</b> ; <br/> current_element_line : <b>int</b> ; <br/> current_element_col : <b>int</b> ; <br/> current_element_line_end : <b>int</b> ; <br/> current_element_col_end : <b>int</b> ; <br/> file : <b>string</b> ; <br/> line : <b>int</b> ; <br/> col : <b>int</b> ; <br/> line_end : <b>int</b> ; <br/> col_end : <b>int</b> ; <br/> }</p>

<p>A value of type <b>pos</b> describes a position in a source file. <b>current_element</b> is the name of the function containing the matched position; <b>current_element_line</b> is the number of the line containing the first character of the function containing the matched position; <b>current_element_col</b> is the (0-based) column containing the first character of the function containing the matched position; <b>current_element_line_end</b> is the number of the line containing the last character of the function containing the matched position; <b>current_element_col_end</b> is the (0-based) column containing the last character of the function containing the matched position <b>file</b> is the name of the file containing the matched position; <b>line</b> is the number of the line containing the first character of the matched position; <b>col</b> is the (0-based) column containing the first character of the matched position; <b>line_end</b> is the number of the line containing the last character of the matched position; <b>col_end</b> is the (0-based) column containing the last character of the matched position.</p>

<p><b>===</b> <b>Abstract Syntax Tree</b> <b>===</b></p>
<p><i>type param_type</i> <br/> = <br/> | Pos <b>of</b> <b>pos list</b> <br/> | Str <b>of</b> <b>string</b> <br/> | Type <b>of</b> <b>Ast_c.fullType</b> <br/> | Init <b>of</b> <b>Ast_c.initialiser</b> <br/> | InitList <b>of</b> <b>Ast_c.initialiser Ast_c.wrap2 list</b> <br/> | Int <b>of</b> <b>int</b> <br/> | Param <b>of</b> <b>Ast_c.parameterType</b> <br/> | ParamList <b>of</b> <b>Ast_c.parameterType Ast_c.wrap2 list</b> <br/> | Expr <b>of</b> <b>Ast_c.expression</b> <br/> | ExprList <b>of</b> <b>Ast_c.argument Ast_c.wrap2 list</b> <br/> | Decl <b>of</b> <b>Ast_c.declaration</b> <br/> | Field <b>of</b> <b>Ast_c.field</b> <br/> | FieldList <b>of</b> <b>Ast_c.field list</b> <br/> | Stmt <b>of</b> <b>Ast_c.statement</b></p>

<p><i>val make_ident</i> : <b>string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make an identifier</p>

<p><i>val make_expr</i> : <b>string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make an expression</p>

<p><i>val make_expr_with_env</i> : <b>string -&gt; string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make an expression in a type environment. The first argument is a string containing any C variable declarations needed to make the environment and the second argument is a string containing the expression.</p>

<p><i>val make_stmt</i> : <b>string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a single statement</p>

<p><i>val make_stmt_in_env</i> : <b>string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a single statement in a type environment. The first argument is a string containing any C variable declarations needed to make the environment and the second argument is a string containing the statement.</p>

<p><i>val make_type</i> : <b>string -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a type</p>

<p><i>val make_listlen</i> : <b>int -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a list length, for parameter lists, expression lists, etc.</p>

<p><i>val make_full_position</i> : <b>string -&gt; string -&gt; int -&gt; int -&gt; int -&gt; int -&gt; int -&gt; int -&gt; int -&gt; int -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a position. The arguments are the file name, the function or other toplevel element containing the position, the starting line of the containing element, the starting column of the containing element, the ending line of the containing element, the ending column of the containing element, the starting line of the created position, the starting column of the created position, the ending line of the created position, and the ending column of the created position.</p>

<p>start at 0. The ending line is the one that contains the last character of what is to be matched. The ending character is one past the last character of the thing to be matched. The containing element position will be a default value.</p>
<p><i>val make_position</i> : <b>string -&gt; string -&gt; int -&gt; int -&gt; int -&gt; int -&gt; Ast_c.metavar_binding_kind</b></p>
<p>Make a position. The arguments are the file name, the function or other toplevel element containing the position, the starting line, the starting column, the ending line, and the ending column. Lines start at 1. Columns start at 0. The ending line is the one that contains the last character of what is to be matched. The ending character is one past the last character of the thing to be matched. The containing element position will be a default value.</p>

<p><b>===</b> <b>Match management functions</b> <b>===</b></p>
<p><i>val include_match</i> : <b>bool -&gt; unit</b></p>
<p>If the argument is true, retain the environment with respect to which the ocaml script code is being executed for use in subsequent rules. If the argument is false, discard this environment. By default, the environment is retained.</p>

<p><i>val exit</i> : <b>unit -&gt; unit</b></p>
<p>If called, aborts the treatment of the current file. All previous changes take effect.</p>

<p><i>val dir</i> : <b>unit -&gt; string</b></p>
<p>Returns the directory on which spatch was launched.</p>

<p><i>val files</i> : <b>unit -&gt; string list</b></p>
<p>Returns the list of files on which spatch is currently working. The result is the empty list if spatch is not currently working on any file (eg, in an initialize or finalize rule).</p>

<p><i>val cocci_version</i> : <b>unit -&gt; string</b></p>
<p>Returns a string indicating the current version. Note that if Coccinelle has been modified since a release, the version number will be postfixed with &quot;-dirty&quot;.</p>

<p><i>val print_main</i> : <b>?color:string -&gt; string -&gt; pos list -&gt; unit</b></p>
<p>Print information about a main position using org mode.</p>

<p><i>val print_sec</i> : <b>?color:string -&gt; string -&gt; pos list -&gt; unit</b></p>
<p>Print information about a single secondary position using org mode.</p>

<p><i>val print_secs</i> : <b>?color:string -&gt; string -&gt; pos list -&gt; unit</b></p>
<p>Print information about a list of secondary positions using org mode.</p>

 <h2>REFERENCES</h2>
<p>Y. Padioleau, J.L. Lawall, R.R Hansen, G. Muller &quot;Documenting and Automating Collateral Evolutions in Linux Device Driver&quot; <i>EuroSys 2008,</i> Glasgow, Scotland (April 2008) pp. 247-260.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Julia Lawall &lt;Julia.Lawall@lip6.fr&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Send a mail to &lt;cocci@inria.fr&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, DIKU, University of Copenhagen and INRIA. Copyright 2012-2015, INRIA.</p>
