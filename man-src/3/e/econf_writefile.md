---
title: "econf_writeFile(3)"
name: "econf_writefile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_writefile/"
description: "econf_writeFile – write configuration to file"
---

<p>econf_writeFile – write configuration to file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_writeFile(econf_file *key_file, const char *save_dir, const char *file_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>econf_writeFile</b>() function writes the configuration information stored in the <i>key_file</i> object to the disk.</p>

<p>The file is saved in the directory specified by <i>save_dir</i> with the name specified by <i>file_name</i>. If the directory or file permissions do not allow writing, the function will fail.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>ECONF_SUCCESS</b> shall be returned.</p>

<p>Otherwise, an error number of type <b>econf_err</b> shall be returned to indicate the error.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> The value specified by <i>key_file</i> is NULL.</p> <p><b>ECONF_NOFILE</b></p>
<p><br/> Configuration file not found.</p> <p><b>ECONF_NOMEM</b></p>
<p><br/> Out of memory.</p> <p><b>ECONF_WRITEERROR</b></p>
<p><br/> Error creating or writing to a file.</p>  <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readFile</b>(3), <b>econf_newIniFile</b>(3), <b>econf_free</b>(3), <b>econf_errString</b>(3).</p>
