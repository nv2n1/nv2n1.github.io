---

title: "globus_rsl_value_print_recursive(3)"
name: "globus_rsl_value_print_recursive"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rsl_value_print_recursive/"
description: "globus_rsl_print – RSL Display"
---

<p>globus_rsl_print – RSL Display</p>
<p> <br/> - RSL Display.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_rsl_value_print_recursive (globus_rsl_value_t *globus_rsl_value_ptr) Print the value of a globus_rsl_value_t to standard output. char * globus_rsl_get_operator (int my_op) Get the string representation of an RSL operator. int globus_rsl_print_recursive (globus_rsl_t *ast_node) Print the value of an RSL syntax tree to standard output. char * globus_rsl_unparse (globus_rsl_t *rsl_spec) Convert an RSL parse tree to a string. char * globus_rsl_value_unparse (globus_rsl_value_t *rsl_value) Convert an RSL value pointer to a string.</p><h2>Detailed Description</h2>
<p>RSL Display.</p>

 <h2>Function Documentation</h2> <h3>char * globus_rsl_get_operator (int my_op)</h3>
<p>Get the string representation of an RSL operator. The <b>globus_rsl_get_operator()</b> function returns a pointer to a static string that represents the RSL operator passed in via the <i>my_op</i> parameter. If the operator is not value, then <b>globus_rsl_get_operator()</b> returns a pointer to the string &quot;??&quot;</p>

<p><b>Parameters</b></p>
<p><i>my_op</i> The RSL operator to return.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_get_operator()</b> function returns a pointer to the string representation of the <i>my_op</i> parameter, or &quot;??&quot; if that value is not a value RSL operator.</p> <h3>int globus_rsl_print_recursive (globus_rsl_t * ast_node)</h3>
<p>Print the value of an RSL syntax tree to standard output. The <b>globus_rsl_print_recursive()</b> function prints a string representation of the RSL syntax tree pointed to by the <i>ast_node</i> parameter to standard output. This function is not reentrant.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> A pointer to the RSL syntax tree to display.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_print_recursive()</b> function always returns <i>GLOBUS_SUCCESS</i>.</p> <h3>char * globus_rsl_unparse (globus_rsl_t * rsl_spec)</h3>
<p>Convert an RSL parse tree to a string. The <b>globus_rsl_unparse()</b> function returns a new string which can be parsed into the RSL syntax tree passed as the <i>rsl_spec</i> parameter. The caller is responsible for freeing this string.</p>

<p><b>Parameters</b></p>
<p><i>rsl_spec</i> A pointer to the RSL syntax tree to unparse.</p>
<p><b>Returns</b></p>
<p>Upon success, the <b>globus_rsl_unparse()</b> function returns a new string which represents the RSL parse tree passed as the <i>rsl_spec</i> parameter. If an error occurs, <b>globus_rsl_unparse()</b> returns NULL.</p> <h3>int globus_rsl_value_print_recursive (globus_rsl_value_t * globus_rsl_value_ptr)</h3>
<p>Print the value of a globus_rsl_value_t to standard output. The <b>globus_rsl_value_print_recursive()</b> function prints a string representation of the RSL value node pointed to by the <i>globus_rsl_value_ptr</i> parameter to standard output. This function is not reentrant.</p>

<p><b>Parameters</b></p>
<p><i>globus_rsl_value_ptr</i> A pointer to the RSL value to display.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_print_recursive()</b> function always returns <i>GLOBUS_SUCCESS</i>.</p> <h3>char * globus_rsl_value_unparse (globus_rsl_value_t * rsl_value)</h3>
<p>Convert an RSL value pointer to a string. The <b>globus_rsl_value_unparse()</b> function returns a new string which can be parsed into the value of an RSL relation that has the same syntactic meaning as the <i>rsl_value</i> parameter. The caller is responsible for freeing this string.</p>

<p><b>Parameters</b></p>
<p><i>rsl_value</i> A pointer to the RSL value node to unparse.</p>
<p><b>Returns</b></p>
<p>Upon success, the <b>globus_rsl_value_unparse()</b> function returns a new string which represents the RSL value ndoe passed as the <i>rsl_value</i> parameter. If an error occurs, <b>globus_rsl_value_unparse()</b> returns NULL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
