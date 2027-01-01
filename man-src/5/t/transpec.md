---
title: "transpec(5)"
name: "transpec"
section: "5"
letter: "t"
url: "/docs/linux/man/5-transpec/"
description: "transpec – translation specification for instant"
---

<p><b>transpec</b> - translation specification for <b>instant</b></p> <h2>Synopsis</h2>
<pre><code>file.ts</code></pre><h2>Description</h2>
<p>The <b>transpec</b> file is used by the <b>instant</b> program to translate an SGML document instance to a format suitable for a formatting application. The convention is to name the file with the suffix <b>.ts</b>.</p>
<p>A <b>transpec</b> file is composed of a number of individual translation specs. Each translation spec (transpec) is made up of a number of fields, one per line. Translation specs are separated by a line with a leading dash. Text after the dash is ignored. Fields are composed of two parts, a name and a value, separated by a colon. The colon must immediately follow the name, and any amount of whitespace (blanks and tabs) may be present between the colon and value. Values should not be quoted, and you should be careful of trailing spaces. (Trailing space will be considered part of the value.) Quotes, if they appear, will be considered part of the value of the fields. Lines that begin with whitespace (blanks and tabs) are a continuation of the previous line; the leading space is ignored. These characteristics are very similar to those of e-mail headers. Lines beginning with a <b>#</b> (number sign) are comments and blank lines are ignored.</p> <h2>Field Descriptions</h2>
<p>Some fields are for identifying criteria that determines if a particular spec matches an element in the instance. Others specify what action is to take place when a match happens, such as sending text to the output stream.</p> <h3>Criteria fields</h3>
<p>Criteria fields restrict the conditions under which a single translation spec will apply. If each field specified in a particular transpec matches an element under consideration in the document instance, then that translation spec is said to match. The appropriate actions, as specified in that spec, are then taken. The program, <b>instant</b>, searches the list of transpecs in the order given in the file. Therefore, the more restrictive specs (those with more criteria) should appear before less restrictive ones.</p>
<p>For quick reference, this is a brief summary of the possible criteria fields for translation. A complete discussion of each follows.</p>

<table> <tr> <td><b>Field Label</b></td> <td><b>Field Value</b></td> <td><b>Description</b></td> </tr> <tr> <td>GI</td> <td>gi ...</td> <td>name of this GI</td> </tr> <tr> <td>AttValue</td> <td>attname reg-expr</td> <td>current element has attribute with value</td> </tr> <tr> <td>Content</td> <td>reg-expr</td> <td>is reg-expr in char content&gt;</td> </tr> <tr> <td>Context</td> <td>context</td> <td>element context, up the tree</td> </tr> <tr> <td>NthChild</td> <td>number</td> <td>current element is Nth child of its parent</td> </tr> <tr> <td>PAttSet</td> <td>attname (val)</td> <td>parent has this attribute set (optional to value val)</td> </tr> <tr> <td>Relation</td> <td>relationship gi</td> <td>gi has relationship to current element</td> </tr> <tr> <td>VarREValue</td> <td>var REvalue</td> <td>variable is set to regular expression value</td> </tr> <tr> <td>VarValue</td> <td>var value</td> <td>variable is set to value</td> </tr>
</table><dl> 
<dt><b>GI:</b> <i>gi</i> [...]</dt> 
<dd><i>gi</i> is the name of the generic identifier, or element name, to consider. More than one GI may appear in this field.</dd> 
<dt><b>AttValue:</b> <i>attname</i> <i>regular-expression</i></dt> 
<dd>This is an attribute name-value pair, where <i>attname</i> is an attribute if the GI. The <i>regular-expression</i> is of the form accepted by the unix program <b>egrep</b>. This pair is compared to the corresponding attribute name-value pairs of the GI under consideration. To simply test if an attribute us set, use <b>.</b> (a dot) for <i>regular-expression</i>. There may be more than one of these lines for each transpec.</dd> 
<dt><b>Content:</b> <i>regular-expression</i></dt> 
<dd>This specifies that the character content of GI contains a string matching the <i>regular-expression</i>.</dd> 
<dt><b>Context:</b> <i>context</i></dt> 
<dd>This specifies the <i>context</i> in which to apply this translation spec. It is either a list of generic identifiers or a regular expression describing a list of generic identifiers, looking up the hierarchy. The first is the parent of the GI.</dd> 
<dt><b>NthChild:</b> <i>number</i></dt> 
<dd>This specifies that the GI is the <i>number</i>th child element of its parent. Children are numbered starting with <b>1</b>. Negative numbers may be used to indicate order counting backwards. For example, -1 denotes the last child.</dd> 
<dt><b>PAttSet:</b> <i>attname</i></dt> 
<dd>This specifies that the parent has this attribute, <i>attname</i>, set to any value (not IMPLIED). A value to match may optionally be specified after attname.</dd> 
<dt><b>Relation:</b> <i>relationship</i> <i>gi</i></dt> 
<dd>This specifies that the current element has the <i>relationship</i> to the named <i>gi</i>. The acceptable relationships are: <b>ancestor</b> (anywhere up the tree), <b>child</b> (immediate child), <b>descendant</b> (anywhere down the tree), <b>parent</b> (immediate ancestor), <b>sibling</b> (share same parent element), <b>sibling+</b> (any later sibling), <b>sibling+1</b> (the immediately following sibling), <b>sibling-</b> (any earlier sibling), <b>sibling-1</b> (the immediately following sibling).</dd> 
<dt><b>VarREValue:</b> <i>varname</i> <i>REvalue</i></dt> 
<dd>This specifies that the global variable <i>varname</i> has the value <i>REvalue</i>, where <i>REvalue</i> is a regular expression (see the <b>VarValue</b> statement).</dd> 
<dt><b>VarValue:</b> <i>varname</i> <i>value</i></dt> 
<dd>This specifies that the global variable <i>varname</i> has the (literal) value <i>value</i> (see the <b>VarREValue</b> statement).</dd>
</dl>
<p>There are two special GIs. If specified, <b>_Start</b> and <b>_End</b> are processed as if they were GIs in the instance at the start and end of the translation, respectively. Their criteria are never checked. Only their actions are performed.</p> <h3>Action fields</h3>
<p>For quick reference, this is a brief summary of the action fields for translation. They are only performed if all the criteria are satisfied. A complete discussion of each follows.</p>

<table> <tr> <td><b>Field Label</b></td> <td><b>Field Value</b></td> <td><b>Description</b></td> </tr> <tr> <td>Action</td> <td>spec-id</td> <td>use transpec whose spec ID is `spec-id'</td> </tr> <tr> <td>EndText</td> <td>text</td> <td>text for end of element</td> </tr> <tr> <td>Increment</td> <td>name</td> <td>increment variable `name'</td> </tr> <tr> <td>Ignore</td> <td>key</td> <td>flag for ignoring element's children and/or data</td> </tr> <tr> <td>Message</td> <td>text</td> <td>text to send to stderr</td> </tr> <tr> <td>Quit</td> <td>text</td> <td>print text and quit program</td> </tr> <tr> <td>Replace</td> <td>text</td> <td>replace this subtree with text</td> </tr> <tr> <td>Set</td> <td>name value</td> <td>set variable <i>name</i> to <i>value</i></td> </tr> <tr> <td>SpecID</td> <td>spec-id</td> <td>unique Spec ID (int) of this spec</td> </tr> <tr> <td>StartText</td> <td>text</td> <td>text for start of element</td> </tr>
</table><dl> 
<dt><b>Action:</b> <i>spec-id</i></dt> 
<dd>Use the actions of the spec identified by the <b>SpecID</b> with matching identifier <i>spec-id</i>.</dd> 
<dt><b>EndText:</b> <i>text</i></dt> 
<dd>This specifies text to be output when the end tag is processed.</dd> 
<dt><b>Ignore:</b> <i>key</i></dt> 
<dd>This specifies that the data or children for this element are to be ignored. Set <i>key</i> to <b>all</b> to ignore the element (data and child elements), to <b>data</b> to ignore the immediate character data content (child elements are still descended into), and to <b>children</b> to process the immediate character data content but not descended into child elements. Other actions specified in this transpec are still performed, however.</dd> 
<dt><b>Increment:</b> <i>name</i></dt> 
<dd>This is used to increment a variable whose value is a number. If the variable is not a number, no action will be taken. The variable must have been previously defined. This action is done immediately before <b>EndText</b>. There may be more than one of these lines for each transpec.</dd> 
<dt><b>Message:</b> <i>text</i></dt> 
<dd>This specifies a string to be printed to the standard error when the matching element is processed. It is intended for informing the user of the progress of the translation. It is also used for validation of instances (see the <b>-v</b> flag of <b><a href="/docs/linux/man/1-instant/">instant</a></b>(1)); a spec would be written to recognize a construct that is not allowed. This action is done immediately after <b>StartText</b>. Messages are also useful for debugging spec files; one is able to easily tell when a matching spec is processed, without looking at the actual output of the translation. Note that the spec writer is responsible for putting newlines (<b>\n</b>) in the message text.</dd> 
<dt><b>Replace:</b> <i>text</i></dt> 
<dd>This specifies text to replace the current subtree with. This is equivalent to <b>StartText</b> and <b>Ignore</b>.</dd> 
<dt><b>Quit:</b> <i>text</i></dt> 
<dd>This specifies text to be printed to the standard error. The program then terminates with exit status 1. This is intended for bailing out when an undesirable instance is encountered (such as when it is known that the formatting application can never handle a class of components, like tables).</dd> 
<dt><b>Set:</b> <i>name</i> <i>value</i></dt> 
<dd>This is used to set a variable whose name is <i>name</i> and value is <i>value</i>. Names that would be valid for GIs in the document instance are valid for variable names. <i>value</i> is the rest of the line and may be any string. This action is done immediately before <b>EndText</b>. There may be more than one of these lines for each transpec. See the discussion on variables below.</dd> 
<dt><b>SpecID:</b> <i>spec-id</i></dt> 
<dd>This names the spec with the number <i>spec-id</i>. Other specs may refer to this one by this number by an <b>Action</b> field or an <b>_action</b> special variable. This is used for cases where several specs to perform the exact same action.</dd> 
<dt><b>StartText:</b> <i>text</i></dt> 
<dd>This specifies text to be output when the start tag is processed.</dd>
</dl> <h3>Other Fields</h3>
<p>These fields may appear anywhere. The action occurs when the translation spec file is read, before any elements are translated. Theses are independent of any element processing. <br/>
</p>
<dl> 
<dt><b>Var:</b> <i>name</i> <i>value</i></dt> 
<dd>This is used to define a variable whose name is <i>name</i> and value is <i>value</i>. It is similar to <b>Set</b>, but it may occur anywhere in the file and takes effect when the spec file is read.</dd>
</dl> <h3>Text Strings</h3>
<p>The <i>text</i> referred to in the <b>StartText</b>, <b>EndText</b>, <b>Replace</b>, and <b>Message</b> actions is more than simple character strings. Special sequences allow more complex output.</p>
<p>One type of special sequence is for C-style string processing. Most special characters are escaped with a \ (backslash). Like in C or shell programs, to print a \ (backslash), you must escape it with another backslash. These special character strings are: <br/>
</p>
<dl> 
<dt><b>\n (backslash-n)</b></dt> 
<dd>This specifies that a newline character is to be printed to the output stream.</dd> 
<dt><b>\r (backslash-r)</b></dt> 
<dd>This specifies that a carriage return character is to be printed to the output stream.</dd> 
<dt><b>\t (backslash-t)</b></dt> 
<dd>This specifies that a tab character is to be printed to the output stream.</dd> 
<dt><b>\s (backslash-s)</b></dt> 
<dd>This specifies that a space is to be printed to the output stream. This is useful for the end of a transpec line, where it can be difficult to tell if a blank is present at the end.</dd> 
<dt><b>\007 (backslash-007)</b></dt> 
<dd>This specifies that the character whose octal value is 007 is to be printed to the output stream. This works for any octal character value.</dd> 
<dt><b>^ (caret)</b></dt> 
<dd>This specifies the that position in the string will be at the start of a line in the output stream.</dd>
</dl>
<p>If the first token of the text string is <b>#include</b>, then the second token is taken to be a file name and that file is included. If the file is not found, the library directory, as mentioned above, is searched. If the text string starts with a <b>!</b> (exclamation point), the rest of the line is taken to be a command and the output of that command is inserted.</p>
<p>An element's attributes may also be used in the text of output fields. To use an attribute value, precede its name with a <b>${</b> (dollar sign-left curly bracket) and follow it with a <b>}</b> (right curly bracket). (This style is followed by the Bourne shell.) For example, <b>${TYPE}</b>. If the attribute is not set (not IMPLIED), nothing will be printed to the output stream. To specify a value to use if the attribute is not set, place the value after the attribute name, separated by a space. To return the attribute value in lower-case, add a colon followed by lower-case l (<b>${TYPE:l}</b>.</p> <h2>Variables</h2>
<p>Variables in <b>instant</b> are similar to those in many other string-oriented programming languages, such as <b>sh</b> and <b>awk</b>. They are set by: <b>Var:</b> <i>name</i> <i>value</i> and <b>Set:</b> <i>name</i> <i>value</i>. Values may be set and reset to any string. In a <b>Var</b> line, if the value begins with a <b>!</b>, then the rest of the line is executed as a command, and its output is taken as the <i>value</i>.</p>
<p>A reference to the value of a variable follows the same syntax as a reference to the value of an attribute: <b>${</b><i>name</i><b>}</b>. If that variable has not been defined, a null value will be returned. A default value can be returned instead of null for an undefined variable by using the form: <b>${</b><i>name default</i><b>}</b>.</p>
<p>Variables may be used as attributes are, that is in any of the text strings mentioned above. In fact, if an attribute name is referred to and it is not set for a given element, <b>instant</b> looks for a variable with the same name. This way global defaults can be set. If you want to be sure that you are accessing a local variable value, not an attribute value, you can use lower or mixed case names. Attribute names, as passed by <b>onsgmls</b>, are in upper case.</p>
<p>Any number of <b>Var</b> actions may appear in the spec file. These set the values of the variables before any translation takes place. The <b>Set</b> actions within transpecs are performed when that spec is processed when an element matches the given criteria.</p> <h3>Preset Variables</h3>
<p>Several variables are preset by <b>instant</b> upon start of the program. Their values may be overridden in transpec files or on the command line. <br/>
</p>
<dl> 
<dt><b>date</b></dt> 
<dd>This is the date and time that the program started. The format is: Tue 10 Aug 1993, 16:52.</dd> 
<dt><b>host</b></dt> 
<dd>This is the name of the host where the program is run. It is what is returned by the <b>gethostname</b> library call.</dd> 
<dt><b>transpec</b></dt> 
<dd>This is the translation spec filename.</dd> 
<dt><b>user</b></dt> 
<dd>This is the login name of the user running the program.</dd>
</dl> <h3>Special Variables</h3>
<p>There is a collection of special variables called <i>special variables</i>. These are identified by starting the names with a <b>_</b> (underscore). This is a summary of the special variables. A complete discussion of each special variable follows. <b>spec-id</b> refers to a number specified in a <b>SpecID</b> field. When used in a special variable, it means to perform the action in that translation spec.</p>
<p>Note that when a <i>spec-id</i> is given in a special variable, the default is to perform the translation spec named by the <i>spec-id</i> ignoring of any criteria statements found there. For most special variables that use a <i>spec-id</i>, postpending a &quot;<b>t</b>&quot; to the <i>spec-id</i> (with no spaces between them, eg, &quot;<b>${_followrel child TITLE 15t}</b>&quot;), will cause the criteria statements in the named translation spec to evaluate successfully before that translation spec will be processed.</p>

<table> <tr> <td><b>Variable Usage</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>_action</b> <i>spec-id</i></td> <td>do spec with id spec-id</td> </tr> <tr> <td><b>_allatts</b></td> <td>print all attribute/value pairs</td> </tr> <tr> <td><b>_attval</b> <i>att</i> [<i>value</i>] <i>spec-id</i></td> <td>use spec-id if attribute matches</td> </tr> <tr> <td><b>_chasetogi</b> <i>gi</i> <i>spec-id</i></td> <td>follow IDREFs until gi found</td> </tr> <tr> <td><b>_eachatt</b> <i>att</i> <i>spec-id</i> [<i>spec-id</i>]</td> <td>do spec-id for each word of attribute value</td> </tr> <tr> <td><b>_eachcon</b> <i>spec-id</i> [<i>spec-id</i>]</td> <td>do spec-id for each word of content</td> </tr> <tr> <td><b>_env</b> <i>env-variable</i></td> <td>return value of env variable</td> </tr> <tr> <td><b>_filename</b></td> <td>filename of notation</td> </tr> <tr> <td><b>_find</b> <i>rel</i> <i>gi</i> <i>spec-id</i></td> <td>find gi based on relationship</td> </tr> <tr> <td><b>_followlink</b> [<i>attname</i>] <i>spec-id</i></td> <td>follow IDREFs [attname] and use spec-id</td> </tr> <tr> <td><b>_followrel</b> <i>rel</i> <i>gi</i> <i>spec-id</i></td> <td>do spec-id on rel if it matches</td> </tr> <tr> <td><b>_gi</b> [<b>M|L|U</b>]</td> <td>return GI name; M, L, U case</td> </tr> <tr> <td><b>_id</b> <i>id [</i><i>spec-id</i>]</td> <td>find element with ID and use spec-id</td> </tr> <tr> <td><b>_include</b> <i>filename</i></td> <td>insert file here</td> </tr> <tr> <td><b>_infile</b> [<b>line</b>]</td> <td>instance filename [and line number]</td> </tr> <tr> <td><b>_insertnode</b> S|E <i>spec-id</i></td> <td>do spec-id when element is traversed</td> </tr> <tr> <td><b>_isset</b> <i>var</i> [<i>value</i>] <i>spec-id</i></td> <td>do spec-id if variable matches</td> </tr> <tr> <td><b>_location</b></td> <td>print location of current element</td> </tr> <tr> <td><b>_namelist</b> <i>spec-id</i> [<i>spec-id</i>]</td> <td>content is namelist, do spec-id for each</td> </tr> <tr> <td><b>_nchild</b> [<i>gi</i>]</td> <td>number of child elements [named <i>attname</i>]</td> </tr> <tr> <td><b>_osftable</b> <i>format</i> [<i>flag</i>]</td> <td>print table format specification</td> </tr> <tr> <td><b>_path</b></td> <td>print path to current element</td> </tr> <tr> <td><b>_pattr</b> <i>attname</i></td> <td>value of parent's attribute</td> </tr> <tr> <td><b>_pfind</b> <i>args ...</i></td> <td>same as <b>_find</b>, but start at parent</td> </tr> <tr> <td><b>_relation</b> <i>rel</i> <i>gi</i> <i>spec-id</i> [<i>spec-id</i>]</td> <td>do spec-id if relation matches</td> </tr> <tr> <td><b>_set</b> <i>var</i> <i>value</i></td> <td>set variable to value</td> </tr> <tr> <td><b>_!</b><i>command</i></td> <td>command to run</td> </tr>
</table><dl> 
<dt><b>_action</b> <i>spec-id</i></dt> 
<dd>Use the actions of the spec identified by the <b>SpecID</b> with matching identifier <i>spec-id</i>. This behaves similarly to the <b>Action</b> action, but is in addition to the present translation spec.</dd> 
<dt><b>_allatts</b></dt> 
<dd>Print all attribute name-value pairs of the current element to the output stream. The name and value are separated by a <b>=</b> (equals sign), and the value is surrounded by quotes. This can be useful for creating a normalized version of the instance.</dd> 
<dt><b>_attval</b> <i>attname</i> [<i>value</i>] <i>spec-id</i></dt> 
<dd>If the current element has an attribute named <i>attname</i>, optionally whose value matches <i>value</i>, use the actions of the transpec identified by <i>spec-id</i>.</dd> 
<dt><b>_chasetogi</b> <i>gi</i> <i>spec-id</i></dt> 
<dd>Follow IDREF attributes until if finds an element whose GI is <i>gi</i> or which has a child element with that GI. It will apply the transpec <i>spec-id</i> to that element. By default, <b>instant</b> assumes the attributes named <b>LINKEND</b>, <b>LINKENDS</b>, and <b>IDREF</b> are of type IDREF or IDREFS. (This corresponds with the OSF DTDs.) You can change this by setting the variable <b>link_atts</b> to a space-separated list of attribute names.</dd> 
<dt><b>_eachatt</b> <i>att</i> <i>spec-id</i> [<i>spec-id2</i>]</dt> 
<dd>The transpec named by <i>spec-id</i> is invoked once per each word found in the value of the attribute <i>att</i>. Inside the target transpec, the current word being processed is available in the variable named <b>each_A</b> (<b>${each_A}</b>). If <i>spec-id2</i> is specified, it will use <i>spec-id</i> for the first word in the attribute and <i>spec-id2</i> for the others.</dd> 
<dt><b>_eachcon</b> <i>spec-id</i> [<i>spec-id2</i>]</dt> 
<dd>The transpec named by <i>spec-id</i> is invoked once per each word found in the content of the current element. Inside the target transpec, the current word being processed is available in the variable named <b>each_C</b> (<b>${each_C}</b>). If <i>spec-id2</i> is specified, it will use <i>spec-id</i> for the first word in the content and <i>spec-id2</i> for the others.</dd> 
<dt><b>_env</b> <i>env-variable</i></dt> 
<dd>Print the value of the environment variable <i>env-variable</i> to the output stream.</dd> 
<dt><b>_filename</b></dt> 
<dd>Print the filename of the notation associated with this element, if any. This is used to get the filename of an external notation entity reference. For example, to print the filename in the latex macro from the epsf macro package, use \\epsfboxi{${_filename}}.</dd> 
<dt><b>_find</b> [<b>top</b>] <i>relationship</i> <i>args ...</i> <i>spec-id</i></dt> 
<dd>Descend the document hierarchy finding elements that match one of several criteria. When one is found, the action specified by <i>spec-id</i> is performed. If <b>top</b> is specified, the search starts at the top of the document hierarchy, rather than at the current element. The possible values for <i>relationship</i> are <b>gi</b>, <b>gi-parent</b>, <b>parent</b>, and <b>attr</b>, and take different arguments. Explanations may be best done by example: <b>_find gi CHAPTER 123</b> means to find elements whose GI is CHAPTER, and perform action 123; <b>_find gi-parent TITLE CHAPTER 124</b> means to find elements whose GI is TITLE and whose parent is CHAPTER, and perform action 124; <b>_find parent BODY 125</b> means to find elements whose parent's GI is BODY, and perform action 125; <b>_find attr TYPE UGLY 125</b> means to find elements whose attribute named TYPE is set to UGLY, and perform action 126.</dd> 
<dt><b>_followlink</b> [<i>attname</i>] <i>spec-id</i></dt> 
<dd>When processing an element, <b>instant</b> will follow the IDREF attributes until an element with no IDREF attributes is found. It will then apply the transpec specified by <i>spec-id</i> to that element. If specified, it will follow the link pointed to by <i>attname</i>. By default, <b>instant</b> assumes the attributes named <b>LINKEND</b> and <b>LINKENDS</b> are if type IDREF or IDREFS. You can change this by setting the variable <b>link_atts</b> to a space-separated list of attribute names.</dd> 
<dt><b>_followrel</b> <i>relationship</i> <i>gi</i> <i>spec-id</i></dt> 
<dd>If the <i>gi</i> has the specified <i>relationship</i> to the current element, perform the action specified by <i>spec-id</i> on the related element. See the discussion of the criteria field <b>Relation</b> for acceptable relationship names.</dd> 
<dt><b>_gi</b> [<b>M|L|U</b>]</dt> 
<dd>Print the name of the current GI to the output stream. If specified, <b>M</b>, <b>L</b>, or <b>U</b> will ensure the GI name is printed in mixed, lower, or upper case, respectively.</dd> 
<dt><b>_id</b> <i>id</i> [<i>spec-id</i>]</dt> 
<dd>Find the element with <i>id</i> and use <i>spec-id</i>, if set. If not set, use the spec for that element's context.</dd> 
<dt><b>_include</b> <i>filename</i></dt> 
<dd>Insert the file <i>filename</i> into the output stream.</dd> 
<dt><b>_infile</b> [<b>line</b>]</dt> 
<dd>Print the name of the sgml instance file to the output stream. If <b>line</b> is specified, also print the line number. This depends on <b>onsgmls</b> being called with the <b>-l</b> option.</dd> 
<dt><b>_insertnode</b> <b>S</b>|<b>E</b> <i>spec-id</i></dt> 
<dd>Do <i>spec-id</i> when the current element is traversed at a later pass. This can be considered inserting a node, without content, into the hierarchy. This is only useful if done to elements <i>before</i> they are processed. Typically <b>_chasetogi</b> or <b>_followlink</b> is specified early in an instance's processing, so that when the elements found by one of these actions are processed in their turn, the added actions are performed. <b>_insertnode</b> would be specified as the action of a <i>spec-id</i> pointed to in a <b>_chasetogi</b> or <b>_followlink</b> usage.</dd> 
<dt><b>_location</b></dt> 
<dd>The location of the current element is printed to the output stream in several ways: the path to the element (see <b>_path</b>), a position hint, which is the nearest title, the line number, if the ESIS (output from <b>onsgmls</b>) contains line numbers, and the ID of the element, if it has one. This is especially useful when using the <b>Message</b> action to validate an instance.</dd> 
<dt><b>_namelist</b> <i>spec-id</i> [<i>spec-id2</i>]</dt> 
<dd>This assumes that the content of the current element is a namelist (a list of element IDs), and applies the action based on <i>spec-id</i> for each element pointed to. If <i>spec-id2</i> is specified, it will use <i>spec-id</i> for the first ID in the namelist and <i>spec-id2</i> for the others.</dd> 
<dt><b>_nchild</b> [<i>gi</i>]</dt> 
<dd>Print the number of child elements of the element to the output stream. If <i>gi</i> is specified, print the number of child element with that name.</dd> 
<dt><b>_osftable</b> <b>tex</b>|<b>tbl</b>|<b>check</b> [<i>flag</i>]</dt> 
<dd>Print table markup into the output stream. The format depends on whether <b>tex</b> or <b>tbl</b> is specified. The <i>flag</i> may be one of <b>cellstart</b>, <b>cellend</b>, <b>rowstart</b>, <b>rowend</b>, <b>top</b>, or <b>bottom</b>. The value determines what markup or text will be generated. If <b>cellstart</b> is specified, the correct markup for the beginning of a cell is output. If <b>top</b>, <b>bottom</b>, or <b>rowend</b> are specified, the correct markup for the end of the appropriate position is printed to the output stream. If <b>check</b> is specified, the attributes and child elements are checked for errors and consistency.</dd> 
<dt><b>_path</b></dt> 
<dd>Print the path to current GI to the output stream. A path is each element, going down the tree from the topmost element. A number in parentheses after each element name shows which child element the next one is in the order of children for that element. Ordering starts at 0. For example: OSF-BOOK(3) BODY(0) CHAPTER(4) SECTION. This says the path is <b>&lt;OSF-BOOK&gt;</b>'s third child, <b>&lt;BODY&gt;</b>'s zeroth, and <b>&lt;CHAPTER&gt;</b>'s fourth, which is named <b>&lt;SECTION&gt;</b>.</dd> 
<dt><b>_pattr</b> <i>name</i></dt> 
<dd>Print the value of parent's attribute whose name is <i>name</i> to the output stream.</dd> 
<dt><b>_pfind</b> <i>rel</i> <i>gi</i> <i>spec-id</i></dt> 
<dd>This is exactly the same as <b>_find</b> except that the search starts at the current element's parent.</dd> 
<dt><b>_relation</b> <i>relationship</i> <i>gi</i> <i>spec-id</i> [<i>spec-id2</i>]</dt> 
<dd>If the <i>gi</i> has the specified <i>relationship</i> to the current element, perform the action specified by <i>spec-id</i> on the current element. If the relationship test fails and <i>spec-id2</i> is specified, perform that action. See the discussion of the criteria field <b>Relation</b> for acceptable relationship names.</dd> 
<dt><b>_set</b> <i>varname</i> <i>value</i></dt> 
<dd>Set the value of the variable <i>varname</i> to <i>value</i>.</dd> 
<dt><b>_isset</b> <i>varname</i> [<i>value</i>] <i>spec-id</i></dt> 
<dd>If the value of the variable <i>varname</i> is set to <i>value</i>, then perform action referred to by <i>spec-id</i>. If <i>value</i> is not specified, action will be performed if <i>varname</i> is set to any value.</dd> 
<dt><b>_!</b> <i>command</i></dt> 
<dd>Run the command <i>command</i>, directing its standard output into the output stream.</dd>
</dl> <h3>Immediate Variables</h3>
<p><i>Immediate variables</i> are like special variables, except that they are expanded when the transpec is originally processed (special variables are processed later, near when the final output is being generated). The general syntax of immediate variables is <b>${+</b><i>immediate_variable ...</i><b>}</b>.</p>
<p>There is currently only one immediate variable defined:</p>
<dl> 
<dt><b>+content</b></dt> 
<dd>This special variable is replaced by the data content of the current element.</dd>
</dl> <h2>Examples</h2>
<p>The following will output the given string for elements whose generic identifier is <b>P</b> (for paragraph). At the start of processing this element, the program ensures that the output starts on a new line, the <b>troff</b> macro <b>&lt;.P&gt;</b> is output, then a newline. At the end of this element processing, the program ensures that the output starts on a new line.</p>
<pre>GI:             P
StartText:      ^.P^
EndText:        ^
-
</pre>
<p>The following will output the given string for elements whose generic identifier is <b>CMD-ARGUMENT</b> and which have an attribute <b>PRESENCE</b> set to the value <b>OPTIONAL</b>.</p>
<pre>GI:             CMD-ARGUMENT
AttValue:       PRESENCE OPTIONAL
StartText:      $\\[
EndText:        $\\]
-
</pre>
<p>The following prints the section number, title, and page number of the target of a cross reference. Assume the cross reference points to a section element, which contains a title element. The criteria for this spec to match is that the attribute <b>OSFROLE</b> is set to the value <b>getfull</b>. The action is to replace the content of the <b>&lt;XREF&gt;</b> element with the given string. When processing the string, <b>instant</b> will follow the IDREF attributes of <b>&lt;XREF&gt;</b> until an element with no IDREF attributes is found. It will then apply the transpec numbered <b>87</b> to that element, which will print the name of the GI in mixed case into the output stream. It will then print the LaTeX reference instruction with the value of the <b>LINKEND</b> attribute as an argument. (This will become the section number after processing by LaTeX.) It will then follow IDREFs until if finds an element whose GI is <b>TITLE</b> or which has a child element with that GI. It will apply the transpec numbered <b>1</b> to that element, which copies the title into the output stream where the cross reference occurs. Finally, it will print the word <b>page</b> followed by the LaTeX instruction to obtain the page number of a reference.</p>
<pre>GI:             XREF
AttValue:       OSFROLE getfull
Replace:        ${_followlink 87} \\ref{${LINKEND}},\s
                {\\bf ${_chasetogi TITLE 1}}, page \\pageref{${LINKEND}}
-
# Print GI name, in mixed case
GI:             _pr_gi_name
SpecID:         87
Ignore:         1
EndText:        ${_gi M}
-
GI:             _pass-text
SpecID:         1
-
</pre> <h2>Related Information</h2>
<p><b><a href="/docs/linux/man/1-instant/">instant</a></b>(1), <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1), <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1).</p>
