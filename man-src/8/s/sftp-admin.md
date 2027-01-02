---
title: "sftp-admin(8)"
name: "sftp-admin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sftp-admin/"
description: "sftp-admin – MySecureShell Command"
---

<p>sftp-admin – MySecureShell Command</p> <h2>SYNOPSYS</h2>
<p><b>sftp-admin</b> [ssh options] user@hostname</p> <h2>DESCRIPTION</h2>
<p>Allow to manage a MySecureShell waiter remotely</p> <h3>OPTIONS</h3>
<dl> 
<dt>ssh options : pass options to ssh</dt> 
 
<dt>user@hostname : where user is your user and hostname is the address to the server</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>sftp-admin [ssh options] MSS@hostname</b></dt> 
<dd>MSS manage hostname.s server with port 22.</dd> 
<dt><b>sftp-admin [ssh options] MSS@hostname:2006</b></dt> 
<dd>MSS manage hostname.s server with port 2006.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MySecureShell(8), sftp-who(8), sftp-state(8), sftp-kill(8) sftp-verif(8)</p>
