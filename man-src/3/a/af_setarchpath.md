---
title: "af_setarchpath(3)"
name: "af_setarchpath"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_setarchpath/"
description: "af_afname, af_afpath, af_aftype, af_afuser, af_setarchpath, af_version – miscellaneous AtFS functions"
---

<p>af_afname, af_afpath, af_aftype, af_afuser, af_setarchpath, af_version – miscellaneous AtFS functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
char *af_afname (char *path)
char *af_afpath (char *path)
char *af_aftype (char *path)
Af_user *af_afuser (uit_t uid)
char *af_setarchpath (char *path)
char *af_version (void)</code></pre><h2>DESCRIPTION</h2>
<p>The functions <i>af_afname, af_afpath</i> and <i>af_aftype</i> extract name, syspath or type from a given (operating system dependent) file identification. In an UNIX environment, a given pathname of the form</p>
 <pre><b>/usr/lib/libatfs.a</b> leads to afname <b>libatfs</b>, afpath <b>/usr/lib</b> and aftype <b>a</b>.</pre> <p>If no path (eg. <b>otto.c</b>), or no type (eg. <b>/usr/hugo/Makefile</b>) is given, the corresponding routine returns an empty string. A period as first character in a filename is always considered to be part of the name (e.g. <b>.cshrc</b> has the name <b>.cshrc</b> and an empty type string). &quot;<b>.</b>&quot; and &quot;<b>..</b>&quot; are recognized as names. Archive file extensions and AtFS specific path extensions are stripped from the resulting name resp. pathname. <br/> <b>Note:</b> af_afname, af_afpath and af_aftype use static memory for the returned results. Subsequent calls of the same function overwrite former results.</p>
<p><i>af_afuser</i> returns an AtFS user identification which consists of the login name of the user identified by <i>uid</i>, the current host and the current domain. <i>Uid_t</i> is defined according to the return type of <i>getuid (2)</i> on your system. The <i>Af_user</i> type has the following structure</p> 
<pre>typedef struct {
	char	af_username[MAXUSERNAMELEN];
	char	af_userhost[MAXHOSTNAMELEN];
	char	af_userdomain[MAXDOMAIN+1];
	} Af_user;</pre>
 <p><i>af_setarchpath</i> defines the location of the AtFS archive files. A nil-pointer given as <i>path</i>-argument clears the former setting of the global archive path. af_setarchpath returns the old global archive path. Initially, no global archive path is set. In this case, all archive files are stored in a subdirectory called <b>AtFS</b>, relative to the directory where corresponding busy version resides.</p>
<p><i>af_version</i> returns a string that names the version and the creator of the currently used AtFS library.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getuid/">getuid</a>(2)</p>
