---
title: "sftp-state(8)"
name: "sftp-state"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sftp-state/"
description: "sftp-state – MySecureShell Command"
---

<p>sftp-state – MySecureShell Command</p> <h2>SYNOPSYS</h2>
<p><b>sftp-state</b> [options]</p> <h2>DESCRIPTION</h2>
<p>Control activity of the server</p> <h3>Options</h3>
<dl> 
<dt>-yes : You answer Yes to all questions (must be the first argument)</dt> 
 
<dt>active / start : Start server</dt> 
 
<dt>shutdown / stop : Stop server (This ask you if you want to disconnect clients)</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>sftp-state start</b></dt> 
<dd>Start server.</dd> 
<dt><b>sftp-state -yes stop</b></dt> 
<dd>Stop server and disconnect users</dd>
</dl> <h2>SEE ALSO</h2>
<p>MySecureShell(8), sftp-who(8), sftp-state(8), sftp-admin(8) sftp-verif(8)</p>
