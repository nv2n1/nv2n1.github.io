---
title: "paargs(1)"
name: "paargs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paargs/"
description: "paargs – wrapper for paexec similar to xargs"
---

<p>paargs – wrapper for paexec similar to xargs</p> <h2>SYNOPSIS</h2>
<pre><code>paargs [OPTIONS] &lt;command&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>paargs</b> is a simple wrapper over <b>paexec</b> that simplifies use of <b>paexec</b>'s capalities. The use of <b>paargs</b> is actually very similar to <b>xargs</b>. <b>paargs</b> runs <b>paexec</b> with the following options enabled by default:</p>
<ul> <li><i>-C</i> -- for specifying <i>command</i> as free arguments,</li> <li><i>-x</i> -- for being <b>xargs</b>-like,</li> <li><i>-l</i> -- 0-based task number is included to the output of <b>paargs</b>, this allows one to reorder the sliced output,</li> <li><i>-e</i> -- for the same purposes as <i>-l</i>,</li> <li><i>-g</i> -- this flag allows analysis of <i>command</i>'s exit status,</li> <li><i>-md=</i> -- disables task delimiter for <i>-g</i> mode enabled by default, as a result the whole line given on input is considered as a task.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this help.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version.</dd> 
<dt><b>-P</b> <i>nodes</i></dt> 
<dd>Same as <i>-n</i> in <b>paexec</b>.</dd> 
<dt><b>-t</b> <i>transport</i></dt> 
<dd>Passed directly to <b>paexec</b>.</dd> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>Command with its arguments. By default, free arguments are used for setting command and its arguments.</dd> 
<dt><b>-I</b> <i>replstr</i></dt> 
<dd>Execute command for each task, replacing one or more occurrences of <i>replstr</i> with the entire task.</dd> 
<dt><b>-X</b></dt> 
<dd>Passed directly to <b>paexec</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Flushes stdout after receiving an end-of-task line.</dd> 
<dt><b>-0</b></dt> 
<dd>Passed directly to <b>paexec</b>.</dd> 
<dt><b>-Z</b> <i>timeout</i></dt> 
<dd>Passed directly to <b>paexec</b>.</dd> 
<dt><b>-z</b></dt> 
<dd>Passed directly to <b>paexec</b>.</dd> 
<dt><b>-m</b> <i>arg</i></dt> 
<dd>Passed directly to <b>paexec</b>.</dd>
</dl> <h2>BUGS/FEEDBACK</h2>
<p>Please send any comments, questions, bug reports etc. to me by e-mail or (even better) register them at sourceforge project home. Feature requests are also welcomed.</p> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/paexec&gt;</p> <h2>SEE ALSO <b>paexec</b>(1)</h2>
