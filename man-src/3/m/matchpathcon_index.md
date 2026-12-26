---

title: "matchpathcon_index(3)"
name: "matchpathcon_index"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matchpathcon_index/"
description: "matchpathcon, matchpathcon_index – get the default SELinux security context for the specified path from the file contexts configuration"
---

<p>matchpathcon, matchpathcon_index – get the default SELinux security context for the specified path from the file contexts configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int matchpathcon_init(const char *path);
int matchpathcon_init_prefix(const char *path,
    const char *prefix);
int matchpathcon_fini(void);
int matchpathcon(const char *path, mode_t
    mode, char **con);
int matchpathcon_index(const char *name, mode_t
    mode, char **con);</code></pre><h2>DESCRIPTION</h2>
<p>This family of functions is deprecated. For new code, please use <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) with the <b>SELABEL_CTX_FILE</b> backend in place of <b>matchpathcon_init</b>(), use <b><a href="/docs/linux/man/3-selabel_close/">selabel_close</a></b>(3) in place of <b>matchpathcon_fini</b>(), and use <b><a href="/docs/linux/man/3-selabel_lookup/">selabel_lookup</a></b>(3) in place of <b>matchpathcon</b>().</p>
<p>The remaining description below is for the legacy interface.</p>
<p><b>matchpathcon_init</b>() loads the file contexts configuration specified by <i>path</i> into memory for use by subsequent <b>matchpathcon</b>() calls. If <i>path</i> is NULL, then the active file contexts configuration is loaded by default, i.e., the path returned by <b><a href="/docs/linux/man/3-selinux_file_context_path/">selinux_file_context_path</a></b>(3). Unless the <b>MATCHPATHCON_BASEONLY</b> flag has been set via <b><a href="/docs/linux/man/3-set_matchpathcon_flags/">set_matchpathcon_flags</a></b>(3), files with the same path prefix but a <b>.homedirs</b> and <b>.local</b> suffix are also looked up and loaded if present. These files provide dynamically generated entries for user home directories and for local customizations.</p>
<p><b>matchpathcon_init_prefix</b>() is the same as <b>matchpathcon_init</b>() but only loads entries with regular expressions whose first pathname component is a prefix of <i>prefix</i>, e.g., pass &quot;/dev&quot; if you only intend to call <b>matchpathcon</b>() with pathnames beginning with /dev. However, this optimization is no longer necessary due to the use of <i>file_contexts.bin</i> files with precompiled regular expressions, so use of this interface is deprecated.</p>
<p><b>matchpathcon_fini</b>() frees the memory allocated by a prior call to <b>matchpathcon_init</b>(). This function can be used to free and reset the internal state between multiple <b>matchpathcon_init</b>() calls, or to free memory when finished using <b>matchpathcon</b>().</p>
<p><b>matchpathcon</b>() matches the specified <i>pathname</i>, after transformation via <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3) excepting any final symbolic link component if S_IFLNK was specified as the <i>mode</i>, and <i>mode</i> against the <i>file contexts</i> configuration and sets the security context <i>con</i> to refer to the resulting context. The caller must free the returned security context <i>con</i> using <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3) when finished using it. <i>mode</i> can be 0 to disable mode matching, but should be provided whenever possible, as it may affect the matching. Only the file format bits (i.e., the file type) of the <i>mode</i> are used. If <b>matchpathcon_init</b>() has not already been called, then this function will call it upon its first invocation with a NULL <i>path</i>, defaulting to the active file contexts configuration.</p>
<p><b>matchpathcon_index</b>() is the same as <b>matchpathcon</b>() but returns a specification index that can later be used in a <b><a href="/docs/linux/man/3-matchpathcon_filespec_add/">matchpathcon_filespec_add</a></b>(3) call.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-set_matchpathcon_flags/">set_matchpathcon_flags</a></b>(3), <b><a href="/docs/linux/man/3-set_matchpathcon_invalidcon/">set_matchpathcon_invalidcon</a></b>(3), <b><a href="/docs/linux/man/3-set_matchpathcon_printf/">set_matchpathcon_printf</a></b>(3), <b><a href="/docs/linux/man/3-matchpathcon_filespec_add/">matchpathcon_filespec_add</a></b>(3), <b><a href="/docs/linux/man/3-matchpathcon_checkmatches/">matchpathcon_checkmatches</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-setfilecon/">setfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
