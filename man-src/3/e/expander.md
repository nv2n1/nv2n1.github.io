---
title: "expander(3)"
name: "expander"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expander/"
description: "textutil::expander – Procedures to process templates and expand text."
---

<p>textutil::expander – Procedures to process templates and expand text.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::expander ?1.3.2?</p><p>::textutil::expander expanderName</p><p>expanderName cappend text</p><p>expanderName cget varname</p><p>expanderName cis cname</p><p>expanderName cname</p><p>expanderName cpop cname</p><p>expanderName ctopandclear</p><p>expanderName cpush cname</p><p>expanderName cset varname value</p><p>expanderName cvar varname</p><p>expanderName errmode newErrmode</p><p>expanderName evalcmd ?newEvalCmd?</p><p>expanderName expand string ?brackets?</p><p>expanderName lb ?newbracket?</p><p>expanderName rb ?newbracket?</p><p>expanderName reset</p><p>expanderName setbrackets lbrack rbrack</p><p>expanderName textcmd ?newTextCmd?</p><p>expanderName where</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The Tcl <b>subst</b> command is often used to support a kind of template processing. Given a string with embedded variables or function calls, <b>subst</b> will interpolate the variable and function values, returning the new string:</p>
 <pre>    % set greeting &quot;Howdy&quot;
    Howdy
    % proc place {} {return &quot;World&quot;}
    % subst {$greeting, [place]!}
    Howdy, World!
    %
</pre> <p>By defining a suitable set of Tcl commands, <b>subst</b> can be used to implement a markup language similar to HTML.</p>
<p>The <b>subst</b> command is efficient, but it has three drawbacks for this kind of template processing:</p>
<ul> <li>There's no way to identify and process the plain text between two embedded Tcl commands; that makes it difficult to handle plain text in a context-sensitive way.</li> <li>Embedded commands are necessarily bracketed by <b>[</b> and <b>]</b>; it's convenient to be able to choose different brackets in special cases. Someone producing web pages that include a large quantity of Tcl code examples might easily prefer to use <b>&lt;&lt;</b> and <b>&gt;&gt;</b> as the embedded code delimiters instead.</li> <li>There's no easy way to handle incremental input, as one might wish to do when reading data from a socket.</li>
</ul>
<p>At present, expander solves the first two problems; eventually it will solve the third problem as well.</p>
<p>The following section describes the command API to the expander; this is followed by the tutorial sections, see <b>TUTORIAL</b>.</p> <h2>EXPANDER API</h2>
<p>The <b>textutil::expander</b> package provides only one command, described below. The rest of the section is taken by a description of the methods for the expander objects created by this command.</p>
<dl> 
<dt><b>::textutil::expander</b> <i>expanderName</i></dt> 
<dd>The command creates a new expander object with an associated Tcl command whose name is <i>expanderName</i>. This command may be used to invoke various operations on the graph. If the <i>expanderName</i> is not fully qualified it is interpreted as relative to the current namespace. The command has the following general form:</dd>
</dl> <pre><i>expanderName</i> option ?<i>arg arg ...</i>?
</pre> <dl> 
 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl>
<p>The following commands are possible for expander objects:</p>
<dl> 
<dt><i>expanderName</i> <b>cappend</b> <i>text</i></dt> 
<dd>Appends a string to the output in the current context. This command should rarely be used by macros or application code.</dd> 
<dt><i>expanderName</i> <b>cget</b> <i>varname</i></dt> 
<dd>Retrieves the value of variable <i>varname</i>, defined in the current context.</dd> 
<dt><i>expanderName</i> <b>cis</b> <i>cname</i></dt> 
<dd>Determines whether or not the name of the current context is <i>cname</i>.</dd> 
<dt><i>expanderName</i> <b>cname</b></dt> 
<dd>Returns the name of the current context.</dd> 
<dt><i>expanderName</i> <b>cpop</b> <i>cname</i></dt> 
<dd>Pops a context from the context stack, returning all accumulated output in that context. The context must be named <i>cname</i>, or an error results.</dd> 
<dt><i>expanderName</i> <b>ctopandclear</b></dt> 
<dd>Returns the output currently captured in the topmost context and clears that buffer. This is similar to a combination of <b>cpop</b> followed by <b>cpush</b>, except that internal state (brackets) is preserved here.</dd> 
<dt><i>expanderName</i> <b>cpush</b> <i>cname</i></dt> 
<dd>Pushes a context named <i>cname</i> onto the context stack. The context must be popped by <b>cpop</b> before expansion ends or an error results.</dd> 
<dt><i>expanderName</i> <b>cset</b> <i>varname</i> <i>value</i></dt> 
<dd>Sets variable <i>varname</i> to <i>value</i> in the current context.</dd> 
<dt><i>expanderName</i> <b>cvar</b> <i>varname</i></dt> 
<dd>Retrieves the internal variable name of context variable <i>varname</i>; this allows the variable to be passed to commands like <b>lappend</b>.</dd> 
<dt><i>expanderName</i> <b>errmode</b> <i>newErrmode</i></dt> 
<dd>Sets the macro expansion error mode to one of <b>nothing</b>, <b>macro</b>, <b>error</b>, or <b>fail</b>; the default value is <b>fail</b>. The value determines what the expander does if an error is detected during expansion of a macro.</dd>
</dl> <dl> 
<dt><b>fail</b></dt> 
<dd>The error propagates normally and can be caught or ignored by the application.</dd> 
<dt><b>error</b></dt> 
<dd>The macro expands into a detailed error message, and expansion continues.</dd> 
<dt><b>macro</b></dt> 
<dd>The macro expands to itself; that is, it is passed along to the output unchanged.</dd> 
<dt><b>nothing</b></dt> 
<dd>The macro expands to the empty string, and is effectively ignored.</dd>
</dl> 
<dl> 
<dt><i>expanderName</i> <b>evalcmd</b> ?<i>newEvalCmd</i>?</dt> 
<dd>Returns the current evaluation command, which defaults to <b>uplevel #0</b>. If specified, <i>newEvalCmd</i> will be saved for future use and then returned; it must be a Tcl command expecting one additional argument: the macro to evaluate.</dd> 
<dt><i>expanderName</i> <b>expand</b> <i>string</i> ?<i>brackets</i>?</dt> 
<dd>Expands the input string, replacing embedded macros with their expanded values, and returns the expanded string. <p>Note that this method pushes a new (empty) context on the stack of contexts while it is running, and removes it on return.</p> <p>If <i>brackets</i> is given, it must be a list of two strings; the items will be used as the left and right macro expansion bracket sequences for this expansion only.</p> </dd> 
<dt><i>expanderName</i> <b>lb</b> ?<i>newbracket</i>?</dt> 
<dd>Returns the current value of the left macro expansion bracket; this is for use as or within a macro, when the bracket needs to be included in the output text. If <i>newbracket</i> is specified, it becomes the new bracket, and is returned.</dd> 
<dt><i>expanderName</i> <b>rb</b> ?<i>newbracket</i>?</dt> 
<dd>Returns the current value of the right macro expansion bracket; this is for use as or within a macro, when the bracket needs to be included in the output text. If <i>newbracket</i> is specified, it becomes the new bracket, and is returned.</dd> 
<dt><i>expanderName</i> <b>reset</b></dt> 
<dd>Resets all expander settings to their initial values. Unusual results are likely if this command is called from within a call to <b>expand</b>.</dd> 
<dt><i>expanderName</i> <b>setbrackets</b> <i>lbrack rbrack</i></dt> 
<dd>Sets the left and right macro expansion brackets. This command is for use as or within a macro, or to permanently change the bracket definitions. By default, the brackets are <b>[</b> and <b>]</b>, but any non-empty string can be used; for example, <b>&lt;</b> and <b>&gt;</b> or <b>(*</b> and <b>*)</b> or even <b>Hello,</b> and <b>World!</b>.</dd> 
<dt><i>expanderName</i> <b>textcmd</b> ?<i>newTextCmd</i>?</dt> 
<dd>Returns the current command for processing plain text, which defaults to the empty string, meaning <i>identity</i>. If specified, <i>newTextCmd</i> will be saved for future use and then returned; it must be a Tcl command expecting one additional argument: the text to process. The expander object will this command for all plain text it encounters, giving the user of the object the ability to process all plain text in some standard way before writing it to the output. The object expects that the command returns the processed plain text. <p><i>Note</i> that the combination of &quot;<b>textcmd</b> <i>plaintext</i>&quot; is run through the <i>evalcmd</i> for the actual evaluation. In other words, the <i>textcmd</i> is treated as a special macro implicitly surrounding all plain text in the template.</p> </dd> 
<dt><i>expanderName</i> <b>where</b></dt> 
<dd>Returns a three-element list containing the current character position, line, and column the expander is at in the processing of the current input string.</dd>
</dl> <h2>TUTORIAL</h2> <h3>BASICS</h3>
<p>To begin, create an expander object:</p>
 <pre>    % package require textutil::expander
    1.2
    % ::textutil::expander myexp
    ::myexp
    %
</pre> <p>The created <b>::myexp</b> object can be used to expand text strings containing embedded Tcl commands. By default, embedded commands are delimited by square brackets. Note that expander doesn't attempt to interpolate variables, since variables can be referenced by embedded commands:</p>
 <pre>    % set greeting &quot;Howdy&quot;
    Howdy
    % proc place {} {return &quot;World&quot;}
    % ::myexp expand {[set greeting], [place]!}
    Howdy, World!
    %
</pre> <h3>EMBEDDING MACROS</h3>
<p>An expander macro is simply a Tcl script embedded within a text string. Expander evaluates the script in the global context, and replaces it with its result string. For example,</p>
 <pre>    % set greetings {Howdy Hi &quot;What's up&quot;}
    Howdy Hi &quot;What's up&quot;
    % ::myexp expand {There are many ways to say &quot;Hello, World!&quot;:
    [set result {}
    foreach greeting $greetings {
	append result &quot;$greeting, World!\\n&quot;
    }
    set result]
    And that's just a small sample!}
    There are many ways to say &quot;Hello, World!&quot;:
    Howdy, World!
    Hi, World!
    What's up, World!
    And that's just a small sample!
    %
</pre> <h3>WRITING MACRO COMMANDS</h3>
<p>More typically, <i>macro commands</i> are used to create a markup language. A macro command is just a Tcl command that returns an output string. For example, expand can be used to implement a generic document markup language that can be retargeted to HTML or any other output format:</p>
 <pre>    % proc bold {} {return &quot;&lt;b&gt;&quot;}
    % proc /bold {} {return &quot;&lt;/b&gt;&quot;}
    % ::myexp expand {Some of this text is in [bold]boldface[/bold]}
    Some of this text is in &lt;b&gt;boldface&lt;/b&gt;
    %
</pre> <p>The above definitions of <b>bold</b> and <b>/bold</b> returns HTML, but such commands can be as complicated as needed; they could, for example, decide what to return based on the desired output format.</p> <h3>CHANGING THE EXPANSION BRACKETS</h3>
<p>By default, embedded macros are enclosed in square brackets, <b>[</b> and <b>]</b>. If square brackets need to be included in the output, the input can contain the <b>lb</b> and <b>rb</b> commands. Alternatively, or if square brackets are objectionable for some other reason, the macro expansion brackets can be changed to any pair of non-empty strings.</p>
<p>The <b>setbrackets</b> command changes the brackets permanently. For example, you can write pseudo-html by change them to <b>&lt;</b> and <b>&gt;</b>:</p>
 <pre>    % ::myexp setbrackets &lt; &gt;
    % ::myexp expand {&lt;bold&gt;This is boldface&lt;/bold&gt;}
    &lt;b&gt;This is boldface&lt;/b&gt;
</pre> <p>Alternatively, you can change the expansion brackets temporarily by passing the desired brackets to the <b>expand</b> command:</p>
 <pre>    % ::myexp setbrackets &quot;\\[&quot; &quot;\\]&quot;
    % ::myexp expand {&lt;bold&gt;This is boldface&lt;/bold&gt;} {&lt; &gt;}
    &lt;b&gt;This is boldface&lt;/b&gt;
    %
</pre> <h3>CUSTOMIZED MACRO EXPANSION</h3>
<p>By default, macros are evaluated using the Tcl <b>uplevel #0</b> command, so that the embedded code executes in the global context. The application can provide a different evaluation command using <b>evalcmd</b>; this allows the application to use a safe interpreter, for example, or even to evaluated something other than Tcl code. There is one caveat: to be recognized as valid, a macro must return 1 when passed to Tcl's &quot;info complete&quot; command.</p>
<p>For example, the following code &quot;evaluates&quot; each macro by returning the macro text itself.</p>
 <pre>    proc identity {macro} {return $macro}
    ::myexp evalcmd identity
</pre> <h3>USING THE CONTEXT STACK</h3>
<p>Often it's desirable to define a pair of macros which operate in some way on the plain text between them. Consider a set of macros for adding footnotes to a web page: one could have implement something like this:</p>
 <pre>    Dr. Pangloss, however, thinks that this is the best of all
    possible worlds.[footnote &quot;See Candide, by Voltaire&quot;]
</pre> <p>The <b>footnote</b> macro would, presumably, assign a number to this footnote and save the text to be formatted later on. However, this solution is ugly if the footnote text is long or should contain additional markup. Consider the following instead:</p>
 <pre>    Dr. Pangloss, however, thinks that this is the best of all
    possible worlds.[footnote]See [bookTitle &quot;Candide&quot;], by
    [authorsName &quot;Voltaire&quot;], for more information.[/footnote]
</pre> <p>Here the footnote text is contained between <b>footnote</b> and <b>/footnote</b> macros, continues onto a second line, and contains several macros of its own. This is both clearer and more flexible; however, with the features presented so far there's no easy way to do it. That's the purpose of the context stack.</p>
<p>All macro expansion takes place in a particular context. Here, the <b>footnote</b> macro pushes a new context onto the context stack. Then, all expanded text gets placed in that new context. <b>/footnote</b> retrieves it by popping the context. Here's a skeleton implementation of these two macros:</p>
 <pre>    proc footnote {} {
        ::myexp cpush footnote
    }
    proc /footnote {} {
        set footnoteText [::myexp cpop footnote]
        # Save the footnote text, and return an appropriate footnote
        # number and link.
    }
</pre> <p>The <b>cpush</b> command pushes a new context onto the stack; the argument is the context's name. It can be any string, but would typically be the name of the macro itself. Then, <b>cpop</b> verifies that the current context has the expected name, pops it off of the stack, and returns the accumulated text.</p>
<p>Expand provides several other tools related to the context stack. Suppose the first macro in a context pair takes arguments or computes values which the second macro in the pair needs. After calling <b>cpush</b>, the first macro can define one or more context variables; the second macro can retrieve their values any time before calling <b>cpop</b>. For example, suppose the document must specify the footnote number explicitly:</p>
 <pre>    proc footnote {footnoteNumber} {
        ::myexp cpush footnote
        ::myexp csave num $footnoteNumber
        # Return an appropriate link
    }
    proc /footnote {} {
        set footnoteNumber [::myexp cget num]
        set footnoteText [::myexp cpop footnote]
        # Save the footnote text and its footnoteNumber for future
        # output.
    }
</pre> <p>At times, it might be desirable to define macros that are valid only within a particular context pair; such macros should verify that they are only called within the correct context using either <b>cis</b> or <b>cname</b>.</p> <h2>HISTORY</h2>
<p><b>expander</b> was written by William H. Duquette; it is a repackaging of the central algorithm of the expand macro processing tool.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>[uri, http://www.wjduquette.com/expand, regexp, split, string</p> <h2>KEYWORDS</h2>
<p>string, template processing, text expansion</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) William H. Duquette, http://www.wjduquette.com/expand
</pre>
