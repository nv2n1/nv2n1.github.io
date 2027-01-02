---
title: "pam_tmpdir(8)"
name: "pam_tmpdir"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_tmpdir/"
description: "pam_tmpdir – PAM module for creating a secure directory for users' temporary files"
---

<p><b>pam_tmpdir</b> - PAM module for creating a secure directory for users' temporary files</p> <h2>SYNOPSIS</h2>
<pre><code>pam_tmpdir.so</code></pre><h2>DESCRIPTION</h2>
<p>This module can be plugged into the <b>session</b> stack of a given service to provide secure, per-user directories for temporary files.</p> <h2>OPTIONS</h2>
<p>The directory in which the users' temporary directories are created can be set using an entry in /etc/security/tmpdir.conf:</p>

<pre>tmpdir=/path/to/tmpdir
</pre>
<p>The default is /tmp/user.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>Although this is intended to be used with the <b>session</b> module type, it also provides <b>account</b>, <b>auth</b>, and <b>password</b> module types.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>PAM_SUCCESS</dt> 
<dd>The temporary directory was successfully created.</dd> 
<dt>PAM_ABORT</dt> 
<dd>An error occurred when attempting to create the temporary directory.</dd> 
<dt>PAM_SERVICE_ERR</dt> 
<dd>An internal error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To allow users to login even if pam_tmpdir fails to create a safe tmpdir:</p>

<dl> 
 
<dd> <pre>session    optional     pam_tmpdir.so
    </pre>  </dd>
</dl>
<p>To deny login if an error occurs while setting up the safe tmpdir:</p>

<dl> 
 
<dd> <pre>session    required     pam_tmpdir.so
    </pre>  </dd>
</dl>
<p><i>NOTE</i>: This could allow for a DoS attack if a malicious user creates /tmp/user before pam_tmpdir does.</p>
 <h2>SEE ALSO</h2>
<p><i>pam-tmpdir-helper</i>(8)</p> <h2>AUTHOR</h2>
<p>Tollef Fog Heen &lt;tfheen@err.no&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2012 Tollef Fog Heen &lt;tfheen@err.no&gt;.</p>
<p>This is free software; see the source for copying conditions.</p>
<p>There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
