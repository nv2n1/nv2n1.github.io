---
title: "sync-accounts(8)"
name: "sync-accounts"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sync-accounts/"
description: "sync-accounts – synchronise accounts and passwords"
---

<p>sync-accounts – synchronise accounts and passwords</p> <h2>SYNOPSIS</h2>
<pre><code>sync-accounts [options] [source ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sync-accounts</b> is a tool for copying account information into the local system's password and group databases, or equivalent, from other systems. It can be used to slave individual accounts, whole systems, or various partial combinations.</p>
<p>By default, when invoked, sync-accounts reads is configuration file and updates all of the local details it is configured to synchronise, from all relevant sources.</p>
<p>If one or more <i>source</i>s are named as command-line arguments, only information from those sources is installed locally.</p>
<p>See <b>sync-accounts(5)</b> for detailed information about sync-accounts's behaviour and configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b><i>config-file</i></dt> 
<dd>Reads <i>config-file</i> instead of <b>/etc/sync-accounts</b>.</dd> 
<dt><b>-q</b></dt> 
<dd>Instead of updating local information, sync-accounts displays a summary of which accounts are synchronised or not, and from where.</dd> 
<dt><b>-n</b></dt> 
<dd>Causes sync-accounts not to actually install the new information in the local password and group databases. Instead, updated versions are written to the files <b>passwd</b> and <b>group</b> in the current directory. With <b>-n</b> new accounts are not created at all. The system databases are not locked.</dd>
</dl> <h2>SECURITY</h2>
<p>sync-accounts is not resistant to malicious data in the local password and group databases, or its configuration file or command line arguments.</p>
<p>Malicious data in source information will not be able to take control of sync-accounts, but will be copied to the local databases if sync-accounts is configured to do so.</p>
<p>To update the local databases, sync-accounts must be run as root. For -q and -n sync-accounts still needs to be able to successfuly invoke the commands specified in the configuration for getpasswd and getgroup.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>All went well and there were no warnings.</dd> 
<dt>any other</dt> 
<dd>There were problems. The local databases may or may not have been updated.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/sync-accounts</b></dt> 
<dd>Default configuration file. (Override with <b>-C</b>.)</dd> 
<dt><b>sync-accounts-createuser</b></dt> 
<dd>Default command invoked by sync-accounts to create local users.</dd> 
<dt><b>/home</b></dt> 
<dd>Default location for created users' home directories.</dd> 
<dt><b>/bin/sh</b></dt> 
<dd>Default shell for created users.</dd> 
<dt><b>/etc/passwd</b>, <b>/etc/group</b>, <b>/etc/shadow</b>, <b>/etc/master.passwd</b></dt> 
<dd>Local account databases, depending on configuration.</dd> 
<dt><b>/etc/shadow-non-existent</b></dt> 
<dd>Must not exist.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EDITOR</b>, <b>VISUAL</b></dt> 
<dd>Manipulated by sync-ccounts when it is reinvoking itself via vipw or vigr, according to <b>lockpasswd runvia</b> or <b>lockgroup runvia</b>.</dd> 
<dt><b>SYNC_ACCOUNTS_*</b></dt> 
<dd>Used by sync-accounts for its own purposes. Do not set these variables.</dd>
</dl>
<p>Setting variables used by <b><a href="/docs/linux/man/8-vipw/">vipw</a></b>(8) and <b><a href="/docs/linux/man/8-vigr/">vigr</a></b>(8), apart from <b>EDITOR</b> and/or<b>VISUAL</b> will affect the operation of sync-accounts. Avoid messing with these if possible.</p>
<p><b>PATH</b> is used to find subprograms such as <b>sync-accounts-createuser</b> and <b>vipw</b>/<b>vigr</b>.</p> <h2>BUGS</h2>
<p>Using sync-accounts does not give particularly prompt propagation of changed account information.</p>
<p>There is no simple mechanism for automatically getting the right configuration details for accessing the local system's password and group databases.</p>
<p>All the systems sharing account information using sync-accounts need to be using compatible encrypted-password schemes.</p> <h2>AUTHOR</h2>
<p><b>sync-accounts</b> and this manpage are part of the <b>sync-accounts</b> package which was written by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;. They are Copyright 1999-2000,2002 Ian Jackson &lt;ian@davenant.greenend.org.uk&gt;, and Copyright 2000-2001 nCipher Corporation Ltd.</p>
<p>The sync-accounts package is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>This is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, consult the Free Software Foundation's website at www.fsf.org, or the GNU Project website at www.gnu.org.</p> <h2>SEE ALSO</h2>
<p><b>sync-accounts</b>(5), <b>grab-account</b>(8), <b>sync-accounts-createuser</b>(8), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b>master.passwd</b>(5), <b><a href="/docs/linux/man/8-vipw/">vipw</a></b>(8), <b><a href="/docs/linux/man/8-vigr/">vigr</a></b>(8)</p>
