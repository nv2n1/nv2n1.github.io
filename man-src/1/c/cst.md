---
title: "cst(1)"
name: "cst"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cst/"
description: "cst – Code Signing Tool for generating binary CSF files for NXP secure boot"
---

<p>cst – Code Signing Tool for generating binary CSF files for NXP secure boot</p> <h2>SYNOPSIS</h2>
<p>cst --output file --input file [--cert cert.pem] [--backend ssl|pkcs11] [--verbose]</p><p>cst --license|--version|--help</p><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>cst</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 5. The user guide can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>cst</b> (Code Signing Tool) is used to generate a binary Command Sequence File (CSF) required by the HAB or AHAB secure boot mechanisms on NXP i.MX processors. The CSF contains the authentication commands and signature data used to verify signed boot images during the secure boot process.</p>
<p>The tool processes a plain-text CSF description file and produces a binary CSF that can be appended to or embedded in a boot image. Optionally, a certificate can be provided to encrypt the Data Encryption Key (DEK).</p>
<p>The tool will load general settings and those related to discover PKCS#11 module from the system wide OpenSSL configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>file</i></dt> 
<dd>The output binary CSF file to generate.</dd> 
<dt><b>-i</b>, <b>--input</b> <i>file</i></dt> 
<dd>The input CSF description text file.</dd> 
<dt><b>-c</b>, <b>--cert</b> <i>cert.pem</i></dt> 
<dd>Public key certificate to encrypt the DEK (optional).</dd> 
<dt><b>-b</b>, <b>--backend</b> <i>backend</i></dt> 
<dd>Optional. Backend for key handling. Default is <b>ssl</b> (local filesystem). <b>pkcs11</b> uses a PKCS#11-compatible keystore.</dd> 
<dt><b>-g</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-l</b>, <b>--license</b></dt> 
<dd>Print license information and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the tool version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a brief help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Generate binary CSF from a text CSF file:</dt> 
<dd> <pre>  cst -o out_csf.bin -i hab4.csf
    </pre> </dd> 
<dt>Encrypt DEK with a certificate:</dt> 
<dd> <pre>  cst -o out_csf.bin -c cert.pem -i hab4.csf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>srktool</b>(1), <b>hab_csf_parser</b>(1), <b>config</b>(5ssl)</p>
