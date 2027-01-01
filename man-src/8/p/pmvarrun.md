---
title: "pmvarrun(8)"
name: "pmvarrun"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pmvarrun/"
description: "pmvarrun – updates /var/run/pam_mount/user"
---

<p>pmvarrun - updates /var/run/pam_mount/<i>user</i></p> <h2>Syntax</h2>
<p><b>pmvarrun</b> <b>-u</b> <i>user</i> [<i>options</i>]</p> <h2>Description</h2>
<p>A separate program is needed so that /var/run/pam_mount/<i>user</i> may be created with a pam_mount-specific security context (otherwise SELinux policy will conflict with gdm, which also creates file in /var/run).</p>
<p>pmvarrun is flexible and can run in a number of different security setups:</p> <h3>root-root</h3>
<p>When pmvarrun is invoked as root, /var/run/pam_mount's permission settings can be as strict as needed; usually (0755,root,root) is a good pick as it gives users the debug control over their refcount. Refcount files are given their respective owners (chowned to the user who logs in).</p> <h3>user-user</h3>
<p>When invoked as the user who logs in, /var/run/pam_mount needs appropriate permissions to create a file, which means the write bit must be set. It is also highly suggested to set the sticky bit in this case, so other users do not tamper with your refcount.</p> <h3>root-user</h3>
<p>Some programs or login helpers incorrectly call the PAM stack in a way that the login phase is done as root and the logout phase as a normal user. Nevertheless, pmvarrun supports this, and the same permissions as in root-root can be used. While the user may not be able to unlink his file from /var/run/pam_mount, it will be truncated to indicate the same state.</p> <h2>Options</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display help.</dd> 
<dt><b>--user</b> <i>user</i>, <b>-u</b> <i>user</i></dt> 
<dd>User to handle, must be a valid username.</dd> 
<dt><b>--operation</b> <i>number</i>, <b>-o</b> <i>number</i></dt> 
<dd>Increase volume count by <i>number</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging.</dd>
</dl> <h2>Files</h2>
<p><b>/var/run/pam_mount/</b><i>user</i></p> <h2>Author</h2>
<p>This manpage was originally written by Bastian Kleineidam &lt;calvin@debian.org&gt; for the Debian distribution of libpam-mount but may be used by others.</p>
<p>See /usr/share/doc/libpam-mount-bin/copyright for the list of original authors of pam_mount.</p>
