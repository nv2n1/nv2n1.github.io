---
title: "gd_dirfile_standards(3)"
name: "gd_dirfile_standards"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_dirfile_standards/"
description: "gd_dirfile_standards – change or report the current Dirfile Standards Version for a DirFile"
---

<p>gd_dirfile_standards – change or report the current Dirfile Standards Version for a DirFile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_dirfile_standards(DIRFILE *dirfile, int version);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_dirfile_standards</b>() function sets the current Standards Version for the open dirfile <i>dirfile</i> to the value specified by <i>version</i>, determining the syntax used to write metadata to disk for <i>dirfile</i>.</p>
<p>The Standards Version of the loaded dirfile also affects the operation of functions which add fields, such as <b><a href="/docs/linux/man/3-dirfile_add/">dirfile_add</a></b>(3) or <b><a href="/docs/linux/man/3-dirfile_add_spec/">dirfile_add_spec</a></b>(3); and functions which modify field metadata, such as <b><a href="/docs/linux/man/3-dirfile_alter_entry/">dirfile_alter_entry</a></b>(3) or <b><a href="/docs/linux/man/3-dirfile_alter_spec/">dirfile_alter_spec</a></b>(3). For specific behaviour see the manual page of the appropriate function.</p>
<p>The <i>version</i> parameter should be between zero and the value of the symbol <b>GD_DIRFILE_STANDARDS_VERSION</b>, which is the newest Standards Version understood by GetData, inclusive, or else one of the following special symbols:</p>
<dl> 
<dt><b>GD_VERSION_EARLIEST</b></dt> 
<dd>Specifies the current Standards Version should be set to the earliest version that supports all the features of the loaded <i>dirfile</i>;</dd> 
<dt><b>GD_VERSION_CURRENT</b></dt> 
<dd>Specifies that the current Standards Version should not be changed. In this case, this function simply reports the current Standards Version;</dd> 
<dt><b>GD_VERSION_LATEST</b></dt> 
<dd>Specifies the current Standards Version should be set to the latest version that supports all the features of the loaded <i>dirfile</i>; <p>If the loaded dirfile does not conform to the specified <i>version</i>, this function fails, and the current Standards Version is unchanged. If the loaded dirfile conforms to no known Standards Version, this function will fail regardless of the value of <i>version</i> (even if <b>GD_VERSION_CURRENT</b> is used).</p> <p>The caller should not assume that the loaded dirfile conforms to every Standards Version between the values reported by <b>GD_VERSION_EARLIEST</b> and <b>GD_VERSION_LATEST</b>.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gd_dirfile_standards</b>() returns the current Standards Version of the loaded dirfile, after possibly having been updated by the call. This will be a non-negative integer between zero and <b>GD_DIRFILE_STANDARDS_VERSION</b> inclusive. On error, a negative-valued error code is returned, and the current Standards Version is not changed. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ARGUMENT</b></dt> 
<dd>The loaded dirfile did not conform to the specified version. Or the dirfile conforms to no known Standards Version.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>This function only changes the current Standards Version of the loaded dirfile. It does not update the any format specification fragments on disk to conform to the specified Standards Version. To do that, use <b>gd_metaflush</b>(3) or <b>gd_rewrite_fragment</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>gd_dirfile_standards</b>() appeared in GetData-0.7.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_metaflush</b>(3), <b>gd_rewrite_fragment</b>(3)</p>
