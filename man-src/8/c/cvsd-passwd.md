---
title: "cvsd-passwd(8)"
name: "cvsd-passwd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvsd-passwd/"
description: "cvsd-passwd – generate password entries for repositories"
---

<p>cvsd-passwd – generate password entries for repositories</p> <h2>SYNOPSIS</h2>
<pre><code>cvsd-passwd REPOS [+|-]NAME...</code></pre><h2>DESCRIPTION</h2>
<p><b>cvsd-passwd</b> adds, updates or deletes users from repository passwd files for use with cvsd.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>REPOS</b></dt> 
<dd>Specify the directory in which the repository is located. This argument can be the top of the repository, the CVSROOT directory or even the passwd file in the CVSROOT directory.</dd> 
<dt><b>[+]USER[:SUSER]</b></dt> 
<dd>Add or update the user to the CVSROOT/passwd file. If the user does not exist a password for the user is asked and the user is added for use with cvsd. If the user already exists a password for is asked and the password field is modified. <p>The :SUSER part can be user to change or set mapping to a system user. If you do not specify anything, a reasonable default is used based upon your cvsd configuration. If you don't want to map the user to any specified system user you can specify an empty SUSER and use ‘USER:’.</p> </dd> 
<dt><b>-USER</b></dt> 
<dd>Remove the user from the CVSROOT/passwd file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add an anoncvs user to access the given repository: <br/> <b> cvsd-passwd /var/lib/cvsd/myrepos +anoncvs</b> <br/> If the user already exists, change the password.</p>
<p>Remove a user from the repository passwd list: <br/> <b> cvsd-passwd /var/lib/cvsd/myrepos -foo</b></p>
<p>Add a user and specify that cvs should remap this user to the joe system user: <br/> <b> cvsd-passwd /var/lib/cvsd/myrepos joecvs:joe</b> <br/> Note that the user joe should be known in the system passwd file and that cvsd should be run as root or user joe for this to work.</p> <h2>SEE ALSO</h2>
<p><b>cvsd(8)</b></p> <h2>AUTHOR</h2>
<p>Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
