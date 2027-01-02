---
title: "ssh-diff(1)"
name: "ssh-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-diff/"
description: "ssh-diff – diff a file over SSH"
---

<p>ssh-diff – diff a file over SSH</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-diff [OPTIONS] FILE [user@]hostname[:FILE]</code></pre><h2>DESCRIPTION</h2>
<p>diff a file over SSH</p>
<p>There is an extra roundtrip to the remote system <br/> to check for the existence of the file to be diffed. <br/> So if you are not using SSH Keys <br/> you may get prompted twice for a password.</p>
<p>Use &quot;CHECK_REMOTE_FILE_EXISTS=NO ssh-diff&quot; to disable that behavior</p> <h2>DIFF_OPTIONS</h2>
<p>All options your local diff command supports ( except '-r' ). <br/> See 'man diff' and 'diff <b>--help</b>' for more information.</p> <h2>SSH_OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 only</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 only</dd> 
<dt><b>-p</b> port</dt> 
<dd>Port to connect to on the remote host. <br/> This can be specified on a per-host basis in the configuration file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>CHECK_REMOTE_FILE_EXISTS NO|YES remote file checking</p> <h2>EXAMPLES</h2>
<dl> 
<dt># Default</dt> 
 
<dt>ssh-diff <i>/etc/hosts</i> 192.168.1.10</dt> 
 
<dt>ssh-diff <i>/etc/hosts</i> root@192.168.1.10</dt> 
 
<dt>ssh-diff <i>/etc/hosts</i> root@192.168.1.10:/etc/hosts.old</dt> 
 
<dt># Side-by-Side</dt> 
 
<dt>ssh-diff <b>-y</b> <i>/etc/hosts</i> 192.168.1.10</dt> 
 
<dt>ssh-diff <b>-y</b> <i>/etc/hosts</i> root@192.168.1.10</dt> 
 
<dt>ssh-diff <b>-y</b> <i>/etc/hosts</i> root@192.168.1.10:/etc/hosts.old</dt> 
 
<dt># Unified</dt> 
 
<dt>ssh-diff <b>-u</b> <i>/etc/hosts</i> 192.168.1.10</dt> 
 
<dt>ssh-diff <b>-u</b> <i>/etc/hosts</i> root@192.168.1.10</dt> 
 
<dt>ssh-diff <b>-u</b> <i>/etc/hosts</i> root@192.168.1.10:/etc/hosts.old</dt> 

</dl>
