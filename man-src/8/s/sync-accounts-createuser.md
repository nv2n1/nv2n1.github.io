---
title: "sync-accounts-createuser(8)"
name: "sync-accounts-createuser"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sync-accounts-createuser/"
description: "sync-accounts-createuser – helper/hook program for sync-accounts"
---

<p>sync-accounts-createuser – helper/hook program for sync-accounts</p> <h2>SYNOPSIS</h2>
<pre><code>SYNCUSER_CREATE_var=value... sync-accounts-createuser</code></pre><h2>DESCRIPTION</h2>
<p><b>sync-accounts-createuser</b> is invoked by <b>sync-accounts</b> when sync-accounts is creating a local account.</p>
<p>It must perform all of the tasks involved with local account creation except for the actual changes to the password, shadow and group databases.</p>
<p>At the very minimum, it must create the new account's home directory (with appropriate permissions). The supplied sync-accounts-createuser script does exactly that.</p>
<p>It may also suggest to sync-accounts modifications to the new account's passwd entry.</p> <h2>INVOCATION</h2>
<p>When sync-accounts-createuser is invoked, the passwd and group entries will not yet have been set up, so it may not rely on them. sync-accounts-createuser will not be supplied with any arguments. However, the following environment variables will be set, giving details about the account to be created: <br/> <b> SYNCUSER_CREATE_USER</b> <br/> <b> SYNCUSER_CREATE_UID</b> <br/> <b> SYNCUSER_CREATE_GID</b> <br/> <b> SYNCUSER_CREATE_COMMENT</b> <br/> <b> SYNCUSER_CREATE_HOME</b> <br/> <b> SYNCUSER_CREATE_SHELL</b></p> <h2>RESULTS</h2>
<p>sync-accounts-createuser should usually produce no output.</p>
<p>It can inhibit the creation of the user by outputting a single line not containing a colon; in this case, a diagnostic message will be written to sync-accounts's logfile, and the user will be skipped.</p>
<p>Alternatively, it may write out an alternative password file entry, in which case sync-accounts will use the supplied data for the local passwd file instead of that from the remote host. The line should be in Sys-V passwd file format (regardless of <b>localformat</b> or <b>remoteformat</b> settings). The username field should be taken from <b>SYNCUSER_CREATE_USER</b>, and the password field should be <b>x</b>.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>All went well, or we wrote a line without a colon to say that the account should not be created.</dd> 
<dt>any other</dt> 
<dd>There were serious problems and sync-accounts should bomb out immediately.</dd>
</dl> <h2>FILES</h2>
<p>None.</p> <h2>ENVIRONMENT</h2>
<p>See above.</p> <h2>BUGS</h2>
<p>The supplied sync-accounts-createuser does not check that it was not supplied with any arguments; nor does it check that the <b>SYNCUSER_CREATE_*</b> variables are set, or have sensible values.</p> <h2>AUTHOR</h2>
<p><b>sync-accounts-createuser</b> and this manpage were written by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;. They are Copyright 1999-2002 Ian Jackson &lt;ian@davenant.greenend.org.uk&gt;. This manpage forms part of the sync-accounts package.</p>
<p>sync-accounts-createuser and the sync-accounts package are free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>This is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, consult the Free Software Foundation's website at www.fsf.org, or the GNU Project website at www.gnu.org.</p> <h2>SEE ALSO</h2>
<p><b>sync-accounts</b>(8), <b>sync-accounts</b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
