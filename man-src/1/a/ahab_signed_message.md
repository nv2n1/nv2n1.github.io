---
title: "ahab_signed_message(1)"
name: "ahab_signed_message"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ahab_signed_message/"
description: "ahab_signed_message – generate signed messages for unlocking services of AHAB devices"
---

<p>ahab_signed_message – generate signed messages for unlocking services of AHAB devices</p> <h2>SYNOPSIS</h2>
<pre><code>ahab_signed_message -t file -m file -o file [-v] [-V] [-h]</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>ahab_signed_message</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.5 and NXP Application Note AN13770. The user guide and the application note can be obtained from www.nxp.com and are excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p>The <b>ahab_signed_message</b> tool is used to generate signed messages for unlocking services of AHAB devices running on an OEM-closed life cycle. Generated signed messages can be sent to a NXP SECO crypto processor or an NXP EdgeLock Enclave (ELE) module after signing them with the <b>cst</b> tool and a valid key.</p>
<p>Templates and payloads for messages supported by SECO and ELE can be found in /usr/share/doc/imx-code-signing-tool/examples/signed_message.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>file</i></dt> 
<dd>Specify the message template file.</dd> 
<dt><b>-m</b> <i>file</i></dt> 
<dd>Specify the message payload file.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Specify the output file.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a message for SECO to enable secure debugging, retrieve the unique ID and monotonic counter for the target processor and enter the values to a copy of /usr/share/doc/imx-code-signing-tool/examples/signed_message/ahab-signed-msg-header-template.json. Then create the binary message with</p>

<pre>  ahab_signed_message \
      -t ahab-signed-msg-header-template.json \
      -m /usr/share/doc/imx-code-signing-tool/examples/signed_message/ahab-EnableDebug-example-msg.json \
      -o msg.bin
</pre>
<p>msg.bin can then be signed using <b>cst</b> and a suitable CSF file, and can be sent to SECO through the SCFW API or by placing it in a boot container. Details on the process are discussed in NXP application note AN13770, section 11.</p> <h2>SEE ALSO</h2>
<p><b>cst</b>(1)</p>
