---
title: "Syntax::Highlight::Engine::Kate::Template(3)"
name: "syntax-highlight-engine-kate-template"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-highlight-engine-kate-template/"
description: "Syntax::Highlight::Engine::Kate::Template – a template for syntax highlighting plugins"
---

<p>Syntax::Highlight::Engine::Kate::Template – a template for syntax highlighting plugins</p> <h2>DESCRIPTION</h2>
<p>Syntax::Highlight::Engine::Kate::Template is a framework to assist authors of plugin modules. All methods to provide highlighting to the Syntax::Highlight::Engine::Kate module are there, Just no syntax definitions and callbacks. An instance of Syntax::Highlight::Engine::Kate::Template should never be created, it's meant to be sub classed only.</p> <h2>METHODS</h2>
<dl> 
<dt><b>attributes</b>(<i>?$attributesref?</i>);</dt> 
<dd>Sets and returns a reference to the attributes hash.</dd> 
<dt><b>basecontext</b>(<i>?$context?</i>);</dt> 
<dd>Sets and returns the basecontext instance variable. This is the context that is used when highlighting starts.</dd> 
<dt><b>captured</b>(<i>$cap</i><i></i>);</dt> 
<dd>Puts $cap in the first element of the stack, the current context. Used when the context is dynamic.</dd> 
<dt><b>capturedGet</b>(<i>$num</i><i></i>);</dt> 
<dd>Returns the $num'th element that was captured in the current context.</dd> 
<dt><b>capturedParse</b>(<i>$string</i><i></i>, <i></i><i>$mode</i><i></i>);</dt> 
<dd>If <b>$mode</b><b></b> is specified, <b></b><b>$string</b><b></b> should only be one character long and numeric. <b>capturedParse</b> will return the Nth captured element of the current context. <p>If <b>$mode</b><b></b> is not specified, all occurrences of %[1-9] will be replaced by the captured element of the current context.</p> </dd> 
<dt><b>column</b></dt> 
<dd>returns the column position in the line that is currently highlighted.</dd> 
<dt><b>contextdata</b>(<i>\%data</i>);</dt> 
<dd>Sets and returns a reference to the contextdata hash.</dd> 
<dt><b>contextInfo</b>(<i>$context</i><i></i>, <i></i><i>$item</i><i></i>);</dt> 
<dd>returns the value of several context options. <b>$item</b><b></b> can be <b>callback</b>, <b>attribute</b>, <b>lineending</b>, <b>linebeginning</b>, <b>fallthrough</b>.</dd> 
<dt><b>contextParse</b>(<i>$plugin</i><i></i>, <i></i><i>$context</i><i></i>);</dt> 
<dd>Called by the plugins after a test succeeds. if <b>$context</b><b></b> has following values:  <pre> #pop       returns to the previous context, removes to top item in the stack. Can
            also be specified as #pop#pop etc.
 #stay      does nothing.
 ##....     Switches to the plugin specified in .... and assumes it's basecontext.
 ....       Swtiches to the context specified in ....
    </pre> </dd> 
<dt><b>deliminators</b>(<i>?$delim?</i>);</dt> 
<dd>Sets and returns a string that is a regular expression for detecting deliminators.</dd> 
<dt><b>engine</b></dt> 
<dd>Returns a reference to the Syntax::Highlight::Engine::Kate module that created this plugin.</dd> 
<dt><b>firstnonspace</b>(<i>$string</i><i></i>);</dt> 
<dd>returns true if the current line did not contain a non-spatial character so far and the first character in <b>$string</b><b></b> is also a spatial character.</dd> 
<dt><b>formatTable</b></dt> 
<dd>sets and returns the instance variable <b>format_table</b>. See also the option <b>format_table</b></dd> 
<dt><b>highlight</b>(<i>$text</i><i></i>);</dt> 
<dd>highlights <i>$text</i><i></i>. It does so by selecting the proper callback from the <b>commands</b> hash and invoke it. It will do so until $text has been reduced to an empty string. returns a paired list of snippets of text and the attribute with which they should be highlighted.</dd> 
<dt><b>highlightText</b>(<i>$text</i><i></i>);</dt> 
<dd>highlights <i>$text</i><i></i> and reformats it using the <b>format_table</b> and <b>substitutions</b></dd> 
<dt><b>includePlugin</b>(<i>$language</i><i></i>, <i>\$text</i>);</dt> 
<dd>Includes the plugin for <b>$language</b><b></b> in the highlighting.</dd> 
<dt><b>includeRules</b>(<i>$language</i><i></i>, <i>\$text</i>);</dt> 
<dd>Includes the plugin for <b>$language</b><b></b> in the highlighting.</dd> 
<dt><b>keywordscase</b></dt> 
<dd>Sets and returns the keywordscase instance variable.</dd> 
<dt><b>lastchar</b></dt> 
<dd>return the last character that was processed.</dd> 
<dt><b>lastcharDeliminator</b></dt> 
<dd>returns true if the last character processed was a deliminator.</dd> 
<dt><b>linesegment</b></dt> 
<dd>returns the string of text in the current line that has been processed so far,</dd> 
<dt><b>linestart</b></dt> 
<dd>returns true if processing is currently at the beginning of a line.</dd> 
<dt><b>listAdd</b>(<i>'listname'</i>, <i>$item1</i><i></i>, <i></i><i>$item2</i><i></i> ...);</dt> 
<dd>Adds a list to the 'lists' hash.</dd> 
<dt><b>lists</b>(<i>?\%lists?</i>);</dt> 
<dd>sets and returns the instance variable 'lists'.</dd> 
<dt><b>out</b>(<i>?\@highlightedlist?</i>);</dt> 
<dd>sets and returns the instance variable 'out'.</dd> 
<dt><b>parseResult</b>(<i>\$text</i>, <i>$match</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
<dd>Called by every one of the test methods below. If the test matches, it will do a couple of subtests. If <b>$column</b><b></b> is a defined numerical value it will test if the process is at the requested column. If <b></b><b>$firnonspace</b><b></b> is true, it will test this also. Ig it is not a look ahead and all tests are passed, <b></b><b>$match</b><b></b> is then parsed and removed from <b>$$text</b>.</dd> 
<dt><b>pluginGet</b>(<i>$language</i><i></i>);</dt> 
<dd>Returns a reference to a plugin object for the specified language. Creating an instance if needed.</dd> 
<dt><b>reset</b></dt> 
<dd>Resets the highlight engine to a fresh state, does not change the syntx.</dd> 
<dt><b>snippet</b></dt> 
<dd>Contains the current snippet of text that will have one attribute. The moment the attribute changes it will be parsed.</dd> 
<dt><b>snippetAppend</b>(<i>$string</i><i></i>)</dt> 
<dd>appends <i>$string</i><i></i> to the current snippet.</dd> 
<dt><b>snippetAttribute</b>(<i>$attribute</i><i></i>)</dt> 
<dd>Sets and returns the used attribute.</dd> 
<dt><b>snippetForce</b></dt> 
<dd>Forces the current snippet to be parsed.</dd> 
<dt><b>snippetParse</b>(<i>$text</i><i></i>, <i>?$attribute?</i>)</dt> 
<dd>If attribute is defined and differs from the current attribute it does a snippetForce and sets the current attribute to <b>$attribute</b><b></b>. Then it does a snippetAppend of <b></b><b>$text</b><b></b></dd> 
<dt><b>stack</b></dt> 
<dd>sets and returns the instance variable 'stack', a reference to an array</dd> 
<dt><b>stackPull</b></dt> 
<dd>retrieves the element that is on top of the stack, decrements stacksize by 1.</dd> 
<dt><b>stackPush</b>(<i>$tagname</i><i></i>);</dt> 
<dd>puts <i>$tagname</i><i></i> on top of the stack, increments stacksize by 1</dd> 
<dt><b>stackTop</b></dt> 
<dd>Retrieves the element that is on top of the stack.</dd> 
<dt><b>stateCompare</b>(<i>\@state</i>)</dt> 
<dd>Compares two lists, \@state and the stack. returns true if they match.</dd> 
<dt><b>stateGet</b></dt> 
<dd>Returns a list containing the entire stack.</dd> 
<dt><b>stateSet</b>(<i>@list</i><i></i>)</dt> 
<dd>Accepts <i>@list</i><i></i> as the current stack.</dd> 
<dt><b>substitutions</b></dt> 
<dd>sets and returns a reference to the substitutions hash.</dd>
</dl>
<p>The methods below all return a boolean value.</p>
<dl> 
<dt><b>testAnyChar</b>(<i>\$text</i>, <i>$string</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testDetectChar</b>(<i>\$text</i>, <i>$char</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$dynamic</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testDetect2Chars</b>(<i>\$text</i>, <i>$char1</i><i></i>, <i></i><i>$char2</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$dynamic</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testDetectIdentifier</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testDetectSpaces</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testFloat</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testHlCChar</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testHlCHex</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testHlCOct</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testHlCStringChar</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testInt</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testKeyword</b>(<i>\$text</i>, <i>$list</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testLineContinue</b>(<i>\$text</i>, <i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testRangeDetect</b>(<i>\$text</i>, <i>$char1</i><i></i>, <i></i><i>$char2</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testRegExpr</b>(<i>\$text</i>, <i>$reg</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$dynamic</i><i></i>, <i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 
 
<dt><b>testStringDetect</b>(<i>\$text</i>, <i>$string</i><i></i>, <i></i><i>$insensitive</i><i></i>, <i></i><i>$dynamic</i><i></i>, I<i></i><i>$lookahaed</i><i></i>, <i></i><i>$column</i><i></i>, <i></i><i>$firstnonspace</i><i></i>, <i></i><i>$context</i><i></i>, <i></i><i>$attribute</i><i></i>);</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>All the people who wrote Kate and the syntax highlight xml files.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is written and maintained by:</p>
<p>Hans Jeuken &lt; haje at toneel dot demon dot nl &gt;</p>
<p>Copyright (c) 2006 by Hans Jeuken, all rights reserved.</p>
<p>You may freely distribute and/or modify this module under same terms as Perl itself</p> <h2>SEE ALSO</h2>
<p>Synax::Highlight::Engine::Kate http:://www.kate-editor.org</p>
