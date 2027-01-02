---
title: "degob(6)"
name: "degob"
section: "6"
letter: "d"
url: "/docs/linux/man/6-degob/"
description: "degob – Coktel Vision TOT script decompiler"
---

<p>degob – Coktel Vision TOT script decompiler</p> <h2>SYNOPSIS</h2>
<pre><code>degob &lt;version&gt; &lt;file.tot&gt; [-o &lt;offset&gt;] [&lt;file.ext&gt;] [&lt;commun.ext&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>degob</b> decompiles TOT scripts for Coktel Vision games.</p>
<p><i>version</i> is one of the following:</p>
<dl> 
<dt><b>Gob1</b></dt> 
<dd>Goblins 1</dd> 
<dt><b>Gob2</b></dt> 
<dd>Gobliins 2</dd> 
<dt><b>Gob3</b></dt> 
<dd>Gobliiins 3</dd> 
<dt><b>Ween</b></dt> 
<dd>Ween: The Prophecy</dd> 
<dt><b>Bargon</b></dt> 
<dd>Bargon Attack</dd> 
<dt><b>Fascin</b></dt> 
<dd>Fascination</dd> 
<dt><b>Lost</b></dt> 
<dd>Lost in Time</dd> 
<dt><b>Woodruff</b></dt> 
<dd>The Bizarre Adventures of Woodruff and the Schnibble</dd> 
<dt><b>Dynasty</b></dt> 
<dd>The Last Dynasty</dd> 
<dt><b>Urban</b></dt> 
<dd>Urban Runner</dd> 
<dt><b>Geisha</b></dt> 
<dd>Geisha</dd> 
<dt><b>LittleRed</b></dt> 
<dd>Once Upon a Time: Little Red Riding Hood</dd>
</dl>
<p>If the script file calls <b>loadMult()</b>, the associated <i>file.ext</i> must be supplied on the command line. Some scripts also require a <i>commun.ext</i>. <b>degob</b> will indicate which of these is required, if necessary.</p>
<p>The disassembled script is written to the standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> &lt;<b><i>offset</i></b></dt> 
<dd>starts the disassembly at the given offset<i>.</i></dd>
</dl> <h2>AUTHORS</h2>
<p>This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>scummvm-tools</b> version 2.0.</p>
