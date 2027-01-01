---
title: "genidl(1)"
name: "genidl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genidl/"
description: "genidl – Windows typelib information extractor"
---

<p>genidl – Windows typelib information extractor</p> <h2>SYNOPSIS</h2>
<pre><code>genidl [options] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>genidl</b> dumps IDL information found in typelib data present in 32- and 64-bit Windows executables and TLB files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Briefly describe the syntax and options.</dd> 
<dt><b>-b</b> &lt;<b><i>arg</i></b>&gt;, <b>--basedumpname=</b>&lt;<b><i>arg</i></b>&gt;</dt> 
<dd>Use <i>arg</i> as prefix of generated .idl files.</dd> 
<dt><b>-H</b>, <b>--header</b></dt> 
<dd>Generate a header.</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>Dump additional debugging information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show additional status information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gendef</b>(1)</p> <h2>AUTHORS</h2>
<p><b>genidl</b> was written by Kai Tietz and Jonathan Yong of the MinGW-w64 project.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
