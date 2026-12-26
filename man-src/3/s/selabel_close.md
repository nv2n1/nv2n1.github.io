---
title: "selabel_close(3)"
name: "selabel_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_close/"
description: "selabel_open, selabel_close – userspace SELinux labeling interface"
---

<p>selabel_open, selabel_close – userspace SELinux labeling interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
struct selabel_handle *selabel_open(unsigned int
    backend,
  
  const struct selinux_opt *options,
  
  unsigned nopt);
  
void selabel_close(struct selabel_handle
    *hnd);</code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_open</b>() is used to initialize a labeling handle to be used for lookup operations. The <i>backend</i> argument specifies which backend is to be opened; the list of current backends appears in <b>BACKENDS</b> below.</p>
<p>The <i>options</i> argument should be NULL or a pointer to an array of <b>selinux_opt</b> structures of length <i>nopt</i>:</p>
 <pre>struct selinux_opt {
	int	type;
	const char	*value;
};</pre> <p>The available option types are described in <b>GLOBAL OPTIONS</b> below as well as in the documentation for each individual backend. The return value on success is a non-NULL value for use in subsequent label operations.</p>
<p><b>selabel_close</b>() terminates use of a handle, freeing any internal resources associated with it. After this call has been made, the handle must not be used again.</p> <h2>GLOBAL OPTIONS</h2>
<p>Global options which may be passed to <b>selabel_open</b>() include the following:</p>
<dl> 
<dt><b>SELABEL_OPT_UNUSED</b></dt> 
<dd>The option with a type code of zero is a no-op. Thus an array of options may be initizalized to zero and any untouched elements will not cause an error.</dd> 
<dt><b>SELABEL_OPT_VALIDATE</b></dt> 
<dd>A non-null value for this option enables context validation. By default, <b><a href="/docs/linux/man/3-security_check_context/">security_check_context</a></b>(3) is used; a custom validation function can be provided via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3). Note that an invalid context may not be treated as an error unless it is actually encountered during a lookup operation.</dd> 
<dt><b>SELABEL_OPT_DIGEST</b></dt> 
<dd>A non-null value for this option enables the generation of an SHA1 digest of the spec files loaded as described in <b><a href="/docs/linux/man/3-selabel_digest/">selabel_digest</a></b>(3)</dd>
</dl> <h2>BACKENDS</h2>
<dl> 
<dt><b>SELABEL_CTX_FILE</b></dt> 
<dd>File contexts backend, described in <b><a href="/docs/linux/man/5-selabel_file/">selabel_file</a></b>(5).</dd> 
<dt><b>SELABEL_CTX_MEDIA</b></dt> 
<dd>Media contexts backend, described in <b><a href="/docs/linux/man/5-selabel_media/">selabel_media</a></b>(5).</dd> 
<dt><b>SELABEL_CTX_X</b></dt> 
<dd>X Windows contexts backend, described in <b><a href="/docs/linux/man/5-selabel_x/">selabel_x</a></b>(5).</dd> 
<dt><b>SELABEL_CTX_DB</b></dt> 
<dd>Database objects contexts backend, described in <b><a href="/docs/linux/man/5-selabel_db/">selabel_db</a></b>(5).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>A non-NULL handle value is returned on success. On error, NULL is returned and <i>errno</i> is set appropriately.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_lookup/">selabel_lookup</a></b>(3), <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
