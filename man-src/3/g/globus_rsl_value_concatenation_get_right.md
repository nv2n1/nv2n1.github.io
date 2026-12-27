---

title: "globus_rsl_value_concatenation_get_right(3)"
name: "globus_rsl_value_concatenation_get_right"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rsl_value_concatenation_get_right/"
description: "globus_rsl_accessor – RSL Accessor Functions"
---

<p>globus_rsl_accessor – RSL Accessor Functions</p>
<p> <br/> - RSL Accessor Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_rsl_boolean_get_operator (globus_rsl_t *ast_node) Get the RSL operator used in a boolean RSL composition. globus_list_t * globus_rsl_boolean_get_operand_list (globus_rsl_t *ast_node) Get the RSL operand list from a boolean RSL composition. globus_list_t ** globus_rsl_boolean_get_operand_list_ref (globus_rsl_t *boolean_node) Get a reference to the RSL operand list from a boolean RSL composition. char * globus_rsl_relation_get_attribute (globus_rsl_t *ast_node) Get an RSL relation attribute name. int globus_rsl_relation_get_operator (globus_rsl_t *ast_node) Get an RSL relation operator. globus_rsl_value_t * globus_rsl_relation_get_value_sequence (globus_rsl_t *ast_node) Get the value of an RSL relation. globus_rsl_value_t * globus_rsl_relation_get_single_value (globus_rsl_t *ast_node) Get the single value of an RSL relation. char * globus_rsl_value_literal_get_string (globus_rsl_value_t *literal_node) Get the string value of an RSL literal. globus_list_t * globus_rsl_value_sequence_get_value_list (globus_rsl_value_t *sequence_node) Get the value list from an RSL value sequence. globus_rsl_value_t * globus_rsl_value_variable_get_sequence (globus_rsl_value_t *variable_node) Get the value sequence from an RSL variable reference. char * globus_rsl_value_variable_get_name (globus_rsl_value_t *variable_node) Get the name of an RSL variable reference. char * globus_rsl_value_variable_get_default (globus_rsl_value_t *variable_node) Get the default value of an RSL variable reference. int globus_rsl_value_variable_get_size (globus_rsl_value_t *variable_node) Get the size of the value list within an RSL variable reference node. globus_rsl_value_t * globus_rsl_value_concatenation_get_left (globus_rsl_value_t *concatenation_node) Get the left side of a concatenation value. globus_rsl_value_t * globus_rsl_value_concatenation_get_right (globus_rsl_value_t *concatenation_node) Get the right side of a concatenation value. globus_list_t ** globus_rsl_value_sequence_get_list_ref (globus_rsl_value_t *sequence_node) Get a reference to the list of values in a sequence.</p><h2>Detailed Description</h2>
<p>RSL Accessor Functions.</p>

 <h2>Function Documentation</h2> <h3>globus_list_t * globus_rsl_boolean_get_operand_list (globus_rsl_t * ast_node)</h3>
<p>Get the RSL operand list from a boolean RSL composition. The <b>globus_rsl_boolean_get_operand_list()</b> function returns the list of RSL syntax tree nodes that is joined by a boolean composition.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL syntax tree to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_boolean_get_operand_list()</b> returns a pointer to a list of RSL syntax tree nodes that are the operand of a boolean composition operation. If an error occurs, <b>globus_rsl_boolean_get_operand_list()</b> returns NULL.</p> <h3>globus_list_t ** globus_rsl_boolean_get_operand_list_ref (globus_rsl_t * boolean_node)</h3>
<p>Get a reference to the RSL operand list from a boolean RSL composition. The <b>globus_rsl_boolean_get_operand_list_ref()</b> function returns a pointer to the list of RSL syntax tree nodes that is joined by a boolean composition. If this list is modified, then the value of boolean syntax tree is modified.</p>

<p><b>Parameters</b></p>
<p><i>boolean_node</i> The RSL syntax tree to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_boolean_get_operand_list_ref()</b> returns a pointer to the list pointer in the RSL syntax tree data structure. This list can be modified to change the oprands of the boolean operation. If an error occurs, <b>globus_rsl_boolean_get_operand_list_ref()</b> returns NULL.</p> <h3>int globus_rsl_boolean_get_operator (globus_rsl_t * ast_node)</h3>
<p>Get the RSL operator used in a boolean RSL composition. The <b>globus_rsl_boolean_get_operator()</b> function returns the operator that is used by the boolean RSL composition.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL syntax tree to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_boolean_get_operator()</b> returns one of GLOBUS_RSL_AND, GLOBUS_RSL_OR, GLOBUS_RSL_MULTIREQ. If an error occurs, <b>globus_rsl_boolean_get_operator()</b> returns -1.</p> <h3>char * globus_rsl_relation_get_attribute (globus_rsl_t * ast_node)</h3>
<p>Get an RSL relation attribute name. The <b>globus_rsl_relation_get_attribute()</b> function returns a pointer to the name of the attribute in an RSL relation. This return value is a shallow reference to the attribute name.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL relation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_relation_get_attribute()</b> returns a pointer to the name of the attribute of the relation. If an error occurs, <b>globus_rsl_relation_get_attribute()</b> returns NULL.</p> <h3>int globus_rsl_relation_get_operator (globus_rsl_t * ast_node)</h3>
<p>Get an RSL relation operator. The <b>globus_rsl_relation_get_operator()</b> function returns the operation type represented by the RSL relation node pointed to by the <i>ast_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL relation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_relation_get_operator()</b> returns one of GLOBUS_RSL_EQ, GLOBUS_RSL_NEQ, GLOBUS_RSL_GT, GLOBUS_RSL_GTEQ, GLOBUS_RSL_LT, or GLOBUS_RSL_LTEQ. If an error occurs, <b>globus_rsl_relation_get_operator()</b> returns -1.</p> <h3>globus_rsl_value_t * globus_rsl_relation_get_single_value (globus_rsl_t * ast_node)</h3>
<p>Get the single value of an RSL relation. The <b>globus_rsl_relation_get_single_value()</b> function returns the value of an RSL relation node pointed to by the <i>ast_node</i> parameter if the value is a sequence of one value.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL relation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_relation_get_single_value()</b> returns the value pointer at the head of the RSL relation pointed to by the <i>ast_node</i> parameter. If the value sequence has more than one value or the <i>ast_node</i> points to an RSL syntax tree that is not a relation, <b>globus_rsl_relation_get_value_sequence()</b> returns NULL.</p> <h3>globus_rsl_value_t * globus_rsl_relation_get_value_sequence (globus_rsl_t * ast_node)</h3>
<p>Get the value of an RSL relation. The <b>globus_rsl_relation_get_value_sequence()</b> function returns the value of an RSL relation node pointed to by the <i>ast_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>ast_node</i> The RSL relation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_relation_get_value_sequence()</b> returns the value sequence pointer in the RSL relation pointed to by the <i>ast_node</i> parameter. If an error occurs, <b>globus_rsl_relation_get_value_sequence()</b> returns NULL.</p> <h3>globus_rsl_value_t * globus_rsl_value_concatenation_get_left (globus_rsl_value_t * concatenation_node)</h3>
<p>Get the left side of a concatenation value. The <b>globus_rsl_value_concatenation_get_left()</b> function returns the left side of an RSL value concatenation pointed to by the <i>concatenation_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>concatenation_node</i> The RSL concatenation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_concatenation_get_left()</b> returns a pointer to the left value of the concatenation values pointed to by the <i>concatenation_node</i> parameter. If an error occurs, <b>globus_rsl_value_concatenation_get_left()</b> returns NULL.</p> <h3>globus_rsl_value_t * globus_rsl_value_concatenation_get_right (globus_rsl_value_t * concatenation_node)</h3>
<p>Get the right side of a concatenation value. The <b>globus_rsl_value_concatenation_get_right()</b> function returns the right side of an RSL value concatenation pointed to by the <i>concatenation_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>concatenation_node</i> The RSL concatenation node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_concatenation_get_right()</b> returns a pointer to the right value of the concatenation values pointed to by the <i>concatenation_node</i> parameter. If an error occurs, <b>globus_rsl_value_concatenation_get_right()</b> returns NULL.</p> <h3>char * globus_rsl_value_literal_get_string (globus_rsl_value_t * literal_node)</h3>
<p>Get the string value of an RSL literal. The <b>globus_rsl_value_literal_get_string()</b> function returns the string value of an RSL literal node pointed to by the <i>literal_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>literal_node</i> The RSL literal node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_literal_get_string()</b> returns a pointer to the string value of the literal pointed to by the <i>literal_node</i> parameter. If the value is not a literal, <b>globus_rsl_value_literal_get_string()</b> returns NULL.</p> <h3>globus_list_t ** globus_rsl_value_sequence_get_list_ref (globus_rsl_value_t * sequence_node)</h3>
<p>Get a reference to the list of values in a sequence. The <b>globus_rsl_value_sequence_get_list_ref()</b> function returns a reference to the list of values in a value sequence. Any changes to the elements of this list will affect the <i>sequence_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>sequence_node</i> The RSL sequence node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_sequence_get_list_ref()</b> returns a pointer to the list of the globus_rsl_value_t pointer values contained in the <i>sequence_node</i> parameter. If an error occurs, <b>globus_rsl_value_sequence_get_list_ref()</b> returns NULL.</p> <h3>globus_list_t * globus_rsl_value_sequence_get_value_list (globus_rsl_value_t * sequence_node)</h3>
<p>Get the value list from an RSL value sequence. The <b>globus_rsl_value_sequence_get_value_list()</b> function returns the list of globus_rsl_value_t pointer values associated with the RSL value sequence pointed to by the <i>sequence_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>sequence_node</i> The RSL sequence node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_sequence_get_value_list()</b> returns a pointer to the list of values pointed to by the <i>sequence_node</i> parameter. If the value is not a sequence, <b>globus_rsl_value_literal_get_string()</b> returns NULL.</p> <h3>char * globus_rsl_value_variable_get_default (globus_rsl_value_t * variable_node)</h3>
<p>Get the default value of an RSL variable reference. The <b>globus_rsl_value_variable_get_default()</b> function returns a pointer to the default value of the RSL variable pointed to by the <i>variable_node</i> parameter to use if the variable's name is not bound in the current evaluation context.</p>

<p><b>Parameters</b></p>
<p><i>variable_node</i> The RSL variable node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_variable_get_default()</b> returns a pointer to the string containing the default value of the variable referenced by the <i>variable_node</i> parameter. If the node is not a variable reference or no default value exists in the RSL node, <b>globus_rsl_value_variable_get_default()</b> returns NULL.</p> <h3>char * globus_rsl_value_variable_get_name (globus_rsl_value_t * variable_node)</h3>
<p>Get the name of an RSL variable reference. The <b>globus_rsl_value_variable_get_name()</b> function returns a pointer to the name of the RSL variable name pointed to by the <i>variable_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>variable_node</i> The RSL variable node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_variable_get_name()</b> returns a pointer to the string containing the name of the variable referenced by the <i>variable_node</i> parameter. If the node is not a variable reference, <b>globus_rsl_value_variable_get_sequence()</b> returns NULL.</p> <h3>globus_rsl_value_t * globus_rsl_value_variable_get_sequence (globus_rsl_value_t * variable_node)</h3>
<p>Get the value sequence from an RSL variable reference. The <b>globus_rsl_value_variable_get_sequence()</b> function returns the sequence value associated with the RSL variable reference pointed to by the <i>variable_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>variable_node</i> The RSL variable node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_variable_get_sequence()</b> returns a pointer to the rsl value sequence pointed to by the <i>variable_node</i> parameter. If the value is not a variable reference, <b>globus_rsl_value_variable_get_sequence()</b> returns NULL.</p> <h3>int globus_rsl_value_variable_get_size (globus_rsl_value_t * variable_node)</h3>
<p>Get the size of the value list within an RSL variable reference node. The <b>globus_rsl_value_variable_get_size()</b> function returns the number of nodes in the RSL variable reference node pointed to by the <i>variable_node</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>variable_node</i> The RSL variable node to inspect.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_rsl_value_variable_get_size()</b> returns the list of values within a RSL variable reference, or -1 if the node pointed to by <i>variable_node</i> is not a variable reference. If the return value is 1, then the variable has no default value included in the reference.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
