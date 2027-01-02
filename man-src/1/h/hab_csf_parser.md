---
title: "hab_csf_parser(1)"
name: "hab_csf_parser"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hab_csf_parser/"
description: "hab_csf_parser – parse signed images or CSF binary files for NXP secure boot"
---

<p>hab_csf_parser – parse signed images or CSF binary files for NXP secure boot</p> <h2>SYNOPSIS</h2>
<pre><code>hab_csf_parser [-d] (-s signed_image | -c csf_binary)</code></pre><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>hab_csf_parser</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.9 for usage, and to the High Assurance Boot Version 4 API Reference Manual RM00298 section 4 for structures contained in <i>image</i>. The user guide and the reference manual can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>hab_csf_parser</b> is a utility to parse signed images or binary Command Sequence Files (CSF) used in the secure boot process on NXP i.MX processors. It extracts and displays information from either a signed boot image or a CSF binary file.</p>
<p>Only one input type (signed image or CSF binary) can be processed at a time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--enable-debug</b></dt> 
<dd>Enable debug information output.</dd> 
<dt><b>-s</b>, <b>--signed-image</b> <i>file</i></dt> 
<dd>A signed image file as input for parsing.</dd> 
<dt><b>-c</b>, <b>--csf-binary</b> <i>file</i></dt> 
<dd>A CSF binary file as input for parsing.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Parse a signed image with debug enabled:</dt> 
<dd> <pre>  hab_csf_parser -d -s signed_image.bin
    </pre> </dd> 
<dt>Parse a CSF binary file:</dt> 
<dd> <pre>  hab_csf_parser -c csf_binary.bin
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cst</b>(1), ahab_image_verifier, hab4_image_verifier</p>
