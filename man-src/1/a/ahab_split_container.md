---
title: "ahab_split_container(1)"
name: "ahab_split_container"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ahab_split_container/"
description: "ahab_split_container – split NXP-signed AHAB container into ELE and V2X containers for OEM double signing"
---

<p>ahab_split_container – split NXP-signed AHAB container into ELE and V2X containers for OEM double signing</p> <h2>SYNOPSIS</h2>
<pre><code>ahab_split_container [-h] [-v] input_file</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>ahab_split_container</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.4. The user guide can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>ahab_split_container</b> is a tool to split the NXP-signed AHAB container given as <i>input_file</i> into ELE and V2X containers to enable the OEM double signing feature. ELE and V2X containers are saved with suffix .ele and .v2xfh respectively in the current working directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To split an AHAB container into ELE and V2X containers and save them as ahab-container.img.ele and mx95a0-ahab-container.img.v2xfh</p>

<pre>  ahab_split_container ahab-container.img
</pre>
