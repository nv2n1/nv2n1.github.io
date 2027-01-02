---
title: "grab-account(8)"
name: "grab-account"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grab-account/"
description: "grab-account – add new account synchronised to remote system"
---

<p>grab-account – add new account synchronised to remote system</p> <h2>SYNOPSIS</h2>
<pre><code>grab-account local-user source [remote-user]</code></pre><h2>DESCRIPTION</h2>
<p><b>grab-account</b> reconfigures sync-accounts to start synchronising a specified local user (which may not yet exist) from a specified remote system, and then invokes sync-accounts once to synchronise from that source.</p>
<p><b>/etc/sync-accounts/createuser</b> should contain a <b>addhere</b> line in the appropriate source section (ie, after <b>host</b> <i>source</i>). grab-account adds a <br/> <b> user</b> <i>local-user</i> [<b>remote=</b><i>remote-user</i>] <br/> directive just before <b>addhere</b> and runs <b>sync-accounts</b> <i>source</i>.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>All went well.</dd> 
<dt>any other</dt> 
<dd>There were problems.</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/sync-accounts</b>; See also <b>sync-accounts</b>(8).</p> <h2>ENVIRONMENT</h2>
<p>See <b>sync-accounts</b>(8).</p> <h2>BUGS</h2>
<p>There is no locking of <b>/etc/sync-accounts</b> so do not invoke grab-account from a script, or more than once at a time by hand. Do not edit /etc/sync-accounts by hand and also simultaneously run grab-account.</p>
<p>The mechanism involving <b>addhere</b> is suboptimal. This should be done with an include feature in sync-accounts, so that grab-account does not have to edit a configuration file that really belongs to the sysadmin.</p> <h2>AUTHOR</h2>
<p><b>grab-account</b> and this manpage are part of the <b>sync-accounts</b> package which was written by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;. They are Copyright 1999-2000,2002 Ian Jackson &lt;ian@davenant.greenend.org.uk&gt;, and Copyright 2000-2001 nCipher Corporation Ltd.</p>
<p>The sync-accounts package is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>This is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, consult the Free Software Foundation's website at www.fsf.org, or the GNU Project website at www.gnu.org.</p> <h2>SEE ALSO</h2>
<p><b>sync-accounts</b>(8), <b>sync-accounts</b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
