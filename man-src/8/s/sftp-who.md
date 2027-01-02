---
title: "sftp-who(8)"
name: "sftp-who"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sftp-who/"
description: "sftp-who – MySecureShell Command"
---

<p>sftp-who – MySecureShell Command</p> <h2>SYNOPSYS</h2>
<p><b>sftp-who</b></p> <h2>SYNOPSYS</h2>
<p>Show information related to clients connexions.</p> <h2>EXEMPLES</h2>
<dl> 
<dt><b>sftp-who</b></dt> 
<dd>--- 1 / 10 clients --- Global used bandwidth : 1.125 mbytes/s / 56.90 kbytes/s PID: 26462 Name: pmavro IP: 192.168.0.34 <br/> Home: /home/pmavro <br/> Status: download Path: /home/pmavro/linux-2.6.23.1.tar.bz2 <br/> File: /home/pmavro/linux-2.6.23.1.tar.bz2 [54%] <br/> Connected: 2007/10/16 22:21:00 [since 21s] <br/> Speed: Download: 1.125 mbytes/s [unlimited] Upload: 56.90 kbytes/s [unlimited] <br/> Total: Download: 9989968 bytes Upload: 101003 bytes</dd> 
<dt><b>sftp-who --while x</b></dt> 
<dd>x : refresh sftp-who (in sec)</dd> 
<dt><b>sftp-who -v</b></dt> 
<dd>-v : verbose mode</dd>
</dl> <h2>SEE ALSO</h2>
<p>MySecureShell(8), sftp-who(8), sftp-state(8), sftp-admin(8) sftp-verif(8)</p>
