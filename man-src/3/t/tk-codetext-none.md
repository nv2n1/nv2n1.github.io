---
title: "Tk::CodeText::None(3)"
name: "tk-codetext-none"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-none/"
description: "Tk::CodeText::None – a Plugin for No syntax highlighting"
---

<p>Tk::CodeText::None – a Plugin for No syntax highlighting</p> <h2>SYNOPSIS</h2>
<pre><code> require Tk::CodeText::None;
 my $hl = new Tk::CodeText::None;
 my @line = $hl-&gt;highlight($line);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText::None is some kind of a dummy plugin module. All methods to provide highlighting in a Tk::CodeText widget are there, ready to do nothing.</p>
<p>It only provides those methods, that Tk::CodeText is going to call upon.</p> <h2>METHODS</h2>
<dl> 
<dt><b>highlight</b>(<i>$string</i><i></i>);</dt> 
<dd>returns an empty list.</dd>
</dl>
<p>The description of the remaining methods is more a description of what they are supposed to do if you write your own plugin. These methods actually do as little as possible.</p>
<dl> 
<dt><b>rules</b>(<i>$txtwidget</i><i></i>,<i>\@rules</i>)</dt> 
<dd>sets and returns a reference to a list of tagnames and options. By default it is set to [ ].</dd> 
<dt><b>stateCompare</b>(\@state);</dt> 
<dd>Compares two lists, \@state and the stack. returns true if they match.</dd> 
<dt><b>stateGet</b></dt> 
<dd>Returns a list containing the entire stack.</dd> 
<dt><b>stateSet</b>(<i>@list</i><i></i>)</dt> 
<dd>Accepts <i>@list</i><i></i> as the current stack.</dd> 
<dt><b>syntax</b></dt> 
<dd>returns <b>None</b></dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown.</p>
