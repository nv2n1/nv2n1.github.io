---
title: "bbackupd-config(8)"
name: "bbackupd-config"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbackupd-config/"
description: "bbackupd-config – Box Backup client daemon configuration file generator"
---

<p>bbackupd-config – Box Backup client daemon configuration file generator</p> <h2>SYNOPSIS</h2>
<pre><code>bbackupd-config config-dir backup-mode account-num server-hostname working-dir backup-dir [backup-dir ...]</code></pre><h2>DESCRIPTION</h2>
<p>The bbackupd-config script creates configuration files and client certificates. It takes at least six parameters:</p>
<p>config-dir</p>
<p>Configuration directory. Usually <i>/etc/box</i>.</p>
<p>backup-mode</p>
<p>Either lazy or snapshot.</p>
<p>account-num</p>
<p>The client account number. This is set by the bbstored administrator.</p>
<p>server-hostname</p>
<p>The hostname or IP address of the bbstored server.</p>
<p>working-dir</p>
<p>A directory to keep temporary state files. This is usually something like <i>/var/bbackupd</i>. This can be changed in <i>bbackupd.conf</i> later on if required.</p>
<p>backup-dir</p>
<p>A space-separated list of directories to be backed up. Note that this <i>does not</i> traverse mount points.</p> <h2>FILES</h2>
<p><i>/etc/box/bbackupd.conf</i></p>
<p><i>/etc/box/bbackupd/NotifySysAdmin.sh</i></p> <h2>SEE ALSO</h2>
<p><b>bbackupd.conf</b>(5), <b>bbackupd</b>(8), <b>bbackupctl</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
