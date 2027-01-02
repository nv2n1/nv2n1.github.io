---
title: "scriptingcontrol(1)"
name: "scriptingcontrol"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptingcontrol/"
description: "scriptingcontrol – Scripting Control script for the Scripting Service"
---

<p><code>scriptingcontrol</code> – Scripting Control script for the Scripting Service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scriptingcontrol check-environment</code></td> <td>[Environment] [Keyring]</td> </tr>
</table><table> <tr> <td><code>scriptingcontrol run</code></td> <td>[Directory] [Input] [Output] [Status] [Environment] [Keyring]</td> </tr>
</table><table> <tr> <td><code>scriptingcontrol cleanup</code></td> <td>[Directory] [PID] [keeptempdirs]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>scriptingcontrol</code> is invoked when a new session is created by the scripting service PE. It takes the input file name and should create an output file of the given name.</p> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt>check-environment|run|cleanup</dt> 
<dd><code>check-environment</code> is used to check a newly downloaded environment file. <code>run</code> is used when the session is started. <code>cleanup</code> is used to kill all processes and remove the directory.</dd> 
<dt>Directory</dt> 
<dd>Gives the name of the temporary session directory.</dd> 
<dt>Input</dt> 
<dd>Gives the name of the input file.</dd> 
<dt>Output</dt> 
<dd>Gives the name of the output file.</dd> 
<dt>Status</dt> 
<dd>Gives the name of the status file.</dd> 
<dt>Environment</dt> 
<dd>Gives the name of the environment file (if available).</dd> 
<dt>Keyring</dt> 
<dd>Gives the name of a GnuPG keyring file to check the input file and environment file (if available).</dd> 
<dt>PID</dt> 
<dd>The process ID (PID) of the session's worker process. All of its children will be found and terminated during clean-up.</dd> 
<dt>keeptempdirs</dt> 
<dd>Do not delete temporary directory during clean-up.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
