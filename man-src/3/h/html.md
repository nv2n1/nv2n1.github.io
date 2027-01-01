---
title: "html(3)"
name: "html"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html/"
description: "html – Procedures to generate HTML structures"
---

<p>html – Procedures to generate HTML structures</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require html ?1.6?</p><p>::html::author author</p><p>::html::bodyTag args</p><p>::html::cell param value ?tag?</p><p>::html::checkbox name value</p><p>::html::checkSet key sep list</p><p>::html::checkValue name ?value?</p><p>::html::closeTag</p><p>::html::default key ?param?</p><p>::html::description description</p><p>::html::end</p><p>::html::eval arg ?args?</p><p>::html::extractParam param key ?varName?</p><p>::html::font args</p><p>::html::for start test next body</p><p>::html::foreach varlist1 list1 ?varlist2 list2 ...? body</p><p>::html::formValue name ?defvalue?</p><p>::html::getFormInfo args</p><p>::html::getTitle</p><p>::html::h level string ?param?</p><p>::html::h1 string ?param?</p><p>::html::h2 string ?param?</p><p>::html::h3 string ?param?</p><p>::html::h4 string ?param?</p><p>::html::h5 string ?param?</p><p>::html::h6 string ?param?</p><p>::html::hdrRow args</p><p>::html::head title</p><p>::html::headTag string</p><p>::html::html_entities string</p><p>::html::if expr1 body1 ?elseif expr2 body2 ...? ?else bodyN?</p><p>::html::init ?list?</p><p>::html::keywords args</p><p>::html::mailto email ?subject?</p><p>::html::meta args</p><p>::html::meta_name args</p><p>::html::meta_equiv args</p><p>::html::meta_charset charset</p><p>::html::css href</p><p>::html::css-clear</p><p>::html::js href</p><p>::html::js-clear</p><p>::html::minorList list ?ordered?</p><p>::html::minorMenu list ?sep?</p><p>::html::nl2br string</p><p>::html::openTag tag ?param?</p><p>::html::paramRow list ?rparam? ?cparam?</p><p>::html::passwordInput ?name?</p><p>::html::passwordInputRow label ?name?</p><p>::html::quoteFormValue value</p><p>::html::radioSet key sep list</p><p>::html::radioValue name value</p><p>::html::refresh seconds url</p><p>::html::row args</p><p>::html::select name param choices ?current?</p><p>::html::selectPlain name param choices ?current?</p><p>::html::set var val</p><p>::html::submit label ?name? ?title?</p><p>::html::tableFromArray arrname ?param? ?pat?</p><p>::html::tableFromList querylist ?param?</p><p>::html::textarea name ?param? ?current?</p><p>::html::textInput name value args</p><p>::html::textInputRow label name value args</p><p>::html::varEmpty name</p><p>::html::while test body</p><p>::html::doctype id</p><p>::html::wrapTag tag ?text? ?args?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>html</b> provides commands that generate HTML. These commands typically return an HTML string as their result. In particular, they do not output their result to <b>stdout</b>.</p>
<p>The command <b>::html::init</b> should be called early to initialize the module. You can also use this procedure to define default values for HTML tag parameters.</p>
<dl> 
<dt><b>::html::author</b> <i>author</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define an author for the page. The author is noted in a comment in the HEAD section.</dd> 
<dt><b>::html::bodyTag</b> <i>args</i></dt> 
<dd>Generate a <i>body</i> tag. The tag parameters are taken from <i>args</i> or from the body.* attributes define with <b>::html::init</b>.</dd> 
<dt><b>::html::cell</b> <i>param value</i> ?<i>tag</i>?</dt> 
<dd>Generate a <i>td</i> (or <i>th</i>) tag, a value, and a closing <i>td</i> (or <i>th</i>) tag. The tag parameters come from <i>param</i> or TD.* attributes defined with <b>::html::init</b>. This uses <b>::html::font</b> to insert a standard <i>font</i> tag into the table cell. The <i>tag</i> argument defaults to &quot;td&quot;.</dd> 
<dt><b>::html::checkbox</b> <i>name value</i></dt> 
<dd>Generate a <i>checkbox</i> form element with the specified name and value. This uses <b>::html::checkValue</b>.</dd> 
<dt><b>::html::checkSet</b> <i>key sep list</i></dt> 
<dd>Generate a set of <i>checkbox</i> form elements and associated labels. The <i>list</i> should contain an alternating list of labels and values. This uses <b>::html::checkbox</b>. All the <i>checkbox</i> buttons share the same <i>key</i> for their name. The <i>sep</i> is text used to separate the elements.</dd> 
<dt><b>::html::checkValue</b> <i>name</i> ?<i>value</i>?</dt> 
<dd>Generate the &quot;name=<i>name</i> value=<i>value</i>&quot; for a <i>checkbox</i> form element. If the CGI variable <i>name</i> has the value <i>value</i>, then SELECTED is added to the return value. <i>value</i> defaults to &quot;1&quot;.</dd> 
<dt><b>::html::closeTag</b></dt> 
<dd>Pop a tag off the stack created by <b>::html::openTag</b> and generate the corresponding close tag (e.g., &lt;/body&gt;).</dd> 
<dt><b>::html::default</b> <i>key</i> ?<i>param</i>?</dt> 
<dd>This procedure is used by <b>::html::tagParam</b> to generate the name, value list of parameters for a tag. The <b>::html::default</b> procedure is used to generate default values for those items not already in <i>param</i>. If the value identified by <i>key</i> matches a value in <i>param</i> then this procedure returns the empty string. Otherwise, it returns a &quot;parameter=value&quot; string for a form element identified by <i>key</i>. The <i>key</i> has the form &quot;tag.parameter&quot; (e.g., body.bgcolor). Use <b>::html::init</b> to register default values. <i>param</i> defaults to the empty string.</dd> 
<dt><b>::html::description</b> <i>description</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a description <i>meta</i> tag for the page. This tag is generated later in the call to <b>::html::head</b>.</dd> 
<dt><b>::html::end</b></dt> 
<dd>Pop all open tags from the stack and generate the corresponding close HTML tags, (e.g., &lt;/body&gt;&lt;/html&gt;).</dd> 
<dt><b>::html::eval</b> <i>arg</i> ?<i>args</i>?</dt> 
<dd>This procedure is similar to the built-in Tcl <b>eval</b> command. The only difference is that it returns &quot;&quot; so it can be called from an HTML template file without appending unwanted results.</dd> 
<dt><b>::html::extractParam</b> <i>param key</i> ?<i>varName</i>?</dt> 
<dd>This is a parsing procedure that extracts the value of <i>key</i> from <i>param</i>, which is a HTML-style &quot;name=quotedvalue&quot; list. <i>varName</i> is used as the name of a Tcl variable that is changed to have the value found in the parameters. The function returns 1 if the parameter was found in <i>param</i>, otherwise it returns 0. If the <i>varName</i> is not specified, then <i>key</i> is used as the variable name.</dd> 
<dt><b>::html::font</b> <i>args</i></dt> 
<dd>Generate a standard <i>font</i> tag. The parameters to the tag are taken from <i>args</i> and the HTML defaults defined with <b>::html::init</b>.</dd> 
<dt><b>::html::for</b> <i>start test next body</i></dt> 
<dd>This procedure is similar to the built-in Tcl <b>for</b> control structure. Rather than evaluating the body, it returns the subst'ed <i>body</i>. Each iteration of the loop causes another string to be concatenated to the result value.</dd> 
<dt><b>::html::foreach</b> <i>varlist1 list1</i> ?<i>varlist2 list2 ...</i>? <i>body</i></dt> 
<dd>This procedure is similar to the built-in Tcl <b>foreach</b> control structure. Rather than evaluating the body, it returns the subst'ed <i>body</i>. Each iteration of the loop causes another string to be concatenated to the result value.</dd> 
<dt><b>::html::formValue</b> <i>name</i> ?<i>defvalue</i>?</dt> 
<dd>Return a name and value pair, where the value is initialized from existing CGI data, if any. The result has this form:  </dd>
</dl> <pre>  name=&quot;fred&quot; value=&quot;freds value&quot;
</pre> <dl> 
<dt><b>::html::getFormInfo</b> <i>args</i></dt> 
<dd>Generate hidden fields to capture form values. If <i>args</i> is empty, then hidden fields are generated for all CGI values. Otherwise args is a list of string match patterns for form element names.</dd> 
<dt><b>::html::getTitle</b></dt> 
<dd>Return the title string, with out the surrounding <i>title</i> tag, set with a previous call to <b>::html::title</b>.</dd> 
<dt><b>::html::h</b> <i>level string</i> ?<i>param</i>?</dt> 
<dd>Generate a heading (e.g., <i>h</i><b>level</b>) tag. The <i>string</i> is nested in the heading, and <i>param</i> is used for the tag parameters.</dd> 
<dt><b>::html::h1</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h1</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::h2</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h2</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::h3</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h3</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::h4</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h4</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::h5</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h5</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::h6</b> <i>string</i> ?<i>param</i>?</dt> 
<dd>Generate an <i>h6</i> tag. See <b>::html::h</b>.</dd> 
<dt><b>::html::hdrRow</b> <i>args</i></dt> 
<dd>Generate a table row, including <i>tr</i> and <i>th</i> tags. Each value in <i>args</i> is place into its own table cell. This uses <b>::html::cell</b>.</dd> 
<dt><b>::html::head</b> <i>title</i></dt> 
<dd>Generate the <i>head</i> section that includes the page <i>title</i>. If previous calls have been made to <b>::html::author</b>, <b>::html::keywords</b>, <b>::html::description</b>, or <b>::html::meta</b> then additional tags are inserted into the <i>head</i> section. This leaves an open <i>html</i> tag pushed on the stack with <b>::html::openTag</b>.</dd> 
<dt><b>::html::headTag</b> <i>string</i></dt> 
<dd>Save a tag for inclusion in the <i>head</i> section generated by <b>::html::head</b>. The <i>string</i> is everything in the tag except the enclosing angle brackets, &lt; &gt;.</dd> 
<dt><b>::html::html_entities</b> <i>string</i></dt> 
<dd>This command replaces all special characters in the <i>string</i> with their HTML entities and returns the modified text.</dd> 
<dt><b>::html::if</b> <i>expr1 body1</i> ?<b>elseif</b> <i>expr2 body2 ...</i>? ?<b>else</b> <i>bodyN</i>?</dt> 
<dd>This procedure is similar to the built-in Tcl <b>if</b> control structure. Rather than evaluating the body of the branch that is taken, it returns the subst'ed <i>body</i>. Note that the syntax is slightly more restrictive than that of the built-in Tcl <b>if</b> control structure.</dd> 
<dt><b>::html::init</b> ?<i>list</i>?</dt> 
<dd><b>::html::init</b> accepts a Tcl-style name-value list that defines values for items with a name of the form &quot;tag.parameter&quot;. For example, a default with key &quot;body.bgcolor&quot; defines the background color for the <i>body</i> tag.</dd> 
<dt><b>::html::keywords</b> <i>args</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a keyword <i>meta</i> tag for the page. The <i>meta</i> tag is included in the result of <b>::html::head</b>.</dd> 
<dt><b>::html::mailto</b> <i>email</i> ?<i>subject</i>?</dt> 
<dd>Generate a hypertext link to a mailto: URL.</dd> 
<dt><b>::html::meta</b> <i>args</i></dt> 
<dd>Compatibility name for <b>html::meta_name</b>.</dd> 
<dt><b>::html::meta_name</b> <i>args</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a <i>meta</i> tag for the page. The arguments (<i>args</i>) are a Tcl-style name, value list that is used for the <b>name=</b> and <b>content=</b> attributes of the <i>meta</i> tag. The <i>meta</i> tag is included in the result of <b>::html::head</b>.</dd> 
<dt><b>::html::meta_equiv</b> <i>args</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a <i>meta</i> tag for the page. The arguments (<i>args</i>) are a Tcl-style name, value list that is used for the <b>http-equiv=</b> and <b>content=</b> attributes of the <i>meta</i> tag. The <i>meta</i> tag is included in the result of <b>::html::head</b>.</dd> 
<dt><b>::html::meta_charset</b> <i>charset</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a <i>meta</i> tag for the page. The <i>charset</i> is used with the <b>charset=</b> attribute of the <i>meta</i> tag. The <i>meta</i> tag is included in the result of <b>::html::head</b>.</dd> 
<dt><b>::html::css</b> <i>href</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a <i>link</i> tag for a linked CSS document. The <i>href</i> value is a HTTP URL to a CSS document. The <i>link</i> tag is included in the result of <b>::html::head</b>. <p>Multiple calls of this command are allowed, enabling the use of multiple CSS document references. In other words, the arguments of multiple calls are accumulated, and do not overwrite each other.</p> </dd> 
<dt><b>::html::css-clear</b></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to clear all links to CSS documents. <p>Multiple calls of this command are allowed, doing nothing after the first of a sequence with no intervening <b>::html::css</b>.</p> </dd> 
<dt><b>::html::js</b> <i>href</i></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to define a <i>script</i> tag for a linked JavaScript document. The <i>href</i> is a HTTP URL to a JavaScript document. The <i>script</i> tag is included in the result of <b>::html::head</b>. <p>Multiple calls of this command are allowed, enabling the use of multiple JavaScript document references. In other words, the arguments of multiple calls are accumulated, and do not overwrite each other.</p> </dd> 
<dt><b>::html::js-clear</b></dt> 
<dd><i>Side effect only</i>. Call this before <b>::html::head</b> to clear all links to JavaScript documents. <p>Multiple calls of this command are allowed, doing nothing after the first of a sequence with no intervening <b>::html::js</b>.</p> </dd> 
<dt><b>::html::minorList</b> <i>list</i> ?<i>ordered</i>?</dt> 
<dd>Generate an ordered or unordered list of links. The <i>list</i> is a Tcl-style name, value list of labels and urls for the links. <i>ordered</i> is a boolean used to choose between an ordered or unordered list. It defaults to <b>false</b>.</dd> 
<dt><b>::html::minorMenu</b> <i>list</i> ?<i>sep</i>?</dt> 
<dd>Generate a series of hypertext links. The <i>list</i> is a Tcl-style name, value list of labels and urls for the links. The <i>sep</i> is the text to put between each link. It defaults to &quot; | &quot;.</dd> 
<dt><b>::html::nl2br</b> <i>string</i></dt> 
<dd>This command replaces all line-endings in the <i>string</i> with a <i>br</i> tag and returns the modified text.</dd> 
<dt><b>::html::openTag</b> <i>tag</i> ?<i>param</i>?</dt> 
<dd>Push <i>tag</i> onto a stack and generate the opening tag for <i>tag</i>. Use <b>::html::closeTag</b> to pop the tag from the stack. The second argument provides any tag arguments, as a list whose elements are formatted to be in the form &quot;<b>key</b>=<b>value</b>&quot;.</dd> 
<dt><b>::html::paramRow</b> <i>list</i> ?<i>rparam</i>? ?<i>cparam</i>?</dt> 
<dd>Generate a table row, including <i>tr</i> and <i>td</i> tags. Each value in <i>list</i> is placed into its own table cell. This uses <b>::html::cell</b>. The value of <i>rparam</i> is used as parameter for the <i>tr</i> tag. The value of <i>cparam</i> is passed to <b>::html::cell</b> as parameter for the <i>td</i> tags.</dd> 
<dt><b>::html::passwordInput</b> ?<i>name</i>?</dt> 
<dd>Generate an <i>input</i> tag of type <i>password</i>. The <i>name</i> defaults to &quot;password&quot;.</dd> 
<dt><b>::html::passwordInputRow</b> <i>label</i> ?<i>name</i>?</dt> 
<dd>Format a table row containing a label and an <i>input</i> tag of type <i>password</i>. The <i>name</i> defaults to &quot;password&quot;.</dd> 
<dt><b>::html::quoteFormValue</b> <i>value</i></dt> 
<dd>Quote special characters in <i>value</i> by replacing them with HTML entities for quotes, ampersand, and angle brackets.</dd> 
<dt><b>::html::radioSet</b> <i>key sep list</i></dt> 
<dd>Generate a set of <i>input</i> tags of type <i>radio</i> and an associated text label. All the radio buttons share the same <i>key</i> for their name. The <i>sep</i> is text used to separate the elements. The <i>list</i> is a Tcl-style label, value list.</dd> 
<dt><b>::html::radioValue</b> <i>name value</i></dt> 
<dd>Generate the &quot;name=<i>name</i> value=<i>value</i>&quot; for a <i>radio</i> form element. If the CGI variable <i>name</i> has the value <i>value</i>, then SELECTED is added to the return value.</dd> 
<dt><b>::html::refresh</b> <i>seconds url</i></dt> 
<dd>Set up a refresh <i>meta</i> tag. Call this before <b>::html::head</b> and the HEAD section will contain a <i>meta</i> tag that causes the document to refresh in <i>seconds</i> seconds. The <i>url</i> is optional. If specified, it specifies a new page to load after the refresh interval.</dd> 
<dt><b>::html::row</b> <i>args</i></dt> 
<dd>Generate a table row, including <i>tr</i> and <i>td</i> tags. Each value in <i>args</i> is place into its own table cell. This uses <b>::html::cell</b>. Ignores any default information set up via <b>::html::init</b>.</dd> 
<dt><b>::html::select</b> <i>name param choices</i> ?<i>current</i>?</dt> 
<dd>Generate a <i>select</i> form element and nested <i>option</i> tags. The <i>name</i> and <i>param</i> are used to generate the <i>select</i> tag. The <i>choices</i> list is a Tcl-style name, value list.</dd> 
<dt><b>::html::selectPlain</b> <i>name param choices</i> ?<i>current</i>?</dt> 
<dd>Like <b>::html::select</b> except that <i>choices</i> is a Tcl list of values used for the <i>option</i> tags. The label and the value for each <i>option</i> are the same.</dd> 
<dt><b>::html::set</b> <i>var val</i></dt> 
<dd>This procedure is similar to the built-in Tcl <b>set</b> command. The main difference is that it returns &quot;&quot; so it can be called from an HTML template file without appending unwanted results. The other difference is that it must take two arguments.</dd> 
<dt><b>::html::submit</b> <i>label</i> ?<i>name</i>? ?<i>title</i>?</dt> 
<dd>Generate an <i>input</i> tag of type <i>submit</i>. The <i>name</i> defaults to &quot;submit&quot;. When a non-empty <i>title</i> string is specified the button gains a <b>title=</b> attribute with that value.</dd> 
<dt><b>::html::tableFromArray</b> <i>arrname</i> ?<i>param</i>? ?<i>pat</i>?</dt> 
<dd>Generate a two-column <i>table</i> and nested rows to display a Tcl array. The table gets a heading that matches the array name, and each generated row contains a name, value pair. The array names are sorted (<b>lsort</b> without special options). The argument <i>param</i> is for the <i>table</i> tag and has to contain a pre-formatted string. The <i>pat</i> is a <b>string match</b> pattern used to select the array elements to show in the table. It defaults to <b>*</b>, i.e. the whole array is shown.</dd> 
<dt><b>::html::tableFromList</b> <i>querylist</i> ?<i>param</i>?</dt> 
<dd>Generate a two-column <i>table</i> and nested rows to display <i>querylist</i>, which is a Tcl dictionary. Each generated row contains a name, value pair. The information is shown in the same order as specified in the dictionary. The argument <i>param</i> is for the <i>table</i> tag and has to contain a pre-formatted string.</dd> 
<dt><b>::html::textarea</b> <i>name</i> ?<i>param</i>? ?<i>current</i>?</dt> 
<dd>Generate a <i>textarea</i> tag wrapped around its current values.</dd> 
<dt><b>::html::textInput</b> <i>name value args</i></dt> 
<dd>Generate an <i>input</i> form tag with type <i>text</i>. This uses <b>::html::formValue</b>. The args is any additional tag attributes you want to put into the <i>input</i> tag.</dd> 
<dt><b>::html::textInputRow</b> <i>label name value args</i></dt> 
<dd>Generate an <i>input</i> form tag with type <i>text</i> formatted into a table row with an associated label. The args is any additional tag attributes you want to put into the <i>input</i> tag.</dd> 
<dt><b>::html::varEmpty</b> <i>name</i></dt> 
<dd>This returns 1 if the named variable either does not exist or has the empty string for its value.</dd> 
<dt><b>::html::while</b> <i>test body</i></dt> 
<dd>This procedure is similar to the built-in Tcl <b>while</b> control structure. Rather than evaluating the body, it returns the subst'ed <i>body</i>. Each iteration of the loop causes another string to be concatenated to the result value.</dd> 
<dt><b>::html::doctype</b> <i>id</i></dt> 
<dd>This procedure can be used to build the standard DOCTYPE declaration string. It will return the standard declaration string for the id, or throw an error if the id is not known. The following id's are defined:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>HTML32</dd> 
<dt>[2]</dt> 
<dd>HTML40</dd> 
<dt>[3]</dt> 
<dd>HTML40T</dd> 
<dt>[4]</dt> 
<dd>HTML40F</dd> 
<dt>[5]</dt> 
<dd>HTML401</dd> 
<dt>[6]</dt> 
<dd>HTML401T</dd> 
<dt>[7]</dt> 
<dd>HTML401F</dd> 
<dt>[8]</dt> 
<dd>XHTML10S</dd> 
<dt>[9]</dt> 
<dd>XHTML10T</dd> 
<dt>[10]</dt> 
<dd>XHTML10F</dd> 
<dt>[11]</dt> 
<dd>XHTML11</dd> 
<dt>[12]</dt> 
<dd>XHTMLB</dd>
</dl> <dl> 
<dt><b>::html::wrapTag</b> <i>tag</i> ?<i>text</i>? ?<i>args</i>?</dt> 
<dd>A helper to wrap a <i>text</i> in a pair of open/close <i>tag</i>s. The arguments (<i>args</i>) are a Tcl-style name, value list that is used to provide attributes and associated values to the opening tag. The result is a string with the open <i>tag</i> along with the optional attributes, the optional text, and the closed tag.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>html</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>htmlparse, ncgi</p> <h2>KEYWORDS</h2>
<p>checkbox, checkbutton, form, html, radiobutton, table</p> <h2>CATEGORY</h2>
<p>CGI programming</p>
