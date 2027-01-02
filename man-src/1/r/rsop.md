---
title: "rsop(1)"
name: "rsop"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop/"
description: "rsop – An implementation of the Stateless OpenPGP Command Line Interface using rsop 0.6.4"
---

<p>rsop – An implementation of the Stateless OpenPGP Command Line Interface using rsop 0.6.4</p> <h2>SYNOPSIS</h2>
<pre><code>rsop [--debug] [-h|--help] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of the Stateless OpenPGP Command Line Interface using rsop 0.6.4</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>rsop-version(1)</dt> 
<dd>Prints version information</dd> 
<dt>rsop-verify(1)</dt> 
<dd>Verifies Detached Signatures</dd> 
<dt>rsop-inline-verify(1)</dt> 
<dd>Verifies Inline-Signed Messages</dd> 
<dt>rsop-list-profiles(1)</dt> 
<dd>Emits a list of profiles supported by the identified subcommand</dd> 
<dt>rsop-generate-key(1)</dt> 
<dd>Generates a Secret Key</dd> 
<dt>rsop-change-key-password(1)</dt> 
<dd>Updates a key's password</dd> 
<dt>rsop-revoke-key(1)</dt> 
<dd>Creates a Revocation Certificate</dd> 
<dt>rsop-extract-cert(1)</dt> 
<dd>Extracts a Certificate from a Secret Key</dd> 
<dt>rsop-update-key(1)</dt> 
<dd>Keep a Secret Key Up-To-Date</dd> 
<dt>rsop-merge-certs(1)</dt> 
<dd>Merge OpenPGP Certificates</dd> 
<dt>rsop-certify-userid(1)</dt> 
<dd>Certify OpenPGP Certificate User IDs</dd> 
<dt>rsop-validate-userid(1)</dt> 
<dd>Validate a User ID in an OpenPGP Certificate</dd> 
<dt>rsop-sign(1)</dt> 
<dd>Creates Detached Signatures</dd> 
<dt>rsop-encrypt(1)</dt> 
<dd>Encrypts a Message</dd> 
<dt>rsop-decrypt(1)</dt> 
<dd>Decrypts a Message</dd> 
<dt>rsop-armor(1)</dt> 
<dd>Converts binary OpenPGP data to ASCII</dd> 
<dt>rsop-dearmor(1)</dt> 
<dd>Converts ASCII OpenPGP data to binary</dd> 
<dt>rsop-inline-detach(1)</dt> 
<dd>Splits Signatures from an Inline-Signed Message</dd> 
<dt>rsop-inline-sign(1)</dt> 
<dd>Creates Inline-Signed Messages</dd>
</dl> <h2>VERSION</h2>
<p>v0.6.4</p> <h2>AUTHORS</h2>
<p>Heiko Schaefer &lt;heiko@schaefer.name&gt;</p>
