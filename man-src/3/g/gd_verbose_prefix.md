---
title: "gd_verbose_prefix(3)"
name: "gd_verbose_prefix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_verbose_prefix/"
description: "gd_verbose_prefix – set the prefix on error messages printed by GetData"
---

<p>gd_verbose_prefix – set the prefix on error messages printed by GetData</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_verbose_prefix(DIRFILE *dirfile, const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_verbose_prefix</b>() sets the prefix printed before error messages output by the GetData library for the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>. If <i>prefix</i> is NULL, the current prefix (if any) is deleted and no new prefix is saved.</p>
<p>GetData only prints error messages for a given Dirfile if opened along with the <b>GD_VERBOSE</b> flag, or if the flag has been subsequently set on the dirfile using <b>gd_flags</b>(3). If this flag is not set, this function still updates the prefix, but GetData does not use it.</p>
<p>If <b>GD_VERBOSE</b> is set, when the library encounters an error, it prints the supplied prefix (if any), followed immediately by the error message (which is the message returned by <b>gd_error_string</b>(3)), followed by a newline. All output goes to the caller's standard error (<b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3)).</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_verbose_prefix</b>() returns zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_verbose_prefix</b>() function appared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_flags</b>(3), <b>gd_open</b>(3), <b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
