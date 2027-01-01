---
title: "schema(3)"
name: "schema"
section: "3"
letter: "s"
url: "/docs/linux/man/3-schema/"
description: "tdom::schema – Creates a schema validation command"
---

<p>tdom::schema – Creates a schema validation command</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdom
tdom::schema ?create? cmdName
    
</code></pre><h2>DESCRIPTION</h2>
<p>Every call of this command creates a new validation command. A validation command has methods to define a schema and is able to validate XML data or to post-validate a tDOM DOM tree (and to some degree other kind of hierarchical data) against this schema.</p>
<p>Also, a validation command may be used as argument to the <i>-validateCmd</i> option of the <i>dom parse</i> and the <i>expat</i> commands to enable validation additionally to what they do otherwise.</p>
<p>The methods of created commands are:</p>
<dl> 
<dt><b></b><b>prefixns</b><b> </b><i>?prefixUriList?</i><b></b></dt> 
<dd>This method controls prefix (or abbreviation) to namespace URI mapping. Wherever a namespace argument is expected in the schema command methods the &quot;prefix&quot; could be used instead of the namespace URI. If the list maps the same prefix to different namespace URIs, the first one wins. If there is no such prefix, the namespace argument is used literally as namespace URI. If the method is called without argument, it returns the current prefixUriList. If the method is called with the empty string, any namespace URI arguments are used literally. This is the default.</dd> 
<dt><b></b><b>defelement</b><b> </b><i>name</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This method defines the element <i>name</i> (optional in the namespace <i>namespace</i>) in the schema. The <i>definition script</i> is evaluated and defines the content model of the element. If the <i>namespace</i> argument is given, any <i>element</i> or <i>ref</i> references in the definition script not wrapped inside a <i>namespace</i> command are resolved in that namespace. If there is already a element definition for the name/namespace combination, the command raises error.</dd> 
<dt><b></b><b>defelementtype</b><b> </b><i>typename</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This method defines the element type <i>typename</i> (optional in the namespace <i>namespace</i>) in the schema. If the element type is used in a definition script with the schema command element, the validation engine expects an element content according to content model <i>definition</i> <i>script</i>. Defining (and using) element types seems only sensible if you really have elements with the same name and namespace but different content models. The <i>definition</i> <i>script</i> is evaluated and defines the content model of the element it is assgned to. If the <i>namespace</i> argument is given, any <i>element</i> or <i>ref</i> references in the definition script not wrapped inside a <i>namespace</i> command are resolved in that namespace. If there is already an elementtype definition for the typename/namespace combination, the command raises error. The document element of any XML to validate cannot be a <i>defelementtype</i> defined element.</dd> 
<dt><b></b><b>defpattern</b><b> </b><i>name</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This method defines a (maybe complex) content particle with the <i>name</i> (optional in the namespace <i>namespace</i>) in the schema, to be used in other definition scripts with the definition command <i>ref</i>. The <i>definition script</i> is evaluated and defines the content model of the content particle. If the <i>namespace</i> argument is given, any <i>element</i> or <i>ref</i> references in the definition script not wrapped inside a <i>namespace</i> command are resolved in that namespace. If there is already a pattern definition for the name/namespace combination, the command raises error.</dd> 
<dt><b></b><b>deftexttype</b><b> </b><i>name</i><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This method defines a bundle of text constraints that can be referred to by <i>name</i> while defining constraints on text element or attribute values. If there is already a text type definition with this name, the command raises error. A text type may be referred before it is defined in the schema. If a referred text type isn't defined anywhere in the schema then any text will match this type during validation.</dd> 
<dt><b></b><b>start</b><b> </b><i>documentElement</i><b> </b><i>?namespace?</i><b></b></dt> 
<dd>This method defines the name and namespace of the root element of a tree to validate. If this method is used, the root element must match for validity. If <i>start</i> is not used, any element defined by <i>defelement</i> may be the root of a valid document. The <i>start</i> method may be used several times with varying arguments during the lifetime of a validation command. If the command is called with just the empty string (and no namespace argument), the validation constraint for the root element is removed and any defined element will be valid as root of a tree to validate.</dd> 
<dt><b></b><b>define</b><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This method defines several elements or patterns or a whole schema with one call, by evaluating the <i>definition</i> <i>script</i>. All schema command methods so far (<i>prefixns</i>, <i>defelement</i>, <i>defelementtype</i>, <i>defpattern</i>, <i>deftexttype</i> and <i>start</i>) are allowed top level in the <i>definition script</i>. The <i>define</i> method itself isn't allowed recursively.</dd> 
<dt><b></b><b>event</b><b> </b><i>(start|end|text)</i><b> </b><i>?event specific data?</i><b></b></dt> 
<dd>This method enables validation of hierarchical data against the content constraints of the validation command.</dd>
</dl> <dl> 
<dt><b>start </b><i>name ?attributes? ?namespace? </i><b></b></dt> 
<dd>Checks if the current validation state allows the element <i>name</i> in the <i>namespace</i> to start here. It raises error if not.</dd> 
<dt><b>end</b></dt> 
<dd>Checks if the current innermost open element may end there in the current state without violation of validation constraints. It raises error if not.</dd> 
<dt><b>text </b><i>text</i><b></b></dt> 
<dd>Checks if the current validation state allows the given text content. It raises error if not.</dd>
</dl> <dl> 
<dt><b></b><b>validate</b><b> ?</b><i>options</i><b>? </b><i>&lt;XML string&gt;</i><b> </b><i>?objVar?</i><b></b></dt> 

</dl> <p>Returns true if the <i>&lt;XML string&gt;</i> is valid, or false, otherwise. If validation has failed and the optional <i>objVar</i> argument is given, the variable with that name is set to a validation error message. If the XML string is valid and the optional <i>objVar</i> argument is given, the variable will be untouched.</p>
<p>The valid options are:</p>
<dl> 
<dt><b>-baseurl </b><i>&lt;baseURI&gt;</i><b></b></dt> 
<dd>If <i>-baseurl &lt;baseURI&gt;</i> is specified, the baseURI is used as the base URI of the document. External entities references in the document are resolved relative to this base URI. This base URI is also stored within the DOM tree.</dd> 
<dt><b>-externalentitycommand </b><i>&lt;script&gt;</i><b></b></dt> 
<dd>If <i>-externalentitycommand &lt;script&gt;</i> is specified, the specified Tcl script is called to resolve any external entities of the document. The default is &quot;::tdom::extRefHandler&quot;, which is a simple file URL resolver defined by the script part of the package. Setting the option value to the empty string disables resolving of external entities. The actual evaluated command consists of this option followed by three arguments: the base uri, the system identifier of the entity and the public identifier of the entity. The base uri and the public identifier may be the empty list. The script has to return a Tcl list consisting of three elements. The first element of this list signals how the external entity is returned to the processor. Currently the two allowed types are &quot;string&quot; and &quot;channel&quot;. The second element of the list has to be the (absolute) base URI of the external entity to be parsed. The third element of the list are data, either the already read data out of the external entity as string in the case of type &quot;string&quot;, or the name of a Tcl channel, in the case of type &quot;channel&quot;. Note that if the script returns a Tcl channel, it will not be closed by the processor. It must be closed separately if it is no longer needed.</dd> 
<dt><b>-paramentityparsing </b><i>&lt;always|never|notstandalone&gt;</i><b></b></dt> 
<dd>The <i>-paramentityparsing</i> option controls, if the parser tries to resolve the external entities (including the external DTD subset) of the document while building the DOM tree. <i>-paramentityparsing</i> requires an argument, which must be either &quot;always&quot;, &quot;never&quot;, or &quot;notstandalone&quot;. The value &quot;always&quot; means that the parser tries to resolves (recursively) all external entities of the XML source. This is the default in case <i>-paramentityparsing</i> is omitted. The value &quot;never&quot; means that only the given XML source is parsed and no external entity (including the external subset) will be resolved and parsed. The value &quot;notstandalone&quot; means, that all external entities will be resolved and parsed, with the exception of documents, which explicitly states standalone=&quot;yes&quot; in their XML declaration.</dd> 
<dt><b>-useForeignDTD </b><i>&lt;boolean&gt;</i><b></b></dt> 
<dd>If &lt;boolean&gt; is true and the document does not have an external subset, the parser will call the -externalentitycommand script with empty values for the systemId and publicID arguments. Please note that if the document also doesn't have an internal subset, the -startdoctypedeclcommand and -enddoctypedeclcommand scripts, if set, are not called.</dd>
</dl> <dl> 
<dt><b></b><b>validatefile</b><b> ?</b><i>options</i><b>? </b><i>filename</i><b> </b><i>?objVar?</i><b></b></dt> 
<dd>Returns true if the content of <i>filename</i> is valid, or false, otherwise. The given file is fed as binary stream to expat, therefore, only US-ASCII, ISO-8859-1, UTF-8 or UTF-16 encoded data will work with this method. If validation has failed and the optional <i>objVar</i> argument is given, the variable with that name is set to a validation error message. If the XML data is valid and the optional <i>objVar</i> argument is given, the variable will be untouched. The allowed options and their meaning are the same as for the <i>validate</i> method; see there for a description.</dd> 
<dt><b></b><b>validatechannel</b><b> ?</b><i>options</i><b>? </b><i>channel</i><b> </b><i>?objVar?</i><b></b></dt> 
<dd>Returns true if the content read from the Tcl channel <i>channel</i> is valid, or false, otherwise. Since data read out of a Tcl channel is UTF-8 encoded, any misleading encoding declaration at the beginning of the data will lead to errors. If the validation fails and the optional <i>objVar</i> argument is given, the variable with that name is set to a validation error message. If the XML data is valid and the optional <i>objVar</i> argument is given, the variable will be untouched. The allowed options and their meaning are the same as for the <i>validate</i> method; see there for a description.</dd> 
<dt><b></b><b>domvalidate</b><b> </b><i>domNode</i><b> </b><i>?objVar?</i><b></b></dt> 
<dd>Returns true if the first argument is a valid tree, or false, otherwise. If validation has failed and the optional <i>objVar</i> argument is given, the variable with that name is set to a validation error message. If the dom tree is valid and the optional <i>objVar</i> argument is given, the variable with that name is set to the empty string.</dd> 
<dt><b></b><b>reportcmd</b><b> </b><i>?cmd?</i><b></b></dt> 
<dd>This method expects the name of a Tcl command to be called in case of validation error. The command will be called with two arguments appended: the schema command which raises the validation error, and a validation error code.</dd>
</dl> <p>The possible error codes are:</p>
<dl> 
<dt>MISSING_ELEMENT</dt> 
 
<dt>MISSING_TEXT</dt> 
 
<dt>UNEXPECTED_ELEMENT</dt> 
 
<dt>UNEXPECTED_ROOT_ELEMENT</dt> 
 
<dt>UNEXPECTED_TEXT</dt> 
 
<dt>UNKNOWN_ROOT_ELEMENT</dt> 
 
<dt>UNKNOWN_ATTRIBUTE</dt> 
 
<dt>MISSING_ATTRIBUTE</dt> 
 
<dt>INVALID_ATTRIBUTE_VALUE</dt> 
 
<dt>DOM_KEYCONSTRAINT</dt> 
 
<dt>DOM_XPATH_BOOLEAN</dt> 
 
<dt>INVALID_KEYREF</dt> 
 
<dt>INVALID_VALUE</dt> 
 
<dt>UNKNOWN_GLOBAL_ID</dt> 
 
<dt>UNKNOWN_ID</dt> 

</dl>
<p>For more detailed information see section Recovering.</p> <dl> 
<dt><b></b><b>delete</b><b></b></dt> 
<dd>This method deletes the validation command.</dd> 
<dt><b></b><b>info</b><b> </b><i>?args?</i><b></b></dt> 
<dd>This method bundles methods to query the state of and details about the schema command.</dd>
</dl> <dl> 
<dt><b>validationstate</b></dt> 
<dd>This method returns the state of the validation command with respect to validation state. The possible return values and their meanings are:</dd>
</dl> <dl> 
<dt>READY</dt> 
<dd>The validation command is ready to start validation</dd> 
<dt>VALIDATING</dt> 
<dd>The validation command is in the process of validating input.</dd> 
<dt>FINISHED</dt> 
<dd>The validation has finished, no further events are expected.</dd>
</dl> <dl> 
<dt><b>vstate</b></dt> 
<dd>This method is a shorter alias for validationstate; see there.</dd> 
<dt><b>line</b></dt> 
<dd>If the schema command is currently validating, this method returns the line part of the parsing position information, and the empty string in all other cases. If the schema command is currently post-validating a DOM tree, there may be no position information stored at some or all nodes. The empty string is returned in these cases.</dd> 
<dt><b>column</b></dt> 
<dd>If the schema command is currently validating this method returns the column part of the parsing position information, and the empty string in all other cases. If the schema command is currently post-validating a DOM tree, there may be no position information stored at some or all nodes. The empty string is returned in these cases.</dd> 
<dt><b>byteIndex</b></dt> 
<dd>If the schema command is currently validating this method returns the byte position of the parsing position information, and the empty string in all other cases. If the schema command is currently post-validating a DOM tree, there may be no position information stored at some or all nodes. The empty string is returned in these cases.</dd> 
<dt><b>domNode</b></dt> 
<dd>If the schema command isn't currently post-validating a DOM tree this method returns the empty string. Otherwise, if the schema command waits for the reportcmd script to finish while recovering from a validation error it returns the node on which the validation engine is currently looking at in case the node is an ELEMENT_NODE or, if not, its parent node. It is recommended that you do not use this method. Or at least leave the DOM tree alone, use it read-only.</dd> 
<dt><b>nrForwardDefinitions</b></dt> 
<dd>Returns how many elements, element types and ref patterns are referenced that aren't defined so far (summed together).</dd> 
<dt><b>definedElements</b></dt> 
<dd>Returns in no particular order the defined elements in the grammar as list. If an element is namespaced, its list entry will be itself a list with two elements, with the name as first and the namespace as second element.</dd> 
<dt><b>definedElementtypes</b></dt> 
<dd>Returns in no particular order the defined element types in the grammar as list. If an element type is namespaced, its list entry will be itself a list with two elements, with the name as first and the namespace as second element.</dd> 
<dt><b>definedPatterns</b></dt> 
<dd>Returns in no particular order the defined named pattern in the grammar as list. If a named pattern is namespaced, its list entry will be itself a list with two elements, with the name as first and the namespace as second element.</dd> 
<dt><b>expected</b></dt> 
<dd>Returns in no particular order all possible next events (since the last successful event match, if there was one) as a list. If an element is namespaced its list entry will be itself a list with two elements, with the name as first and the namespace as second element. If text is a possible next event, the list entry will be a two elements list, with #text as first element and the empty string as second. If an any element constraint is possible the list entry will be a two elements list, with &lt;any&gt; as first element and the empty string as second. If an any element in a certain namespace constraint is possible, the list entry will be a two elements list, with &lt;any&gt; as first element and the namespace as second. If element end is a possible event, the list entry will be a two elements list with &lt;elementend&gt; as first element and the empty string as second element.</dd> 
<dt><b>definition name ?namespace?</b></dt> 
<dd>Returns the code that defines the given element. The command raises error if there is no definition of that element.</dd> 
<dt><b>typedefinition name ?namespace?</b></dt> 
<dd>Returns the code that defines the given element type definition. The command raises error if there is no definition of that element.</dd> 
<dt><b>patterndefinition name ?namespace?</b></dt> 
<dd>Returns the code that defines the given pattern definition. The command raises error if there is no definition of a pattern with that name and, if given, namespace.</dd> 
<dt><b>vaction ?name|namespace|text?</b></dt> 

</dl> <p>This method returns useful information only if the schema command waits for the reportcmd script to finish while recovering from a validation error. Otherwise it returns NONE.</p>
<p>If the command is called without the optional argument the possible return values and their meanings are:</p>
<dl> 
<dt>NONE</dt> 
<dd>The schema command currently does not recover from a validation event.</dd> 
<dt>MATCH_ELEMENT_START</dt> 
<dd>Element start event, which includes looking for missing or unknown attributes.</dd> 
<dt>MATCH_ELEMENT_END</dt> 
<dd>Element end event.</dd> 
<dt>MATCH_TEXT</dt> 
<dd>Validating text between tags.</dd> 
<dt>MATCH_ATTRIBUTE_TEXT</dt> 
<dd>Attribute text value constraint check</dd> 
<dt>MATCH_GLOBAL</dt> 
<dd>Checking global IDs</dd> 
<dt>MATCH_DOM_KEYCONSTRAINT</dt> 
<dd>Checking domunique constraint</dd> 
<dt>MATCH_DOM_XPATH_BOOLEAN</dt> 
<dd>Checking domxpathboolean constant</dd>
</dl>
<p>If called with one of the possible optional arguments, the command returns detail information depending on current action.</p>
<dl> 
<dt>name</dt> 
<dd>Returns the name of the element that has to match in case of MATCH_ELEMENT_START. Returns the name of the closed element in case of MATCH_ELEMENT_END. Returns the name of the attribute in case of MATCH_ATTRIBUTE_TEXT. Returns the name of the parent element in case of MATCH_TEXT.</dd> 
<dt>namespace</dt> 
<dd>Returns the namespace of the element that has to match in case of MATCH_ELEMENT_START. Returns the namespace of the closed element in case of MATCH_ELEMENT_END. Returns the namespace of the attribute in case of MATCH_ATTRIBUTE_TEXT. Returns the namespace of the parent element in case of MATCH_TEXT.</dd> 
<dt>text</dt> 
<dd>Returns the text to match in case of MATCH_TEXT. Returns the value of the attribute in case of MATCH_ATTRIBUTE_TEXT.</dd>
</dl> <dl> 
<dt><b>stack top|inside|associated</b></dt> 
<dd>In Tcl scripts evaluated by validation this method provides information about the current validation stack. Called outside this context the method returns the empty string.</dd>
</dl> <dl> 
<dt><b>top</b></dt> 
<dd>Returns the element whose content is currently checked (the open element tag at this moment).</dd> 
<dt><b>inside</b></dt> 
<dd>Returns all currently open elements as a list.</dd> 
<dt><b>associated</b></dt> 
<dd>Returns the data associated with the current top most stack content particle or the empty string if there isn't any.</dd>
</dl> <dl> 
<dt><b></b><b>reset</b><b></b></dt> 
<dd>This method resets the validation command into state READY (while preserving the defined grammar).</dd>
</dl> <h2>Schema definition scripts</h2>
<p>Schema definition scripts are ordinary Tcl scripts evaluated in the namespace tdom::schema. The schema definition commands listed below in this Tcl namespace allow the definition of a wide variety of document structures. Every schema definition command establishes a validation constraint on the content which has to match or must be optional to qualify the content as valid. It is a validation error if there is additional (not matched) content. White-space-only text (in the XML sense of white space) between any different tags is ignored, with the exception of text only elements (for which even white-space-only text will be considered as significant content).</p>
<p>The schema definition commands are:</p>
<dl> 
<dt><b></b><b>element</b><b> </b><i>name</i><b> </b><i>?quant?</i><b> </b><i>(?&lt;definition script&gt;|“type“ typename)?</i><b></b></dt> 

</dl> <p>If neither the optional argument <i>definition</i> <i>script</i> nor the string &quot;type&quot; and a <i>typename</i> is given this command refers to the element defined with <i>defelement</i> with the name <i>name</i> in the current context namespace.</p>
<p>If the string &quot;type&quot; and a <i>typename</i> is given then the content of the element is described by the content model defined with <i>defelementtype</i> with the name <i>typename</i> in the current context namespace.</p>
<p>If the <i>defelement script</i> argument is given, the validation constraint expects an element with the name <i>name</i> in the current namespace with content &quot;locally&quot; defined by the <i>definition script</i>. Forward references to so far not defined elements or patterns or other local definitions of the same name inside the <i>definition</i> <i>script</i> are allowed. If a forward referenced element is not defined until validation, only an empty element with name <i>name</i> and namespace <i>namespace</i> and no attributes matches.</p> <dl> 
<dt><b></b><b>ref</b><b> </b><i>name</i><b> </b><i>?quant?</i><b></b></dt> 
<dd>This command refers to the content particle defined with <i>defpattern</i> with the name <i>name</i> in the current context namespace. Forward references to a so far not defined pattern and recursive references are allowed. If a forward referenced pattern is not defined until validation no content whatsoever is expected (&quot;empty match&quot;).</dd> 
<dt><b></b><b>group</b><b> </b><i>?quant?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This method group a sequence of content particles defined by the <i>definition script</i>, which have to match in this sequence order.</dd> 
<dt><b></b><b>choice</b><b> </b><i>?quant?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This schema constraint matches if one of the top level content particles defined by the <i>definition script</i> matches. If one of this top level content particle is optional this constraint matches the &quot;empty match&quot;.</dd> 
<dt><b></b><b>interleave</b><b> </b><i>?quant?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This schema constraint matches after every of the required top level content particles defined by the <i>definition</i> <i>script</i> have matched (and, optional, some or all other) in any arbitrary order.</dd> 
<dt><b></b><b>mixed</b><b> </b><i>?quant?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This schema constraint matches for any text (including the empty one) and every top level content particle defined by the <i>definition script</i> with default quantifier *.</dd> 
<dt><b></b><b>text</b><b> </b><i>?&lt;constraint script&gt;|“type“ typename?</i><b></b></dt> 
<dd>Without the optional constraint script this validation constraint matches every string (including the empty one). With <i>constraint script</i> or with a given text type argument a text matching this script or the text type is expected.</dd> 
<dt><b></b><b>any</b><b> ?</b><i>options</i><b>? </b><i>?&lt;namespace list&gt;?</i><b> </b><i>?quant?</i><b></b></dt> 
<dd>Without arguments the any command matches every element. If the <i>&lt;namespace list&gt;</i> argument is given, this matches any element in a namespace out of that list. The empty string means elements with no namespace. If additionally the option <i>-not</i> is given then this maches every element with a namespace not in the list. The only other recognized option is <i>--</i> which signals the end of any options. Please note that in case of no <i>namespace</i> argument is given that means that the quantifier * and + will eat up any elements until the enclosing element ends. If you really have a namespace that looks like a valid tDOM schema quantifier you will have to spell out always both arguments.</dd> 
<dt><b></b><b>attribute</b><b> </b><i>name</i><b> </b><i>?quant?</i><b> </b><i>(?&lt;constraint script&gt;|“type“ typename?)</i><b></b></dt> 
<dd>The attribute command defines an attribute (in no namespace) to the enclosing element. The first definition of <i>name</i> inside an element definition wins; later definitions of the same name are silently ignored. After the <i>name</i> argument there may be one of the quantifiers ? or !. If there is, it will be used. Otherwise the attribute will be required (must be present in the XML source). If there is one argument more this argument is evaluated as constraint script, defining the value constraints of the attribute. Otherwise, if there are two more arguments and the first of them is the bare-word &quot;type&quot; the following argument is used as a text type name. This command is only allowed at top level in the definition script of a defelement/element script.</dd> 
<dt><b></b><b>nsattribute</b><b> </b><i>name</i><b> </b><i>namespace</i><b> </b><i>?quant?</i><b> </b><i>(?&lt;constraint script&gt;|“type“ typename?)</i><b></b></dt> 
<dd>This command does the same as the command <i>attribute</i>, for the attribute <i>name</i> in the namespace <i>namespace</i>.</dd> 
<dt><b></b><b>namespace</b><b> </b><i>URI</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>Evaluates the <i>definition script</i> with context namespace <i>URI</i>. Every element, element type or ref command name will be looked up in the namespace <i>URI</i>, and local defined elements will be in that namespace. An empty string as <i>URI</i> means no namespace.</dd> 
<dt><b></b><b>tcl</b><b> </b><i>tclcmd</i><b> </b><i>?arg arg ...?</i><b></b></dt> 
<dd>Evaluates the Tcl script <i>tclcmd arg arg ... </i>. This validation command is only allowed in strict sequential context (not in choice, mixed and interleave). If the return code is something else than TCL_OK, this is an error (which is not caught and reported by reportcmd).</dd> 
<dt><b></b><b>self</b><b></b></dt> 
<dd>Returns the schema command.</dd> 
<dt><b></b><b>associate</b><b> </b><i>data</i><b></b></dt> 
<dd>This command is only allowed top-level inside definition scripts of the element, elementtype, pattern or interleave content particles. Associates the <i>data</i> given as argument with the currently defined content particle and may be requested in scripts evaluated while validating the content of that particle with the schema command method call <i>info</i> <i>stack associated</i>.</dd> 
<dt><b></b><b>domunique</b><b> </b><i>selector</i><b> </b><i>fieldlist</i><b> </b><i>?name?</i><b> </b><i>?“IGNORE_EMPTY_FIELD_SET“|(“EMPTY_FIELD_SET_VALUE“ emptyFieldSetValue)?</i><b></b></dt> 
<dd>If not postvalidating a DOM tree with <i>domvalidate</i> this constraint always matches. If postvalidating this constraint resembles the xsd key/keyref mechanism. The <i>selector</i> argument may be any valid XPath expression (without the xsd limits). Several <i>domunique</i> commands within one element definition are allowed. They are checked in definition order. The argument name is available in the recovering script per <i>info vaction name</i>. If the <i>fieldlist</i> does not select something for a node of the result set of the <i>selector</i> the key value will be the empty string by default. If the arguments <i>EMPTY_FIELD_SET_VALUE &lt;value&gt;</i> are given an empty node set will have the key value <i>value</i>. If instead the flag <i>IGNORE_EMPTY_FIELD_SET</i> flag is given an empty node set result will not have any key value.</dd> 
<dt><b></b><b>domxpathboolean</b><b> </b><i>XPath_expr</i><b> </b><i>?name?</i><b></b></dt> 

</dl> <p>If not postvalidating a DOM tree with <i>domvalidate</i> this constraint always matches. If postvalidating the <i>XPath_expr</i> argument is evaluated (with the node matching the schema parent of the <i>domxpathboolean</i> command as context node). The constraint maches if the result of this XPath expression, converted to boolean by XPath rules, is true. Several <i>domxpathboolean</i> commands within one element definition are allowed. They are checked in definition order.</p>
<p>This enables checks depending on more than one element. Consider</p>

 <pre>tdom::schema s
s define {
    defelement doc {
        element a ! text
        element b ! text
        element c ! text
        domxpathboolean &quot;a * b * c &gt;= 20000&quot; volume
        domxpathboolean &quot;a &gt; b and b &gt; c&quot; sequence
    }
}
        </pre> <dl> 
<dt><b></b><b>jsontype</b><b> </b><i>JSON structure type</i><b></b></dt> 

</dl> <p>If not postvalidating a DOM tree with <i>domvalidate</i> this constraint always matches. If postvalidating the constraint matches if the enclosing element has the JSON type given as argument to the structure constraint. The possible JSON structure types are <i>NONE</i>, <i>OBJECT</i> and <i>ARRAY</i>. This constraint is only allowed as direct child of a defelement, defelementtype or local element definition.</p> <dl> 
<dt><b></b><b>prefixns</b><b> </b><i>?prefixUriList?</i><b></b></dt> 
<dd>This defines a prefix to namespace URI mapping exactly as a <i>schemacmd prefixns</i> would. It is meant as top-level command of a <i>schemacmd define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd> 
<dt><b></b><b>defelement</b><b> </b><i>name</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This defines an element exactly as a <i>schemacmd</i> <i>defelement</i> call would. It is meant as top-level command of a <i>schemacmd define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd> 
<dt><b></b><b>defelementtype</b><b> </b><i>typename</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This defines an elementtype exactly as a <i>schemacmd</i> <i>defelementtype</i> call would. It is meant as top-level command of a <i>schemacmd define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd> 
<dt><b></b><b>defpattern</b><b> </b><i>name</i><b> </b><i>?namespace?</i><b> </b><i>&lt;definition script&gt;</i><b></b></dt> 
<dd>This defines a named pattern exactly as a <i>schemacmd</i> <i>defpattern</i> call would. It is meant as top-level command of a <i>schemacmd define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd> 
<dt><b></b><b>deftexttype</b><b> </b><i>name</i><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This defines a named bundle of text constraints exactly as a <i>schemacmd deftexttype</i> call would. It is meant as top-level command of a <i>schemacmd define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd> 
<dt><b></b><b>start</b><b> </b><i>name</i><b> </b><i>?namespace?</i><b></b></dt> 
<dd>This command works exactly as a <i>schemacmd start</i> call would. It is meant as top-level command of a <i>schemacmd</i> <i>define</i> script. This command is not allowed nested in another definition script command and will raise error, if you call it there.</dd>
</dl> <h2>Quantity specifier</h2>
<p>Several schema definition commands expect a quantifier as one of their arguments which determines how often the content particle specified by the command is expected. The valid values for a <i>quant</i> argument are:</p>
<dl> 
<dt><b>!</b></dt> 
<dd>The content particle has to occur exactly once in valid documents.</dd> 
<dt><b>?</b></dt> 
<dd>The content particle may not occur more than once in valid documents - the particle is optional.</dd> 
<dt><b>*</b></dt> 
<dd>The content particle may occur zero or more times in a row in valid documents.</dd> 
<dt><b>+</b></dt> 
<dd>The content particle may occur one or more times in a row in valid documents.</dd> 
<dt><b>n</b></dt> 
<dd>The content particle must occur n times in a row in valid documents. The quantifier must be an integer greater zero.</dd> 
<dt><b>{n m}</b></dt> 
<dd>The content particle must occur at least n and at most m times in a row in valid documents. The quantifier must be a Tcl list with two elements. The first element of this list must be an integer with n &gt;= 0. If the second list element is the character *, then there is no upper limit. Otherwise the second list element must be an integer with n &lt; m.</dd>
</dl>
<p>If an optional quantifier is not given, it defaults to * in case of the <i>mixed</i> command and to ! for all other commands.</p> <h2>Text constraint scripts</h2>
<p>Text (parsed character data, as XML calls it) sometimes has to be of a certain kind or comply with certain rules to be valid. The text constraint script arguments to text, attribute, nsattribute and deftexttype commands are evaluated in the Tcl namespace <i>tdom::schema::text</i> namespace and allow the ensuing text constraint commands to check text for certain properties. The commands are defined in the Tcl namespace <i>tdom::schema::text</i>. They raise error in case they are called outside of a text constraint script.</p>
<p>A few of the ensuing text type commands are exposed as general Tcl commands. They are defined in the namespace tdom::type and are called as documented below with the text to check appended to the argument list. They return a logical value. Please note that the commands may not accept starting or ending white space. If a command is available in the tdom::type namespace is recorded in its documentation.</p> <h3>The tcl text constraint command</h3>
<p>The <i>tcl</i> text constraint command dispatches the check to an arbitrary Tcl command, thus enable any programmable decision rules.</p>
<dl> 
<dt><b></b><b>tcl</b><b> </b><i>tclcmd</i><b> </b><i>?arg arg ...?</i><b></b></dt> 
<dd>Evaluates the Tcl script <i>tclcmd arg arg ... </i> and the text to validate appended to the argument list. The return value of the Tcl command is interpreted as a boolean.</dd>
</dl> <h3>Basic XML types</h3>
<dl> 
<dt><b></b><b>name</b><b></b></dt> 
<dd><a href="https://www.w3.org/TR/xml/#NT-Name">&lt;URL: https://www.w3.org/TR/xml/#NT-Name&gt;</a> This text constraint matches if the text value matches the XML name production . This means that the text value must start with a letter, underscore (_), or colon (:), and may contain only letters, digits, underscores (_), colons (:), hyphens (-), and periods (.).</dd> 
<dt><b></b><b>ncname</b><b></b></dt> 
<dd><a href="https://www.w3.org/TR/xml-names/#NT-NCName">&lt;URL: https://www.w3.org/TR/xml-names/#NT-NCName&gt;</a> This text constraint matches if the text value matches the XML ncname production . This means that the text value must start with a letter or underscore (_), and may contain only letters, digits, underscores (_), hyphens (-), and periods (.) (The only difference to the name constraint is that colons are not permitted.)</dd> 
<dt><b></b><b>qname</b><b></b></dt> 
<dd><a href="https://www.w3.org/TR/xml-names/#NT-QName">&lt;URL: https://www.w3.org/TR/xml-names/#NT-QName&gt;</a> This text constraint matches if the text value matches the XML qname production . This means that the text value is either a ncname or two ncnames joined by a colon (:).</dd> 
<dt><b></b><b>nmtoken</b><b></b></dt> 
<dd><a href="https://www.w3.org/TR/xml/#NT-Nmtoken">&lt;URL: https://www.w3.org/TR/xml/#NT-Nmtoken&gt;</a> This text constraint matches if the text value matches the XML nmtoken production</dd> 
<dt><b></b><b>nmtokens</b><b></b></dt> 
<dd><a href="https://www.w3.org/TR/xml/#NT-Nmtokens">&lt;URL: https://www.w3.org/TR/xml/#NT-Nmtokens&gt;</a> This text constraint matches if the text value matches the XML nmtokens production</dd>
</dl> <h3>Basic type tests</h3>
<dl> 
<dt><b></b><b>integer</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches if the text value could be parsed as an integer. If the optional argument to the command is <i>tcl</i>, everything that returns TCL_OK if fed into Tcl_GetInt() matches. If the optional argument to the command is <i>xsd</i>, the constraint matches if the value is a valid xsd:integer. Without argument <i>xsd</i> is the default.</dd> 
<dt><b></b><b>negativeInteger</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches the same text values as the <i>integer</i> text constraint (see there), with the additional constraint, that the value must be &lt; zero.</dd> 
<dt><b></b><b>nonNegativeInteger</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches the same text values as the <i>integer</i> text constraint (see there), with the additional constraint, that the value must be &gt;= zero.</dd> 
<dt><b></b><b>nonPositiveInteger</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches the same text values as the <i>integer</i> text constraint (see there), with the additional constraint, that the value must be &lt;= zero.</dd> 
<dt><b></b><b>positiveInteger</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches the same text values as the <i>integer</i> text constraint (see there), with the additional constraint, that the value must be &gt; zero.</dd> 
<dt><b></b><b>number</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches if the text value could be parsed as a number. If the optional argument to the command is <i>tcl</i>, everything that returns TCL_OK if fed into Tcl_GetDouble() matches. If the optional argument to the command is <i>xsd</i>, the constraint matches if the value is a valid xsd:decimal. Without argument <i>xsd</i> is the default.</dd> 
<dt><b></b><b>boolean</b><b> </b><i>?(xsd|tcl)?</i><b></b></dt> 
<dd>This text constraint matches if the text value could be parsed as a boolean. If the optional argument to the command is <i>tcl</i>, everything that returns TCL_OK if fed into Tcl_GetBoolean() matches. If the optional argument to the command is <i>xsd</i>, the constraint matches if the value is a valid xsd:boolean. Without argument <i>xsd</i> is the default.</dd> 
<dt><b></b><b>date</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:date, which is basically like an ISO 8601 date of the form YYYY-MM-DD, with optional time zone part (either the letter Z or plus (+) or minus (-) followed by hh:mm and with maximum allowed positive or negative time zone 14:00). It follows the date rules of the Gregorian calendar for all dates. A preceding minus sign for bce dates is allowed. There is no year 0. The year may have more than 4 digits, but only if needed (no extra leading zeros). This is available as common Tcl command tdom::type::date.</dd> 
<dt><b></b><b>time</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:time, which is basically like an ISO 8601 time of the form hh:mm:ss with optional time zone part. The time zone part follow the rules of the <i>date</i> command; see there. All three parts of the time value (hours, minutes, seconds) must be spelled out with 2 digits. Additional fractional seconds (with a point ('.') as separator) are allowed, but not just a dangling point. The time value 24:00:00 (without fractional part) is allowed. This is available as common Tcl command tdom::type::time.</dd> 
<dt><b></b><b>dateTime</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:dateTime, which is basically like an ISO 8601 date time of the form YYYY-MM-DDThh:mm:ss with optional time zone part. The date and time zone parts follows the rules of the <i>date</i> and <i>time</i> command; see there. The time part (including the signaling 'T' character) is mandatory. This is available as common Tcl command tdom::type::dateTime.</dd> 
<dt><b></b><b>duration</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:duration, which is basically like an ISO 8601 duration of the form PnYnMnDTnHnMnS. All parts other than the starting P and - if one of H, M or S is given - T are optional. In case the following sign letter is S, n may be a decimal (with at least one digit before and after the dot), otherwise it must be a (positive) integer. This is available as common Tcl command tdom::type::duration.</dd> 
<dt><b></b><b>base64</b><b></b></dt> 
<dd>This text constraint matches if text is valid according to RFC 4648.</dd> 
<dt><b></b><b>hexBinary</b><b></b></dt> 
<dd>This text constraint matches if text is a sequence of binary octets in hexadecimal encoding, where each binary octet is a two-character hexadecimal number. Lowercase and uppercase letters A through F are permitted.</dd> 
<dt><b></b><b>unsignedByte</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:unsignedByte. This is an integer between 0 and 255, both included, optionally preceded by a + sign and leading zeros.</dd> 
<dt><b></b><b>unsignedShort</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:unsignedShort. This is an integer between 0 and 65535, both included, optionally preceded by a + sign and leading zeros.</dd> 
<dt><b></b><b>unsignedInt</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:unsignedInt. This is an integer between 0 and 4294967295, both included, optionally preceded by a + sign and leading zeros.</dd> 
<dt><b></b><b>unsignedLong</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:unsignedLong. This is an integer between 0 and 18446744073709551615, both included, optionally preceded by a + sign and leading zeros.</dd> 
<dt><b></b><b>byte</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:byte. This is an integer between -128 and 127, both included, optionally preceded by a + or a - sign and leading zeros.</dd> 
<dt><b></b><b>short</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:short. This is an integer between -32768 and 32767, both included, optionally preceded by a + or a - sign and leading zeros.</dd> 
<dt><b></b><b>int</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:int. This is an integer between -2147483648 and 2147483647, both included, optionally preceded by a + or a - sign and leading zeros.</dd> 
<dt><b></b><b>long</b><b></b></dt> 
<dd>This text constraint matches if the text value is a xsd:long. This is an integer between -9223372036854775808 and 9223372036854775807, both included, optionally preceded by a + or a - sign and leading zeros.</dd>
</dl> <h3>Logical constructs</h3>
<dl> 
<dt><b></b><b>oneOf</b><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This text constraint matches if one of the text constraints defined in the argument <i>constraint script</i> matches the text. It stops after the first matches and probes the text constraints in the order of definition.</dd> 
<dt><b></b><b>allOf</b><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This text constraint matches if all of the text constraints defined in the argument <i>constraint script</i> matches the text. It stops after the first match failure and probes the text constraints in the order of definition. Since the schema definition command <i>text</i> also expects all text constraints to match the text constraint, <i>allOf</i> is useful mostly in connection with the <i>oneOf</i> text constraint command.</dd> 
<dt><b></b><b>not</b><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This text constraint matches if none of the text constraints defined in the argument <i>constraint</i> <i>script</i> matches the text. It stops after the first matching constraint in the <i>constraint script</i> and reports validation error. The text constraints in the <i>constraint script</i> are probed in the order of definition.</dd> 
<dt><b></b><b>type</b><b> </b><i>text type name</i><b></b></dt> 
<dd>This text constraint matches if the text type given as argument matches.</dd>
</dl> <h3>Constraints on processed text value</h3>
<dl> 
<dt><b></b><b>whitespace</b><b> </b><i>(preserve|replace|collapse)</i><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This text constraint command does white-space (#x20 (space, ' '), #x9 (tab, \t), #xA (linefeed, \n), and #xD (carriage return, \r) normalization to the text value and checks the resulting text with the text constraints of the constraint script argument. The normalization method <i>preserve</i> keeps everything as it is; this is another way to say <i>allOf</i>. The <i>replace</i> normalization method replaces any single white-space character (as above) to a space. The <i>collapse</i> normalization method removes all leading and trailing white-space, and all the other sequences of contiguous white-space are replaced by a single space.</dd> 
<dt><b></b><b>split</b><b> </b><i>?type ?args??</i><b></b><i>&lt;constraint script&gt;</i><b></b></dt> 

</dl> <p>This text constraint command splits the text to test into a list of values and tests all elements of that list for the text constraints in the evaluated <i>constraint</i> <i>script</i>.</p>
<p>The available types are:</p>
<dl> 
<dt>whitespace</dt> 
<dd>The text to split is stripped of all white space at start and end and split into a list at any successive white space.</dd> 
<dt>tcl tclcmd ?arg ...?</dt> 
<dd>The text to split is handed to the <i>tclcmd</i>, which is evaluated on global level, appended with every given arg and the text to split as last argument. This call must return a valid Tcl list whose elements are tested.</dd>
</dl>
<p>The default in case no split type argument is given is <i>whitespace</i>.</p> <dl> 
<dt><b></b><b>strip</b><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>This text constraint command tests all text constraints in the evaluated <i>constraint script</i> with the text to test stripped of all white space at start and end.</dd>
</dl> <h3>Various other string properties</h3>
<dl> 
<dt><b></b><b>fixed</b><b> </b><i>value</i><b></b></dt> 
<dd>The text constraint only matches if the text value is string equal to the given value.</dd> 
<dt><b></b><b>enumeration</b><b> </b><i>list</i><b></b></dt> 
<dd>This text constraint matches if the text value is equal to one element (respecting case and any white-space) of the argument <i>list</i>, which has to be a valid Tcl list.</dd> 
<dt><b></b><b>match</b><b> </b><i>?-nocase?</i><b> </b><i>glob_style_match_pattern&gt;</i><b></b></dt> 
<dd><a href="https://www.tcl.tk/man/tcl8.6/TclCmd/string.htm#M35">&lt;URL: https://www.tcl.tk/man/tcl8.6/TclCmd/string.htm#M35&gt;</a> This text constraint matches if the text value matches the glob style pattern given as argument. It follows the rules of the Tcl [string match] command, see .</dd> 
<dt><b></b><b>regexp</b><b> </b><i>expression</i><b></b></dt> 
<dd><a href="https://www.tcl.tk/man/tcl8.6/TclCmd/re_syntax.htm">&lt;URL: https://www.tcl.tk/man/tcl8.6/TclCmd/re_syntax.htm&gt;</a> This text constraint matches if the text value matches the regular expression given as argument. describes the regular expression syntax</dd> 
<dt><b></b><b>length</b><b> </b><i>length</i><b></b></dt> 
<dd>This text constraint matches if the length of the text value (in characters, not bytes) is <i>length</i>. The length argument must be a positive integer or zero.</dd> 
<dt><b></b><b>maxLength</b><b> </b><i>length</i><b></b></dt> 
<dd>This text constraint matches if the length of the text value (in characters, not bytes) is at most <i>length</i>. The length argument must be an integer greater zero.</dd> 
<dt><b></b><b>minLength</b><b> </b><i>length</i><b></b></dt> 
<dd>This text constraint matches if the length of the text value (in characters, not bytes) is at least <i>length</i>. The length argument must be an integer greater zero.</dd> 
<dt><b></b><b>id</b><b> </b><i>?keySpace?</i><b></b></dt> 
<dd>This text constraint command marks the text as a document wide ID (to be referenced by an idref). Every ID value within a document must be unique. It isn't an error if the ID isn't actually referenced within the document. The optional argument <i>keySpace</i> does all this for a named key space. The key space &quot;&quot; (the empty sting) is another key space then the <i>id</i> command without keySpace argument.</dd> 
<dt><b></b><b>idref</b><b> </b><i>?keySpace?</i><b></b></dt> 
<dd>This text constraint command expects the text to be a reference to an ID within the document. The referenced ID may appear later in the document than the reference. Several references within the document to one ID are possible. For the optional <i>keySpace</i> argument see <i>id</i></dd> 
<dt><b></b><b>jsontype</b><b> </b><i>&lt;JSON text type&gt;</i><b></b></dt> 
<dd>If not postvalidating a DOM tree with <i>domvalidate</i> this constraint always matches. If postvalidating the current TEXT_NODE to check must have the JSON text type given as argument to the text constraint command. The possible types are <i>NULL</i>, <i>TRUE</i>, <i>FALSE</i>, <i>STRING</i> and <i>NUMBER</i>.</dd>
</dl> <h2>Local key constraints</h2>
<p>Document wide uniqueness and foreign key constraints are available with the text constraint commands id and idref. Keyspaces allow for sub-tree local uniqueness and foreign key constraints.</p>
<dl> 
<dt><b></b><b>keyspace</b><b> </b><i>&lt;names list&gt;</i><b> </b><i>&lt;constraint script&gt;</i><b></b></dt> 
<dd>Any number of keyspaces are possible. A keyspace is either active or not. An inside a <i>constraint</i> <i>script</i> called keyspace with the same name does nothing.</dd>
</dl>
<p>This text constraint commands work with keyspaces:</p>
<dl> 
<dt><b></b><b>key</b><b> </b><i>&lt;name&gt;</i><b></b></dt> 
<dd>If the keyspace with the name <i>&lt;name&gt;</i> is not active the constraint always matches. If the keyspace is active, reports error if there is already a key with the value. Otherwise it stores the value as key in this keyspace and matches.</dd> 
<dt><b></b><b>keyref</b><b> </b><i>&lt;name&gt;</i><b></b></dt> 
<dd>If the keyspace with the name <i>&lt;name&gt;</i> is not active always matches. If the keyspace is active then reports error if there is still no key as the value at the end of the keyspace <i>&lt;name&gt;</i>. Otherwise, it matches.</dd>
</dl> <h2>Recovering</h2>
<p>By default the validation engine stops at the first detected validation violation and reports that finding. It does so by return false (and sets, if given, the result variable with an error message) in case the schema command itself is used to validate input. If the schema command is used by a SAX parser or the DOM parser, it does so by throwing error.</p>
<p>If a <i>reportcmd</i> is set this command is called on global level appended with the schema command and an error type as arguments in case a validation violation is detected. Then the validation recovers from the error and continues. For some validation errors the recover strategy can be determined with the script result of the reportcmd.</p>
<p>With a <i>reportcmd</i> (as long as the <i>reportcmd</i> does not throw error while called) the validation engine will never report validation failure to its caller. The validation engine recovers, continues, and reports the next error (if occurring) and so on until the end of the input. The schema command will return true and the SAX parser and DOM builder will process normally until the end of the input, as if there had not been a validation error.</p>
<p>Please note that this happens only for validation errors. It is not possible to recover from well-formedness errors. If the input is not well-formed, the schema command returns false and sets (if given) the result variable with an error message about the well-formedness error.</p>
<p>If the <i>reportcmd</i> throws error while called by the validation engine then validation stops and the schema command throws error with the error message of the script.</p>
<p>While validating basically three events can happen: an element start tag has to match, a piece of text has to match or an element end tag has to match. The method <i>info vaction</i> called in the recovering script or any script code called from there returns, which event has triggered the error report (MATCH_ELEMENT_START, MATCH_TEXT, MATCH_ELEMENT_END, respectively). While the command walks throu the schema looking whether the event matches other, data driven events (as, for example checking, if any keyref within a keyspace exists) may happen.</p>
<p>Several of the validation error codes, appended as second argument to the <i>reportcmd</i> calls, may happen at more than one kind of validation event. The <i>info vaction</i> method and its subcommands provide information about the current validation event, if called from the report command.</p>
<p>If a structural validation error happens, the default recovering strategy is to ignore any following (or missing) content within the current subtree and to continue with the element end event of the subtree.</p>
<p>Returning &quot;ignore&quot; from the recovering script in case of error type MISSING_ELEMENT recovers by ignoring the failed constraint and continues to match the event further against the schema.</p>
<p>Returning &quot;vanish&quot; from the recover script in case of the error types MISSING_ELEMENT and UNEXPECTED_ELEMENT recovers by ignoring the event.</p> <h2>Examples</h2>
<p><a href="https://www.w3.org/TR/xmlschema-0/">&lt;URL: https://www.w3.org/TR/xmlschema-0/&gt;</a> The XML Schema Part 0: Primer Second Edition () starts with this example schema:</p> <pre>&lt;xsd:schema xmlns:xsd=&quot;http://www.w3.org/2001/XMLSchema&quot;&gt;
  &lt;xsd:annotation&gt;
    &lt;xsd:documentation xml:lang=&quot;en&quot;&gt;
     Purchase order schema for Example.com.
     Copyright 2000 Example.com. All rights reserved.
    &lt;/xsd:documentation&gt;
  &lt;/xsd:annotation&gt;
  &lt;xsd:element name=&quot;purchaseOrder&quot; type=&quot;PurchaseOrderType&quot;/&gt;
  &lt;xsd:element name=&quot;comment&quot; type=&quot;xsd:string&quot;/&gt;
  &lt;xsd:complexType name=&quot;PurchaseOrderType&quot;&gt;
    &lt;xsd:sequence&gt;
      &lt;xsd:element name=&quot;shipTo&quot; type=&quot;USAddress&quot;/&gt;
      &lt;xsd:element name=&quot;billTo&quot; type=&quot;USAddress&quot;/&gt;
      &lt;xsd:element ref=&quot;comment&quot; minOccurs=&quot;0&quot;/&gt;
      &lt;xsd:element name=&quot;items&quot;  type=&quot;Items&quot;/&gt;
    &lt;/xsd:sequence&gt;
    &lt;xsd:attribute name=&quot;orderDate&quot; type=&quot;xsd:date&quot;/&gt;
  &lt;/xsd:complexType&gt;
  &lt;xsd:complexType name=&quot;USAddress&quot;&gt;
    &lt;xsd:sequence&gt;
      &lt;xsd:element name=&quot;name&quot;   type=&quot;xsd:string&quot;/&gt;
      &lt;xsd:element name=&quot;street&quot; type=&quot;xsd:string&quot;/&gt;
      &lt;xsd:element name=&quot;city&quot;   type=&quot;xsd:string&quot;/&gt;
      &lt;xsd:element name=&quot;state&quot;  type=&quot;xsd:string&quot;/&gt;
      &lt;xsd:element name=&quot;zip&quot;    type=&quot;xsd:decimal&quot;/&gt;
    &lt;/xsd:sequence&gt;
    &lt;xsd:attribute name=&quot;country&quot; type=&quot;xsd:NMTOKEN&quot;
                   fixed=&quot;US&quot;/&gt;
  &lt;/xsd:complexType&gt;
  &lt;xsd:complexType name=&quot;Items&quot;&gt;
    &lt;xsd:sequence&gt;
      &lt;xsd:element name=&quot;item&quot; minOccurs=&quot;0&quot; maxOccurs=&quot;unbounded&quot;&gt;
        &lt;xsd:complexType&gt;
          &lt;xsd:sequence&gt;
            &lt;xsd:element name=&quot;productName&quot; type=&quot;xsd:string&quot;/&gt;
            &lt;xsd:element name=&quot;quantity&quot;&gt;
              &lt;xsd:simpleType&gt;
                &lt;xsd:restriction base=&quot;xsd:positiveInteger&quot;&gt;
                  &lt;xsd:maxExclusive value=&quot;100&quot;/&gt;
                &lt;/xsd:restriction&gt;
              &lt;/xsd:simpleType&gt;
            &lt;/xsd:element&gt;
            &lt;xsd:element name=&quot;USPrice&quot;  type=&quot;xsd:decimal&quot;/&gt;
            &lt;xsd:element ref=&quot;comment&quot;   minOccurs=&quot;0&quot;/&gt;
            &lt;xsd:element name=&quot;shipDate&quot; type=&quot;xsd:date&quot; minOccurs=&quot;0&quot;/&gt;
          &lt;/xsd:sequence&gt;
          &lt;xsd:attribute name=&quot;partNum&quot; type=&quot;SKU&quot; use=&quot;required&quot;/&gt;
        &lt;/xsd:complexType&gt;
      &lt;/xsd:element&gt;
    &lt;/xsd:sequence&gt;
  &lt;/xsd:complexType&gt;
  &lt;!-- Stock Keeping Unit, a code for identifying products --&gt;
  &lt;xsd:simpleType name=&quot;SKU&quot;&gt;
    &lt;xsd:restriction base=&quot;xsd:string&quot;&gt;
      &lt;xsd:pattern value=&quot;\d{3}-[A-Z]{2}&quot;/&gt;
    &lt;/xsd:restriction&gt;
  &lt;/xsd:simpleType&gt;
&lt;/xsd:schema&gt;
    </pre> <p>A simple one-to-one translation of that into a tDOM schema definition script would be:</p> <pre>tdom::schema schema      
schema define {
    # Purchase order schema for Example.com.
    # Copyright 2000 Example.com. All rights reserved.
    defelement purchaseOrder {ref PurchaseOrderType}
    foreach elm {comment name street city state product} {
        defelement $elm text
    }
    defpattern PurchaseOrderType {
        element shipTo ! {ref USAddress}
        element billTo ! {ref USAddress}
        element comment ?
        element items
        attribute orderDate date
    }
    defpattern USAddress {
        element name
        element street
        element city
        element state
        element zip ! {text number}
        attribute country {fixed &quot;US&quot;}
    }
    defelement items {
        element item * {
            element product
            element quantity ! {text positiveInteger}
            element USPrice ! {text number}
            element comment
            element shipDate ? {text date}
            attribute partNum {regexp &quot;^\d{3}-[A-Z]{2}$&quot;}
        }
    }
}
      
    </pre> <p><a href="http://relaxng.org/tutorial-20011203.html">&lt;URL: http://relaxng.org/tutorial-20011203.html&gt;</a> The RELAX NG Tutorial () starts with this example:</p> <pre>Consider a simple XML representation of an email address book:
&lt;addressBook&gt;
  &lt;card&gt;
    &lt;name&gt;John Smith&lt;/name&gt;
    &lt;email&gt;js@example.com&lt;/email&gt;
  &lt;/card&gt;
  &lt;card&gt;
    &lt;name&gt;Fred Bloggs&lt;/name&gt;
    &lt;email&gt;fb@example.net&lt;/email&gt;
  &lt;/card&gt;
&lt;/addressBook&gt;
The DTD would be as follows:
&lt;!DOCTYPE addressBook [
&lt;!ELEMENT addressBook (card*)&gt;
&lt;!ELEMENT card (name, email)&gt;
&lt;!ELEMENT name (#PCDATA)&gt;
&lt;!ELEMENT email (#PCDATA)&gt;
]&gt;
A RELAX NG pattern for this could be written as follows:
&lt;element name=&quot;addressBook&quot; xmlns=&quot;http://relaxng.org/ns/structure/1.0&quot;&gt;
  &lt;zeroOrMore&gt;
    &lt;element name=&quot;card&quot;&gt;
      &lt;element name=&quot;name&quot;&gt;
        &lt;text/&gt;
      &lt;/element&gt;
      &lt;element name=&quot;email&quot;&gt;
        &lt;text/&gt;
      &lt;/element&gt;
    &lt;/element&gt;
  &lt;/zeroOrMore&gt;
&lt;/element&gt;
      
    </pre> <p>This schema definition script will do the same:</p> <pre>tdom::schema schema      
schema define {
    defelement addressBook {
        element card *
    }
    defelement card {
        element name
        element email
    }
    foreach e {name email} {
        defelement $e text
    }
}
      
    </pre> <h2>KEYWORDS</h2>
<p>Validation, Postvalidation, DOM, SAX</p>
