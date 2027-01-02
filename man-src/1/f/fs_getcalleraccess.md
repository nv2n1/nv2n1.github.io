---
title: "fs_getcalleraccess(1)"
name: "fs_getcalleraccess"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getcalleraccess/"
description: "fs_getcalleraccess – Show the current user's access to a file or directory"
---

<p>fs_getcalleraccess – Show the current user's access to a file or directory</p> <h2>SYNOPSIS</h2>
<p>fs getcalleraccess [-path &lt;path&gt;+] [-help]</p><p>fs gca [-p &lt;path&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs getcalleraccess</b> command displays the access that the current user has to the specified path using the same representation as <b>fs</b> <b>listacl</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-path</b> &lt;<i>path</i>&gt;+</dt> 
<dd>The <b>-path</b> option specifies the path on which to operate. <b>-path</b> may be omitted. If this option isn't given, the default is to act on the current directory.</dd>
</dl> <h2>OUTPUT</h2>
<p>For each path, <b>fs getcalleraccess</b> outputs a line like:</p>

<pre>    Callers access to &lt;directory&gt; is &lt;rights&gt;
</pre>
<p>where &lt;directory&gt; is the path on which it is operating and &lt;rights&gt; is an ACL string in the same format as is returned by <b>fs listacl</b>. See <b>fs_listacl</b>(1) for more information about AFS ACL strings.</p> <h2>EXAMPLES</h2>
<p>The following command shows the current user's access to the path <i>/afs/openafs.org</i>, which is read and lookup access.</p>

<pre>   % fs getcalleraccess /afs/openafs.org
   Callers access to /afs/openafs.org is rl
   %
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>No special privileges are required for this command.</p> <h2>SEE ALSO</h2>
<p><b>fs_listacl</b>(1), <b>fs_setacl</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
