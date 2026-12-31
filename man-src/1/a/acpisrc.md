---

title: "acpisrc(1)"
name: "acpisrc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpisrc/"
description: "acpisrc – ACPICA source code conversion utility"
---

<p>acpisrc – ACPICA source code conversion utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpisrc [-c|-l|-u][-d][-s][-v][-y]&lt;source-dir&gt;&lt;dest-dir&gt; &lt;aml-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpisrc</b> command. The option list is taken from the acpisrc interactive help.</p>
<p><b>acpisrc</b> converts the ACPICA into various forms for use with different operating systems. Source for ACPICA may be obtained from http://www.acpica.org/source/.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Generate cleaned version of the source</dd> 
<dt><b>-h</b></dt> 
<dd>Insert dual-license header into all module</dd> 
<dt><b>-l</b></dt> 
<dd>Generate Linux version of the source</dd> 
<dt><b>-u</b></dt> 
<dd>Generate custom source translation</dd> 
<dt><b>-d</b></dt> 
<dd>Leave debug statements in code</dd> 
<dt><b>-s</b></dt> 
<dd>Generate source statistics only</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-y</b></dt> 
<dd>Suppress file overwrite prompts  </dd>
</dl> <h2>AUTHOR</h2>
<p>acpisrc was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
