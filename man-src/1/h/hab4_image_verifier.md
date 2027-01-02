---
title: "hab4_image_verifier(1)"
name: "hab4_image_verifier"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hab4_image_verifier/"
description: "ahab_image_verifier, hab4_image_verifier – parse and verify AHAB and HABv4 images for secure boot on NXP i.MX processors"
---

<p>ahab_image_verifier, hab4_image_verifier – parse and verify AHAB and HABv4 images for secure boot on NXP i.MX processors</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>AHAB</dt> 
<dd><b>ahab_image_verifier</b> [<b>-h</b>] [<b>-b</b>] <i>image_file</i> <i>offset</i></dd> 
<dt>HABv4</dt> 
<dd><b>hab4_image_verifier</b> [<b>-h</b>] [<b>-b</b>] <i>image_file</i> <i>offset</i></dd>
</dl><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>ahab_image_verifier</b> and <b>hab4_image_verifier</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5.6 and 5.7 for usage, and to the High Assurance Boot Version 4 API Reference Manual RM00298 section 4 for structures contained in <i>image_file</i>. The user guide and the reference manual can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p>
<p>The <b>ahab_image_verifier</b> and <b>hab4_image_verifier</b> tools are intended solely for experimentation and debugging purposes.</p> <h2>DESCRIPTION</h2>
<p><b>ahab_image_verifier</b> and <b>hab4_image_verifier</b> parse and verify an AHAB or HABv4 binary <i>image_file</i>, where <i>image_file</i> has previously been generated with the <b>cst</b> tool. It prints a readable representation of the IVT, HAB commands, the SRK table, signatures, and verification errors if any. <i>offset</i> specifies the offset in bytes from the beginning of <i>image_file</i> to the Image Vector Table (IVT). The IVT is the entry point for further processing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>ahab_image_verifier</b> and <b>hab4_image_verifier</b> exit with 0 if the image is valid, or 1 otherwise.</p> <h2>EXAMPLES</h2>
<p>To parse and verify an ELE firmware container in an i.MX 95 A0 AHAB image, where the image starts immediately with an IVT</p>

<pre>  ahab_image_verifier mx95a0-ahab-container.img 0
</pre> <h2>SEE ALSO</h2>
<p><b>cst</b>(1), hab_csf_parser</p>
