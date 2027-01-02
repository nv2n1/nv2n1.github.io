---
title: "econf_getPath(3)"
name: "econf_getpath"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_getpath/"
description: "econf_getPath – evaluate path name of the configuration file"
---

<p>econf_getPath – evaluate path name of the configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
char *econf_getPath(econf_file *kf);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_getPath</b>() function returns the absolute path name of the configuration file associated with the <i>kf</i> object.</p>

<p>This is useful when the <i>kf</i> object was created via functions that read from disk, such as <b>econf_readFile</b>(), to identify the origin of the configuration data.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>econf_getPath</b>() returns a pointer to a null-terminated string containing the absolute path of the file.</p>

<p>If <i>kf</i> is NULL, or if the <i>kf</i> object represents already merged data (for example, result of <b>econf_readConfig</b>() or <b>econf_mergeFiles</b>()), the function returns an empty string,</p>
 <h2>ERRORS</h2>
<p>As this function returns a string pointer, it does not return <b>econf_err</b> codes. However, it may return an empty string if the input is invalid or no path is associated.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_readFile</b>(3), <b>econf_readConfig</b>(3), <b>libeconf</b>(3)</p>
