---

title: "globus_rsl_value_list_literal_replace(3)"
name: "globus_rsl_value_list_literal_replace"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rsl_value_list_literal_replace/"
description: "globus_rsl_memory – RSL Memory Management"
---

<p>globus_rsl_memory – RSL Memory Management</p>
<p> <br/> - RSL Memory Management.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_rsl_t * globus_rsl_copy_recursive (globus_rsl_t *ast_node) Create a deep copy of an RSL syntax tree. globus_rsl_value_t * globus_rsl_value_copy_recursive (globus_rsl_value_t *globus_rsl_value_ptr) Create a deep copy of an RSL value. int globus_rsl_value_free (globus_rsl_value_t *val) Free an RSL value node. int globus_rsl_free (globus_rsl_t *ast_node) Free an RSL syntax tree node. int globus_rsl_value_free_recursive (globus_rsl_value_t *globus_rsl_value_ptr) Free an RSL value and all its child nodes. int globus_rsl_free_recursive (globus_rsl_t *ast_node) Free an RSL syntax tree and all its child nodes. int globus_rsl_value_list_literal_replace (globus_list_t *value_list, char *string_value) Replace the first value in a value list with a literal. int globus_rsl_value_eval (globus_rsl_value_t *ast_node, globus_symboltable_t *symbol_table, char **string_value, int rsl_substitution_flag) Evaluate RSL substitions in an RSL value node. int globus_rsl_eval (globus_rsl_t *ast_node, globus_symboltable_t *symbol_table) Evaluate an RSL syntax tree.</p><h2>Detailed Description</h2>
<p>RSL Memory Management.</p>

 <h2>Function Documentation</h2> <h3>globus_rsl_t * globus_rsl_copy_recursive (globus_rsl_t * ast_node)</h3>
<p>Create a deep copy of an RSL syntax tree. The <b>globus_rsl_copy_recursive()</b> function performs a deep copy of the RSL syntax tree pointed to by the <i>ast_node</i> parameter. All RSL nodes, value nodes, variable names, attributes, and literals will be copied to the return value.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> An RSL syntax tree to copy.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_copy_recursive()</b> function returns a copy of its input parameter that that can be used after the <i>ast_node</i> and its values have been freed. If an error occurs, <b>globus_rsl_copy_recursive()</b> returns NULL.</p> <h3>int globus_rsl_eval (globus_rsl_t * ast_node, globus_symboltable_t * symbol_table)</h3>
<p>Evaluate an RSL syntax tree. The <b>globus_rsl_eval()</b> function modifies the RSL parse tree pointed to by its <i>ast_node</i> parameter by replacing all RSL substitution variable reference nodes with the literal values those variables evaluate to based on the current scope of the symbol table pointed to by the <i>symbol_table</i> parameter. It also combines string concatenations into literal string values. Any nodes which are replaced by this function are freed using <b>globus_rsl_value_free_recursive()</b>.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> A pointer to the RSL syntax tree to evaluate.
<br/>
<i>symbol_table</i> A symbol table containing current definitions of the RSL substitutions which can occur in this evaluation scope.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_eval()</b> returns <i>GLOBUS_SUCCESS</i>, and replaces all RSL substitution values and concatenations in <i>ast_node</i> or its child nodes with the evaluated forms described above. If an error occurs, <b>globus_rsl_eval()</b> returns a non-zero value.</p> <h3>int globus_rsl_free (globus_rsl_t * ast_node)</h3>
<p>Free an RSL syntax tree node. The <b>globus_rsl_free()</b> function frees the RSL syntax tree node pointed to by the <i>ast_node</i> parameter. This only frees the RSL syntax tree node itself, and not any boolean operands, relation names, or values associated with the node.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL syntax tree node to free.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_free()</b> function always returns GLOBUS_SUCCESS.</p> <h3>int globus_rsl_free_recursive (globus_rsl_t * ast_node)</h3>
<p>Free an RSL syntax tree and all its child nodes. The <b>globus_rsl_free_recursive()</b> function frees the RSL syntax tree pointed to by the <i>ast_node</i> parameter, including all boolean operands, attribute names, and values. Any pointers to these are no longer valid after <b>globus_rsl_free_recursive()</b> returns.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> An RSL parse tree to free.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_free_recursive()</b> function always returns GLOBUS_SUCCESS.</p> <h3>globus_rsl_value_t * globus_rsl_value_copy_recursive (globus_rsl_value_t * globus_rsl_value_ptr)</h3>
<p>Create a deep copy of an RSL value. The <b>globus_rsl_value_copy_recursive()</b> function performs a deep copy of the RSL value pointed to by the <i>globus_rsl_value_ptr</i> parameter. All variable names, attributes, literals, and value lists will be copied to the return value.</p>

<p><b>Parameters</b></p>
<p><i>globus_rsl_value_ptr</i> A pointer to an RSL value to copy.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_copy_recursive()</b> function returns a copy of its input parameter that that can be used after the <i>globus_rsl_value_ptr</i> and its values have been freed. If an error occurs, <b>globus_rsl_value_copy_recursive()</b> returns NULL.</p> <h3>int globus_rsl_value_eval (globus_rsl_value_t * ast_node, globus_symboltable_t * symbol_table, char ** string_value, int rsl_substitution_flag)</h3>
<p>Evaluate RSL substitions in an RSL value node. The <b>globus_rsl_value_eval()</b> function modifies the value pointed to by its <i>ast_node</i> parameter by replacing all RSL substitution variable reference nodes with the literal values those variables evaluate to based on the current scope of the symbol table pointed to by the <i>symbol_table</i> parameter. It also combines string concatenations into literal string values. Any nodes which are replaced by this function are freed using <b>globus_rsl_value_free_recursive()</b>.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> A pointer to the RSL value node to evaluate.
<br/>
<i>symbol_table</i> A symbol table containing current definitions of the RSL substitutions which can occur in this evaluation scope.
<br/>
<i>string_value</i> An output parameter which is set to point to the value of the string returned by evaluating the value node pointed to by <i>ast_node</i> if it evaluates to a literal value. list pointed to by the <i>value_list</i> parameter.
<br/>
<i>rsl_substitution_flag</i> A flag indicating whether the node pointed to by the <i>ast_node</i> parameter defines RSL substition variables.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_eval()</b> returns <i>GLOBUS_SUCCESS</i>, and replaces any RSL substitution values in the node pointed to by the <i>ast_node</i> parameter. If the node evaluates to a single literal, the <i>string_value</i> parameter is modified to point to the value of that literal. If an error occurs, <b>globus_rsl_value_eval()</b> returns a non-zero value.</p> <h3>int globus_rsl_value_free (globus_rsl_value_t * val)</h3>
<p>Free an RSL value node. The <b>globus_rsl_value_free()</b> function frees the RSL value pointed to by the <i>val</i> parameter. This only frees the RSL value node itself, and not any sequence or string values associated with that node.</p>

<p><b>Parameters</b></p>
<p><i>val</i> The RSL value node to free.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_free()</b> function always returns GLOBUS_SUCCESS.</p> <h3>int globus_rsl_value_free_recursive (globus_rsl_value_t * globus_rsl_value_ptr)</h3>
<p>Free an RSL value and all its child nodes. The <b>globus_rsl_free_recursive()</b> function frees the RSL value node pointed to by the <i>globus_rsl_value_ptr</i>, including all literal strings, variable names, and value sequences. Any pointers to these are no longer valid after <b>globus_rsl_value_free_recursive()</b> returns.</p>

<p><b>Parameters</b></p>
<p><i>globus_rsl_value_ptr</i> An RSL value node to free.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_free_recursive()</b> function always returns GLOBUS_SUCCESS.</p> <h3>int globus_rsl_value_list_literal_replace (globus_list_t * value_list, char * string_value)</h3>
<p>Replace the first value in a value list with a literal. The <b>globus_rsl_value_list_literal_replace()</b> function replaces the first value in the list pointed to by the <i>value_list</i> parameter with a new value node that is a literal string node pointing to the value of the <i>string_value</i> parameter, freeing the old value.</p>

<p><b>Parameters</b></p>
<p><i>value_list</i> The RSL value list to modify by replacing its first element.
<br/>
<i>string_value</i> The new string value to use as a literal first element of the list pointed to by the <i>value_list</i> parameter.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_list_literal_replace()</b> returns <i>GLOBUS_SUCCESS</i>, frees the current first value of <i>value_list</i> and replaces it with a new literal string node pointing to the value of the <i>string_value</i> parameter. If an error occurs, <b>globus_rsl_value_list_literal_replace()</b> returns 1.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
