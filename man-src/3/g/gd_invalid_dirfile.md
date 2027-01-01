---
title: "gd_invalid_dirfile(3)"
name: "gd_invalid_dirfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_invalid_dirfile/"
description: "gd_invalid_dirfile – obtain an pointer to an invalid DIRFILE object"
---

<p>gd_invalid_dirfile – obtain an pointer to an invalid DIRFILE object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
DIRFILE* gd_invalid_dirfile(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_invalid_dirfile</b>() returns a pointer to a newly allocated, invalid DIRFILE object. Like any other DIRFILE object, the invalid DIRFILE object should be de-allocated by calling <b>gd_close</b>(3) or <b>gd_discard</b>(3) when it is no longer needed.</p>
<p>The DIRFILE object returned may be passed to any other GetData function which requires one, but doing so will inevitably result in that function failing with the <b>GD_BAD_DIRFILE</b> error.</p>
<p>A similar effect can be achieved by making an invalid <b>gd_open</b>(3) call, such as:</p>
<dl> 
 
<dd><b>gd_open(</b>&quot;&quot;<b>, </b>0<b>);</b></dd>
</dl>
<p>which also returns a pointer to an invalid DIRFILE object. The difference is that an invalid DIRFILE created in this way has a non-zero error code (obtainable with <b>gd_error</b>(3)), while the dirfile error of the invalid DIRFILE returned by <b>gd_invalid_dirfile</b>(3) is zero (indicating success).</p>
 <h2>RETURN VALUE</h2>
<p>This function always returns a pointer to a newly allocated, invalid DIRFILE object, except when it is unable to allocate memory for the DIRFILE, in which case it returns NULL.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_invalid_dirfile</b>() function appeared in GetData-0.7.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_close</b>(3), <b>gd_discard</b>(3), <b>gd_error</b>(3), <b>gd_open</b>(3)</p>
