---
title: "Tk::CodeText::Perl(3)"
name: "tk-codetext-perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-perl/"
description: "Tk::CodeText::Perl – a Plugin for Perl syntax highlighting"
---

<p>Tk::CodeText::Perl – a Plugin for Perl syntax highlighting</p> <h2>SYNOPSIS</h2>
<pre><code>Tk::CodeText::Perl inherits Syntax::Highlight::Perl;</code></pre><p>For its limitations see also there. This module provides extra methods to provide syntax highlighting for the Perl programming language.</p><h2>METHODS</h2>
<dl> 
<dt><b>highlight</b>(<i>$string</i><i></i>);</dt> 
<dd>returns a list of string snippets and tags that can be inserted in a Tk::Text like widget instantly.</dd> 
<dt><b>rules</b>(<i>$txtwidget</i><i></i>,<i>\@list</i>)</dt> 
<dd>sets and returns a reference to a list of tagnames and options. By default it is set to:  <pre> [
    ['Comment_Normal', -foreground =&gt; 'lightblue'],
    ['Comment_Pod', -foreground =&gt; 'lightblue'],
    ['Directive', -foreground =&gt; 'black'],
    ['Label', -foreground =&gt; 'black'],
    ['Quote', -foreground =&gt; 'red'],
    ['String', -foreground =&gt; 'red'],
    ['Variable_Scalar', -foreground =&gt; 'blue'],
    ['Variable_Array', -foreground =&gt; 'blue'],
    ['Variable_Hash', -foreground =&gt; 'blue'],
    ['Subroutine', -foreground =&gt; 'orange'],
    ['Character', -foreground =&gt; 'magenta'],
    ['Keyword', -foreground =&gt; 'darkgreen'],
    ['Builtin_Operator', -foreground =&gt; 'darkgreen'],
    ['Operator', -foreground =&gt; 'brown'],
    ['Number', -foreground =&gt; 'darkblue'],
 ]
    </pre> </dd> 
<dt><b>rulesConfigure</b>(<i>$txtwidget</i><i></i>,<i>\@list</i>)</dt> 
<dd>Used internally. Don't call it yourself.</dd> 
<dt><b>rulesDelete</b>(<i>$txtwidget</i><i></i>,<i>\@list</i>)</dt> 
 
<dt><b>stateCompare</b>(\@state);</dt> 
<dd>Compares @state to the current state of the formatter. returns true when equal.</dd> 
<dt><b>stateGet</b></dt> 
<dd>Returns a list of the current state of the formatter. Called by the highlighting routines in Tk::CodeText.</dd> 
<dt><b>stateSet</b>(<i>@list</i><i></i>)</dt> 
<dd>Sets the state of the formatter. Called by the highlighting routines in Tk::CodeText.</dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Propably plenty</p>
