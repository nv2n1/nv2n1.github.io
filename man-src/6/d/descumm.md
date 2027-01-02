---
title: "descumm(6)"
name: "descumm"
section: "6"
letter: "d"
url: "/docs/linux/man/6-descumm/"
description: "descumm – SCUMM script disassembler"
---

<p>descumm – SCUMM script disassembler</p> <h2>SYNOPSIS</h2>
<pre><code>descumm -0|-1|-2|-3|-n|-z|-4|-5|-6|-7|-8|-g&lt;NNN&gt; [-u] [-o] [-i] [-e] [-f] [-w] [-b] [-c] [-x] [-h] &lt;script&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>descumm</b> disassembles SCUMM scripts.</p>
<p>The first argument determines the version:</p>
<dl> 
<dt><b>-0</b></dt> 
<dd>selects version 0 (Commodore 64)</dd> 
<dt><b>-1</b>|<b>-2</b>|<b>-3</b></dt> 
<dd>selects version 1, 2, or 3 respectively, with no header</dd> 
<dt><b>-n</b></dt> 
<dd>selects version 3, with Indy 3-specific hacks</dd> 
<dt><b>-z</b></dt> 
<dd>selects version 3, with Zak-specific hacks</dd> 
<dt><b>-4</b>|<b>-5</b>|<b>-6</b>|<b>-7</b>|<b>-8</b></dt> 
<dd>selects version 4 through 8 respectively</dd> 
<dt><b>-g</b>&lt;<b><i>NNN</i></b>&gt;</dt> 
<dd>selects Humongous Entertainment version <i>NNN</i> (always with three digits)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>the script is unblocked (has no headers); this is set by default for versions 0 through 3</dd> 
<dt><b>-o</b></dt> 
<dd>always show offsets</dd> 
<dt><b>-i</b></dt> 
<dd>don't output ifs</dd> 
<dt><b>-e</b></dt> 
<dd>don't output else</dd> 
<dt><b>-f</b></dt> 
<dd>don't output else-if</dd> 
<dt><b>-w</b></dt> 
<dd>don't output while</dd> 
<dt><b>-b</b></dt> 
<dd>don't output breaks</dd> 
<dt><b>-c</b></dt> 
<dd>don't show opcodes</dd> 
<dt><b>-x</b></dt> 
<dd>don't show offsets</dd> 
<dt><b>-h</b></dt> 
<dd>halt on error</dd>
</dl> <h2>AUTHORS</h2>
<p>This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>scummvm-tools</b> version 2.0.</p>
