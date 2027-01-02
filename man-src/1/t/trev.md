---
title: "trev(1)"
name: "trev"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trev/"
description: "trev – opening trace files (part of staden package)"
---

<p>trev – opening trace files (part of staden package)</p> <h2>SYNOPSIS</h2>
<pre><code>trev [-{ABI,ALF,EXP,SCF,PLN,Any}] [-edits value] [-editscf] [-xmag value] [-ymag value] [-restrict] [tracefilename ...]</code></pre><h2>DESCRIPTION</h2>
<p>Trace files can be opened either on the command line or from within Trev. In both cases it is possible to open several traces at once. In this case trev will add Next File, Previous File and Goto File buttons to allow quick navigation between traces. On the command line, this is simply done by specifying several files. With the &quot;Open&quot; dialogue from within trev multiple files may be selected by dragging with the left mouse button or using shift+left button and control+left button to extend regions or to toggle loading of individual files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-abi</b>/-alf/-ctf</dt> 
<dd>Specify input format (def. any)</dd> 
<dt><b>-exp</b>/-pln/-ztr/-any</dt> 
<dd>... &quot; ...</dd> 
<dt><b>-write_scf</b></dt> 
<dd>Allow writing back to SCF, ZTR, CTF</dd> 
<dt><b>-editscf</b></dt> 
<dd>Synonym for <b>-write_scf</b></dd> 
<dt><b>-xmag</b> scale</dt> 
<dd>X magnification (def. 150)</dd> 
<dt><b>-ymag</b> scale</dt> 
<dd>Y magnification (def. 10)</dd> 
<dt><b>-trace_scale</b></dt> 
<dd>Set max-trace-value (def. 0 =&gt; auto)</dd> 
<dt><b>-fofn</b> fn</dt> 
<dd>Load files from &quot;fn&quot;</dd> 
<dt><b>-pregap_mode</b></dt> 
<dd>Used from old pregap</dd> 
<dt><b>-restrict</b></dt> 
<dd>Used from pregap4</dd> 
<dt><b>--</b></dt> 
<dd>Force end of argument list</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://staden.sourceforge.net/manual/trev_unix_2.html</p>
