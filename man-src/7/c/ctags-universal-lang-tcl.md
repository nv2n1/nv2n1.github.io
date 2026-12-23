---
title: "ctags-universal-lang-tcl(7)"
name: "ctags-universal-lang-tcl"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-tcl/"
description: "ctags-lang-tcl – Random notes about tagging tcl source code with Universal Ctags"
---

<p>ctags-lang-tcl - Random notes about tagging tcl source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Tcl ...
ctags ... --language-force=Tcl ...
ctags ... --map-Tcl=+.tcl ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging tcl source code.</p> <h2>TAGGING language objects of OO Extensions</h2>
<p>TclOO parser and ITcl parser are subparsers running on the Tcl parser. As the names of parsers show, they are for tagging language objects of object oriented programming extensions for the Tcl language.</p>
<p>A pattern, &quot;namespace import oo&quot; in an input file activates the TclOO parser. A pattern, &quot;namespace import itcl&quot; in an input file activates the ITcl parser.</p>
<p>There are cases that one of the OO extensions is used though neither pattern are appeared in an input file.</p>
<p>Consider the following input files:</p>
<p>&quot;main.tcl&quot;</p> 
<pre>package require Itcl
namespace import itcl::*
source input.tcl
</pre>
<p>&quot;input.tcl&quot;</p> 
<pre>class MyClass {
        public method foo {} {
        }
}
</pre>
<p>The pattern for activating the ITcl parser is not appeared in &quot;input.tcl&quot; though &quot;class&quot; command is used. As a result, ctags cannot extract &quot;MyClass&quot;.</p>
<p>The parameters <i>TclOO.forceUse=true|[false]</i> and <i>ITcl.forceuse=true|[false]</i> for handling this situation. With the parameter, you can force ctags to activate one of the subparsers.</p>
<p>You can use the parameters like <b>--param-ITcl.forceuse=true</b> in a command-line.</p>
<p>Note that you can enable only one of ITcl parser or TclOO parser. Enabling both parsers with specifying the parameters can cause unexpected results.</p> <h2>SEE ALSO</h2>
<p>ctags(1)</p>
