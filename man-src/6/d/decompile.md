---
title: "decompile(6)"
name: "decompile"
section: "6"
letter: "d"
url: "/docs/linux/man/6-decompile/"
description: "decompile – Engine script decompiler"
---

<p>decompile – Engine script decompiler</p> <h2>SYNOPSIS</h2>
<pre><code>decompile -h
decompile -l
decompile -h -e &lt;engine&gt;
decompile [-e &lt;engine&gt;] [-d &lt;file&gt;] [-g &lt;file&gt;] [-D] [-G] [-u] [-v &lt;variant&gt;] [-s] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>decompile</b> decompiles scripts for a number of game engines.</p>
<p><b>decompile -h</b> or <b>decompile --help</b> displays a short help summary.</p>
<p><b>decompile -l</b> or <b>decompile --list</b> lists the supported game engines.</p>
<p><b>decompile -h -e</b> or <b>decompile --help --engine</b> &lt;<i>engine</i>&gt; lists the variants available for the given <i>engine</i>.</p>
<p>Other forms of the command decompile the given <i>file</i>, using the game engine specified using the <b>-e</b> or <b>--engine</b> option:</p>
<dl> 
<dt><b>groovie</b></dt> 
<dd>Groovie, as used by The 7th Guest and The 11th Hour;</dd> 
<dt><b>kyra2</b></dt> 
<dd>Legend of Kyrandia: Hand of Fate;</dd> 
<dt><b>scummv6</b></dt> 
<dd>SCUMM v6.</dd>
</dl>
<p>Variants are specified using the <b>-v</b> or <b>--variant</b> option:</p>
<dl> 
<dt><b>t7g</b></dt> 
<dd>The 7th Guest (for the <b>groovie</b> engine);</dd> 
<dt><b>v2</b></dt> 
<dd>version 2, from The 11th Hour onwards (for the <b>groovie</b> engine);</dd> 
<dt><b>kyra2</b></dt> 
<dd>Legend of Kyrandia: Hand of Fate, floppy-disk version;</dd> 
<dt><b>kyra2-talkie</b></dt> 
<dd>Legend of Kyrandia: Hand of Fate, CD-ROM (talkie) version.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--dump-disassembly</b> &lt;<b><i>file</i></b>&gt;</dt> 
<dd>dumps the disassembly to the given <i>file</i> (standard out if <i>file</i> is omitted).</dd> 
<dt><b>-g</b>, <b>--dump-graph</b> &lt;<b><i>file</i></b>&gt;</dt> 
<dd>dumps the control flow graph, in <b>dot</b>(<b>1</b>) format, to the given <i>file</i> (standard out if <i>file</i> is omitted).</dd> 
<dt><b>-D</b>, <b>--only-disassembly</b></dt> 
<dd>stops after disassembly; implies <b>-d</b>.</dd> 
<dt><b>-G</b>, <b>--only-graph</b></dt> 
<dd>stops after generating the control flow graph; implies <b>-g</b>.</dd> 
<dt><b>-u</b>, <b>--show-unreachable</b></dt> 
<dd>show the address and contents of unreachable groups in the script.</dd> 
<dt><b>-s</b>, <b>--no-stack-effect</b></dt> 
<dd>leaves out the stack effect when printing raw instructions.</dd>
</dl>
<p>Note that <b>-d</b> or <b>-g</b> without arguments <b>must not</b> be specified immediately before the input file.</p> <h2>AUTHORS</h2>
<p>This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>scummvm-tools</b> version 2.0.</p>
