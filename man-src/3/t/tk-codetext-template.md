---
title: "Tk::CodeText::Template(3)"
name: "tk-codetext-template"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-template/"
description: "Tk::CodeText::Template – a template for syntax highlighting plugins"
---

<p>Tk::CodeText::Template – a template for syntax highlighting plugins</p>  <h2>DESCRIPTION</h2>
<p>Tk::CodeText::Template is a framework to assist authors of plugin modules. All methods to provide highlighting in a Tk::CodeText widget are there, Just no syntax definitions and callbacks. An instance of Tk::CodeText::Template should never be created, it's meant to be sub classed only.</p> <h2>METHODS</h2>
<dl> 
<dt><b>callbacks</b>({<i>'Tagname'</i> =&gt; <i>\&amp;callback</i>, ...});</dt> 
<dd>sets and returns the instance variable 'callbacks'</dd> 
<dt><b>highlight</b>(<i>$text</i><i></i>);</dt> 
<dd>highlights <i>$text</i><i></i>. It does so by selecting the proper callback from the <b>commands</b> hash and invoke it. It will do so untill $text has been reduced to an empty string.</dd> 
<dt><b>listAdd</b>(<i>'listname'</i>, <i>$item1</i><i></i>, <i></i><i>$item2</i><i></i> ...);</dt> 
<dd>Adds a list to the 'lists' hash.</dd> 
<dt><b>lists</b>(<i>?\%lists?</i>);</dt> 
<dd>sets and returns the instance variable 'lists'.</dd> 
<dt><b>out</b>(<i>?\@highlightedlist?</i>);</dt> 
<dd>sets and returns the instance variable 'out'.</dd> 
<dt><b>parserError</b>(<i>'text'</i>);</dt> 
<dd>Error trapping method. Tries to escape the current mode. If that is not possible, it will parse the text with the default tag. Furthermore it complains about being called at all. Usefull for debugging when writing a new plugin.</dd> 
<dt><b>rules</b>(<i>?\@rules?</i>)</dt> 
<dd>sets and returns a reference to a list of tagnames and options. By default it is set to [].</dd> 
<dt><b>snippetAppend</b>(<i>$string</i><i></i>)</dt> 
<dd>appends <i>$string</i><i></i> to the current snippet.</dd> 
<dt><b>snippetParse</b>(<i>?$text?</i>, <i>?$tagname?</i>)</dt> 
<dd>parses $text to the 'out' list, and assigns $tagname to it. If $tagname is not specified it will look for the tagname by calling <b>stackTop</b>. If <i>$text</i><i></i> is also not specified it will look for text by calling <b>snippet</b>.</dd> 
<dt><b>stack</b></dt> 
<dd>sets and returns the instance variable 'stack', a reference to an array.</dd> 
<dt><b>stackPull</b></dt> 
<dd>retrieves the element that is on top of the stack, decrements stacksize by 1.</dd> 
<dt><b>stackPush</b>(<i>$tagname</i><i></i>)</dt> 
<dd>puts <i>$tagname</i><i></i> on top of the stack, increments stacksize by 1</dd> 
<dt><b>stackTop</b></dt> 
<dd>retrieves the element that is on top of the stack.</dd> 
<dt><b>stateCompare</b>(<i>\@state</i>);</dt> 
<dd>Compares two lists, \@state and the stack. returns true if they match.</dd> 
<dt><b>stateGet</b></dt> 
<dd>Returns a list containing the entire stack.</dd> 
<dt><b>stateSet</b>(<i>@list</i><i></i>)</dt> 
<dd>Accepts <i>@list</i><i></i> as the current stack.</dd> 
<dt><b>tokenParse</b>(<i>'Tagname'</i>);</dt> 
<dd>Parses the currently build snippet and tags it with 'Tagname'</dd> 
<dt><b>tokenTest</b>(<i>$value</i><i></i>, <i>'Listname'</i>);</dt> 
<dd>returns true if $value is and element of 'Listname' in the 'lists' hash</dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown.</p>
