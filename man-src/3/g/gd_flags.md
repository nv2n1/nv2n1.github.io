---
title: "gd_flags(3)"
name: "gd_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_flags/"
description: "gd_flags – alter GetData operational flags"
---

<p>gd_flags – alter GetData operational flags</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned long gd_flags(DIRFILE *dirfile, unsigned long set, unsigned long reset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_flags</b>() function modifies the operational flags of the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>, and returns the new value of the flags register.</p>
<p>The flags which may be queried or modified with this interface are a subset of the open flags (see <b>gd_cbopen</b>(3)). These are:</p>
<dl> 
<dt><b>GD_PRETTY_PRINT</b></dt> 
<dd>When dirfile metadata are flushed to disk (either explicitly via <b>gd_metaflush</b>(3), <b>gd_rewrite_fragment</b>(3), or <b>gd_flush</b>(3) or implicitly by closing the dirfile), an attempt will be made to create a nicer looking format specification (from a human-readable standpoint). What this explicitly means is not part of the API, and any particular behaviour should not be relied on. If the dirfile has been opened read-only, this flag is ignored.</dd> 
<dt><b>GD_VERBOSE</b></dt> 
<dd>Specifies that whenever an error is triggered by the library when working on this dirfile, the corresponding error string, which can be retrieved by calling <b>gd_error_string</b>(3), should be written on the caller's standard error stream (<b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3)) by GetData. The error string may be prefixed by a string specified by the caller; see <b>gd_verbose_prefix</b>(3). Without this flag, GetData writes nothing to standard error. (GetData never writes to standard output.)</dd>
</dl>
<p>Flags which appear only in <i>set</i> will be turned on (enabled); flags which appear only in <i>reset</i> will be turned off (disabled); flags which appear in both <i>set</i> and <i>reset</i> will be toggled. Flags which appear in neither of these are left unchanged. Accordingly, to simply query the current flags, both <i>set</i> and <i>reset</i> should be zero, and to explicitly specify all the flags, ignoring their old values, the new flags register should be given in <i>set</i>, and it's bitwise complement in <i>reset</i>.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>gd_flags</b>() function returns a bitwise or'd collection those of the above flags which are enabled after performing the modifications specified (if any). This function does not fail.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_flags</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_verbose_prefix</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
