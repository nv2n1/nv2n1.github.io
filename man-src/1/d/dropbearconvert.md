---

title: "dropbearconvert(1)"
name: "dropbearconvert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dropbearconvert/"
description: "dropbearconvert – convert between Dropbear and OpenSSH private key formats"
---

<p><code>dropbearconvert</code> – convert between Dropbear and OpenSSH private key formats</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dropbearconvert</code></td> <td><var>input_type</var> <var>output_type</var> <var>input_file</var> <var>output_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Dropbear and OpenSSH SSH implementations have different private key formats. <code>dropbearconvert</code> can convert between the two.</p>
<p>Dropbear uses the same SSH public key format as OpenSSH, it can be extracted from a private key by using <code>dropbearkey</code> <code>-y</code></p>
<p>Encrypted private keys are not supported, use <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) to decrypt them first.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><var>input_type</var></dt> 
<dd>Either <code>dropbear</code> or <code>openssh</code></dd> 
<dt><var>output_type</var></dt> 
<dd>Either <code>dropbear</code> or <code>openssh</code></dd> 
<dt><var>input_file</var></dt> 
<dd>An existing Dropbear or OpenSSH private key file</dd> 
<dt><var>output_file</var></dt> 
<dd>The path to write the converted private key file. For client authentication ~/.ssh/id_dropbear is loaded by default</dd>
</dl> <h2>SUPPORTED FORMATS</h2>
<p><code>dropbearconvert</code> can read OpenSSH format files, and older PEM format files (<code>ssh-keygen</code> <code>-m</code> <var>PEM</var>). <code>dropbearconvert</code> will write OpenSSH format files, usable with OpenSSH 6.5 and later. Reading OpenSSH format DSS files or PKCS8 files is not currently supported.</p> <h2>EXAMPLES</h2> <pre># dropbearconvert openssh dropbear ~/.ssh/id_rsa ~/.ssh/id_dropbear</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1)</p>
<p><a href="https://matt.ucc.asn.au/dropbear/dropbear.html">https://matt.ucc.asn.au/dropbear/dropbear.html</a></p> <h2>AUTHORS</h2>
<p>Matt Johnston &lt;<a href="mailto:matt@ucc.asn.au">matt@ucc.asn.au</a>&gt;.</p>
