---
title: "ahab_pki_tree(1)"
name: "ahab_pki_tree"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ahab_pki_tree/"
description: "ahab_pki_tree, hab4_pki_tree – generate a basic PKI tree for secure boot on NXP i.MX processors"
---

<p>ahab_pki_tree, hab4_pki_tree – generate a basic PKI tree for secure boot on NXP i.MX processors</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>AHAB</dt> 
<dd><b>ahab_pki_tree</b> <b>-existing-ca</b> <i>yn</i> [<b>-ca-key</b> <i>name</i> <b>-ca-cert</b> <i>name</i>] <b>-kt</b> <i>algo</i> <b>-kl</b> <i>param</i> <b>-duration</b> <i>years</i> <b>-num-srk</b> <i>nr</i> <b>-srk-ca</b> <i>yn</i> [<b>--help</b>]</dd> 
<dt>HABv4</dt> 
<dd><b>hab4_pki_tree</b> <b>-existing-ca</b> <i>yn</i> [<b>-ca-key</b> <i>name</i> <b>-ca-cert</b> <i>name</i>] <b>-kt</b> <i>algo</i> <b>-kl</b> <i>param</i> <b>-duration</b> <i>years</i> <b>-num-srk</b> <i>nr</i> <b>-srk-ca</b> <i>yn</i> [<b>--help</b>]</dd>
</dl><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>ahab_pki_tree</b> and <b>hab4_pki_tree</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, section 4.1.1. The user guide can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>ahab_pki_tree</b> and <b>hab4_pki_tree</b> generate a basic PKI tree. The PKI tree consists of a Certificate Authority (CA) and one or more Super Root Keys (SRK). With the ahab variant, each SRK has one subordinate Signing Key (SGK). The hab4 variant creates one subordinate Command Sequence File (CSF) key and one image (IMG) key for each SRK. Additional keys can later be added with the <b>add_key</b> tool.</p>
<p>Following files and directories relative to the current working directory are expected or are created if not existing.</p>
<dl> 
<dt>crts</dt> 
<dd>Directory where X.509 public key certificates for CA, SRK, SGK, CSF and IMG are searched and created. All certificates are in PEM and DER format. <p>The naming convention is <i>name</i>.pem, where <i>name</i> refers to the argument supplied with <b>-ca-cert</b> <i>name</i> and <b>-ca-key</b> <i>name</i>.</p> </dd> 
<dt>keys</dt> 
<dd>Directory where private keys corresponding to the certificates in crts are searched and created. All keys are in PKCS #8 syntax and are encoded to PEM and DER format.</dd> 
<dt>keys/key_pass.txt</dt> 
<dd>Text file containing a password to protect private keys. The password is repeated twice, for example  <pre>  my_password
  my_password
    </pre> <p>The same password is used for all private keys. Default password is &quot;test&quot;.</p> </dd>
</dl>
<p>The tools will load general settings from the system wide OpenSSL configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-existing-ca</b> <i>yn</i></dt> 
<dd><b>y</b> to use an existing CA key, or <b>n</b> to generate CA key and certificate from scratch. If <b>y</b>, the <b>-ca-key</b> and <b>-ca-cert</b> options must be specified.</dd> 
<dt><b>-ca-key</b> <i>name</i></dt> 
<dd>If <b>-existing-ca</b> was <b>y</b>, this option specifies the existing CA key.</dd> 
<dt><b>-ca-cert</b> <i>name</i></dt> 
<dd>If <b>-existing-ca</b> was <b>y</b>, this option specifies the existing CA certificate.</dd> 
<dt><b>-kt</b> <i>algo</i></dt> 
<dd>Public key algorithm to use. One of <b>rsa</b>, <b>rsa-pss</b>, <b>ecc</b>.</dd> 
<dt><b>-kl</b> <i>param</i></dt> 
<dd>For <i>algo</i> <b>ecc</b>, one of <b>p256</b>, <b>p384</b>, <b>p521</b>. <p>For <i>algo</i> <b>rsa</b> and <b>rsa-pss</b>, one of <b>2048</b>, <b>3072</b>, <b>4096</b>.</p> </dd> 
<dt><b>-duration</b> <i>years</i></dt> 
<dd>Validity period of the PKI tree in years.</dd> 
<dt><b>-num-srk</b> <i>nr</i></dt> 
<dd>Number of SRKs to generate. Must be between 1 and 4.</dd> 
<dt><b>-srk-ca</b> <i>yn</i></dt> 
<dd><b>y</b> to generate SRK certificates with the CA flag set. Such SRK certificates can be used to issue other certificates. <p><b>n</b> to generate user certificates.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Print help text.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a HAB4 PKI tree with two SRKs</p>

<pre>  hab4_pki_tree -existing-ca n -kt rsa -kl 4096 -duration 5 -num-srk 2 -srk-ca y
</pre> <h2>SEE ALSO</h2>
<p><b>add_key</b>(1), <b>cst</b>(1), <b>srktool</b>(1), <b>config</b>(5ssl)</p>
