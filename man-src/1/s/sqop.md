---
title: "sqop(1)"
name: "sqop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop/"
description: "sqop – An implementation of the Stateless OpenPGP Command Line Interface using sqop 0.37.3"
---

<p>sqop – An implementation of the Stateless OpenPGP Command Line Interface using sqop 0.37.3</p> <h2>SYNOPSIS</h2>
<pre><code>sqop [--debug] [-h|--help] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>An implementation of the Stateless OpenPGP Command Line Interface using sqop 0.37.3</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>sqop-version(1)</dt> 
<dd>Prints version information</dd> 
<dt>sqop-verify(1)</dt> 
<dd>Verifies Detached Signatures</dd> 
<dt>sqop-inline-verify(1)</dt> 
<dd>Verifies Inline-Signed Messages</dd> 
<dt>sqop-list-profiles(1)</dt> 
<dd>Emits a list of profiles supported by the identified subcommand</dd> 
<dt>sqop-generate-key(1)</dt> 
<dd>Generates a Secret Key</dd> 
<dt>sqop-change-key-password(1)</dt> 
<dd>Updates a key's password</dd> 
<dt>sqop-revoke-key(1)</dt> 
<dd>Creates a Revocation Certificate</dd> 
<dt>sqop-extract-cert(1)</dt> 
<dd>Extracts a Certificate from a Secret Key</dd> 
<dt>sqop-update-key(1)</dt> 
<dd>Keep a Secret Key Up-To-Date</dd> 
<dt>sqop-merge-certs(1)</dt> 
<dd>Merge OpenPGP Certificates</dd> 
<dt>sqop-certify-userid(1)</dt> 
<dd>Certify OpenPGP Certificate User IDs</dd> 
<dt>sqop-validate-userid(1)</dt> 
<dd>Validate a User ID in an OpenPGP Certificate</dd> 
<dt>sqop-sign(1)</dt> 
<dd>Creates Detached Signatures</dd> 
<dt>sqop-encrypt(1)</dt> 
<dd>Encrypts a Message</dd> 
<dt>sqop-decrypt(1)</dt> 
<dd>Decrypts a Message</dd> 
<dt>sqop-armor(1)</dt> 
<dd>Converts binary OpenPGP data to ASCII</dd> 
<dt>sqop-dearmor(1)</dt> 
<dd>Converts ASCII OpenPGP data to binary</dd> 
<dt>sqop-inline-detach(1)</dt> 
<dd>Splits Signatures from an Inline-Signed Message</dd> 
<dt>sqop-inline-sign(1)</dt> 
<dd>Creates Inline-Signed Messages</dd>
</dl> <h2>VERSION</h2>
<p>v0.37.3</p> <h2>AUTHORS</h2>
<p>Sequoia PGP</p>
