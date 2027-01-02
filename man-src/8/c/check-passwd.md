---
title: "check-passwd(8)"
name: "check-passwd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check-passwd/"
description: "check-passwd – check for empty or duplicate system accounts."
---

<p>check-passwd – check for empty or duplicate system accounts.</p> <h2>SYNOPSIS</h2>
<pre><code>check-passwd</code></pre><h2>DESCRIPTION</h2>
<p>The <b>check-passwd</b> is a plugin run by the <b>checksecurity</b> command. It scans the system password file, and looks for either duplicate accounts or accounts without a password set. This is a plugin which is invoked by <b>checksecurity (8)</b> if enabled.</p>
 <h2>CONFIGURATION</h2>
<p>The <b>check-passwd.conf</b> file defines the configuration variables: <b>CHECK_PASSWORD_WARN_UIDS</b> and <b>CHECK_PASSWORD_WARN_DUPLICATES</b> Each is described below.</p>
<p>The <b>CHECK_PASSWORD_WARN_EMPTY</b> variable controls whether this script will warn about accounts with empty passwords. Valid values are <b>TRUE</b> or <b>FALSE</b> The <b>CHECK_PASSWORD_WARN_UIDS</b> variable controls whether this script will warn about duplicate accounts sharing the same UID within the passwords file. Valid values are <b>TRUE</b> or <b>FALSE</b></p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/checksecurity.conf</i></dt> 
<dd>Specifies whether this script is invoked</dd> 
<dt><i>/etc/checksecurity/check-passwd.conf</i></dt> 
<dd>The configuration file.</dd>
</dl>
