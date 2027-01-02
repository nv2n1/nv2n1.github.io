---
title: "add_key(1)"
name: "add_key"
section: "1"
letter: "a"
url: "/docs/linux/man/1-add_key/"
description: "add_key – add new keys to an existing PKI tree for secure boot on NXP i.MX processors"
---

<p>add_key – add new keys to an existing PKI tree for secure boot on NXP i.MX processors</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Interactive mode</dt> 
<dd><b>add_key</b></dd> 
<dt>Non-interactive mode</dt> 
<dd><b>add_key</b> <b>-ver</b> <i>hab_version</i> <b>-key-name</b> <i>name</i> <b>-kt</b> <i>algo</i> <b>-kl</b> <i>param</i> [<b>-md</b> <i>algo</i>] <b>-duration</b> <i>years</i> <b>-srk</b> <i>yn</i> [<b>-srk-ca</b> <i>yn</i>] <b>-signing-key</b> <i>name</i> <b>-signing-crt</b> <i>name</i></dd>
</dl><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>add_key</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 4.1.5. The user guide can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>add_key</b> adds an SRK or CSF/IMG/SGK key to an existing PKI tree that has previously been created with <b>ahab_pki_tree</b> or <b>hab4_pki_tree</b> in crts and keys sub directories.</p>
<p>The directories are expected in the current working directory.</p>
<p>If no arguments are provided, the command starts in interactive mode and will prompt for options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ver</b> <i>hab_version</i></dt> 
<dd>The HAB version of the PKI tree. One of <b>4</b> for HAB4, or <b>a</b> for AHAB.</dd> 
<dt><b>-key-name</b> <i>name</i></dt> 
<dd>Name of the key to be generated.</dd> 
<dt><b>-kt</b> <i>algo</i></dt> 
<dd>Public key algorithm to use. One of <b>rsa</b>, <b>rsa-pss</b>, <b>ecc</b>.</dd> 
<dt><b>-kl</b> <i>param</i></dt> 
<dd>For <i>algo</i> <b>ecc</b>, one of <b>p256</b>, <b>p384</b>, <b>p521</b>. <p>For <i>algo</i> <b>rsa</b> and <b>rsa-pss</b>, the key length in bits. One of <b>2048</b>, <b>3072</b>, <b>4096</b>.</p> </dd> 
<dt><b>-md</b> <i>algo</i></dt> 
<dd>The hash function to use. <p>This option is only valid for <i>hab_version</i> <b>a</b> and can be one of <b>sha256</b>, <b>sha384</b>, <b>sha512</b>.</p> <p>For <i>hab_version</i> <b>4</b>, hash function is fixed to <b>sha256</b>.</p> </dd> 
<dt><b>-duration</b> <i>years</i></dt> 
<dd>Validity period of the generated certificate in years.</dd> 
<dt><b>-srk</b> <i>yn</i></dt> 
<dd><b>y</b> to generate a new SRK key, or <b>n</b> to generate a CSF/IMG/SGK key.</dd> 
<dt><b>-srk-ca</b> <i>yn</i></dt> 
<dd><b>y</b> to generate SRK certificates where the CA flag is set. Such SRK certificates can be used to issue other certificates. <p><b>n</b> to generate a user certificates.</p> </dd> 
<dt><b>-signing-key</b> <i>file</i></dt> 
<dd>Path to existing signing key in PEM or DER encoding. If <b>-srk</b> was <b>y</b>, <i>file</i> must specify the CA key. If <b>-srk</b> was <b>n</b>, <i>file</i> must specify the SRK.</dd> 
<dt><b>-signing-cert</b> <i>file</i></dt> 
<dd>Path to existing signing certificate. If <b>-srk</b> was <b>y</b>, <i>file</i> must specify the CA certificate. If <b>-srk</b> was <b>n</b>, <i>file</i> must specify the SRK certificate.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help text.</dd>
</dl> <h2>EXAMPLES</h2>
<p>As starting point, generate a PKI tree with two SRKs. This must be done in a directory where the current user has write permissions.</p>

<pre>  hab4_pki_tree -existing-ca n -kt rsa -kl 4096 -duration 5 -num-srk 2 -srk-ca y
</pre>
<p>Then, to add a new SRK to the PKI tree</p>

<pre>  add_key -ver 4 -key-name SRK3 -kt rsa -kl 4096 -duration 5 -srk y -srk-ca y -signing-key keys/CA1_sha256_4096_65537_v3_ca_key.pem -signing-crt crts/CA1_sha256_4096_65537_v3_ca_crt.pem
</pre> <h2>SEE ALSO</h2>
<p><b>hab4_pki_tree</b>(1), <b>ahab_pki_tree</b>(1)</p>
