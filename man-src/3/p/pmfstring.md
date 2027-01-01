---
title: "pmfstring(3)"
name: "pmfstring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmfstring/"
description: "pmfstring – safe string scanning"
---

<p><b>pmfstring</b> - safe string scanning</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>ssize_t pmfstring(FILE *<i>f</i>, char **<i>str</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmfstring</b> is a safe string scanning routine with semantics similar to <b><a href="/docs/linux/man/3-fscanf/">fscanf</a></b>(3) with the <b>%s</b> format specifier. It scans the input stream from <i>f</i> skipping initial whitespace characters, then accumulating all the subsequent non-whitespace characters.</p>
<p>The main difference is that <b>pmfstring</b> allocates the result buffer <i>str</i> using the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) family and ensures that <i>str</i> is (a) large enough and (b) null-byte terminated.</p>
<p>Additionally <b>pmfstring</b> does not consider \n to be a whitespace character in the initial scan (before filling <i>str</i>) and so will not scan past the end of the current line, which is different to <b><a href="/docs/linux/man/3-fscanf/">fscanf</a></b>(3) and better aligned with the PCP use cases.</p>
<p>The caller is responsible for maintaining a reference to <i>str</i> or calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the associated storage.</p>
<p>On success, <b>pmfstring</b> returns the length of <i>str</i> (the same length as <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3) would return) that is guaranteed to be not less than 1.</p>
<p>Failure is indicated by one of the following, and <i>str</i> is not assigned a value:</p>
<dl> 
<dt> •</dt> 
<dd>0 to indicate no non-whitespace characters were found before the end of the current line from the stream <i>f</i></dd> 
<dt> •</dt> 
<dd>-1 ( aka <b>EOF</b>) to indicate end of file on the stream <i>f</i></dd> 
<dt> •</dt> 
<dd>-2 to indicate some more serious failure, probably in the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) routines; refer to <i>errno</i> for more information</dd>
</dl> <h2>COMPATIBILITY</h2>
<p><b>pmfstring</b> has similar semantics to the <b>%ms</b> format specifier in some versions of <b><a href="/docs/linux/man/3-fscanf/">fscanf</a></b>(3) and the C99 <b>fscanf_s</b>(3) routine - unfortunately neither of these is portable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-fscanf/">fscanf</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3).</p>
