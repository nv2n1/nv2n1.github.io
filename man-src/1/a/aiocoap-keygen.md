---
title: "aiocoap-keygen(1)"
name: "aiocoap-keygen"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiocoap-keygen/"
description: "aiocoap-keygen – Generate keys for CoAP credentials"
---

<p>aiocoap-keygen – Generate keys for CoAP credentials</p>
<p>A tool for creating key pairs for use in credentials</p>
<p>Note that this tool operates on secrets stored in unencrypted files, protectd by restrictively set file system permissions. While this is common practice with many tools in the UNIX world, it might be surprising to users coming from multi-factor environments.</p>
 
<pre>usage: aiocoap-keygen [-h] [--version] {generate} ...
</pre>
<h2>POSITIONAL ARGUMENTS</h2> <dl> 
<dt><b>subcommand</b></dt> 
<dd>Possible choices: generate</dd>
</dl><h2>NAMED ARGUMENTS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl><h2>SUB-COMMANDS</h2> <h3>generate</h3>
<p>This generates an EDHOC key, stores it in a key file that is only readable by the user, and prints the corresponding public key information in a way suitable for inclusion in credentials maps.</p> 
<pre>aiocoap-keygen generate [-h] [--kid KID] [--subject SUBJECT] keyfile
</pre>
<h3>Positional Arguments</h3> <dl> 
<dt><b>keyfile</b></dt> 
<dd>File to store the secret key in</dd>
</dl><h3>Named Arguments</h3> <dl> 
<dt><b>--kid</b></dt> 
<dd>Hexadecimal key identifier</dd> 
<dt><b>--subject</b></dt> 
<dd>Text placed in the CCS</dd>
</dl><h2>Copyright</h2>
<p>Christian Amsüss and the aiocoap contributors</p>
