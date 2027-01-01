---
title: "af_establish(3)"
name: "af_establish"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_establish/"
description: "af_crkey, af_open, af_close, af_rm, af_establish, af_restore – AtFS file system operations"
---

<p>af_crkey, af_open, af_close, af_rm, af_establish, af_restore – AtFS file system operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;atfs.h&gt;
int af_crkey (char *syspath, char *name, char *type, Af_key *aso)
FILE *af_open (Af_key *aso, char *mode)
int af_close (FILE *stream)
int af_rm (Af_key *aso)
int af_establish (Af_key *aso, char *filename)
int af_restore (Af_key *aso, Af_key *restoredAso)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_crkey</i> creates an object key for a regular UNIX file identified by name, type and system path. <i>syspath</i> is an either absolute or relative directory name. An empty syspath refers to the current directory. By convention, AtFS interprets the filename suffix of a UNIX file as <i>type</i> and the filename without suffix as <i>name</i> attribute. To give an example, the path name</p>
 <pre><b>/usr/andy/foo.c</b> is split up in <b>/usr/andy</b> (syspath) <b>foo</b> (name) <b>c</b> (type)</pre> <p>A period as first character in the filename is always considered as part of the name. Hence <b>.cshrc</b> has a name but no type. &quot;.&quot; and &quot;..&quot; are recognized as names too. If the named UNIX file does not exist, af_crkey creates an empty file. The created key remains accessible until it is explicitly given up by af_dropkey (manual page af_retrieve(3)).</p>
<p><i>af_open</i> opens the contents of the ASO pointed to by <i>aso</i> and associates a stream with it. A pointer to the FILE structure associated with the stream is returned. <i>Mode</i> is a character string that is either &quot;r[+]&quot;, &quot;w[+]&quot; or &quot;a[+]&quot;. See <a href="/docs/linux/man/3-fopen/">fopen</a>(3) for further details. Upon error, af_open returns a NULL pointer. Non-busy ASOs can only be opened with mode &quot;r&quot;. If a non-busy ASO is opened, it's contents will be placed in a temporary UNIX file due to storage of versions as deltas.</p>
<p><i>af_close</i> closes a stream previously opened by af_open (see <a href="/docs/linux/man/3-fclose/">fclose</a>(3)). Temporary files created by af_open, holding the contents of a saved versions are unlinked right after being opened so that they will automatically disappear on closing.</p>
<p><i>af_rm</i> removes the specified ASO. The application has to have a lock (see af_lock(3)) set on the ASO that shall be deleted by af_rm. ASOs with the state attribute set to <b>accessed</b> or <b>frozen</b> cannot be removed. If you keep multiple keys of one object (perhaps in different sets) af_rm invalidates all keys of the removed object. As AtFS does not support multiple links to saved ASOs, af_rm on a saved version always does a physical removal.</p>
<p><i>af_establish</i> establishes the contents of the saved version, pointed to by <i>aso</i> in a file named <i>filename</i>. The resulting file gets the version's modification and access date.</p>
<p><i>af_restore</i> is used to restore formerly saved derived ASOs into their old file location. It also restores the file modification and access date. This function cannot be applied to source objects. af_restore returns the key of the restored version in the buffer <i>restoredAso</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-fopen/">fopen</a>(3), <a href="/docs/linux/man/3-fclose/">fclose</a>(3), af_retrieve(3), af_lock(3)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 or a nil pointer (depending on the return type) is returned and <i>af_errno</i> is set to the corresponding error number.</p>
