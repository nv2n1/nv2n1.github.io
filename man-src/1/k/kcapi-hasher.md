---
title: "kcapi-hasher(1)"
name: "kcapi-hasher"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcapi-hasher/"
description: "kcapi-hasher – Kernel Crypto API Message Digest Check Helper"
---

<p>kcapi-hasher – Kernel Crypto API Message Digest Check Helper</p> <h2>SYNOPSIS</h2>
<p>kcapi-hasher [-n BASENAME] [OPTION]... -S|-L</p><p>kcapi-hasher [-n BASENAME] [OPTION]... -c FILE</p><p>kcapi-hasher [-n BASENAME] [OPTION]... FILE...</p><h2>DESCRIPTION</h2>
<p>The <i>kcapi-hasher</i> application provides tool to compute and check the message digest as well as keyed message digest ciphers of the Linux kernel crypto API from the command line.</p>
<p>The command line arguments, inputs and outputs closely mimick those of other similar utilities. I.e. <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1) <b><a href="/docs/linux/man/1-sha512sum/">sha512sum</a></b>(1), and etc.</p>
<p>This is a multi-call binary, and algorithm can be selected by symlinking this application under the desired name. Separately application name can be overriden directly with with name option, or desired hash can be selected with the hash option.</p>
<p>The input data can be provided either via STDIN or via a file that is referenced with a command line option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--name </b><i>NAME</i></dt> 
<dd>Force a given application <i>NAME</i> from the supported list of: sha1sum, sha224sum, sha256sum, sha384sum, sha512sum, sm3sum, sha3sum, md5sum, fipscheck, fipshmac, sha1hmac, sha224hmac, sha256hmac, sha384hmac, sha512hmac, sm3hmac.</dd> 
<dt><b>-h</b>, <b>--hash </b><i>HASH</i></dt> 
<dd>Use given <i>HASH</i> algorithm from the supported list of: sha1, sha224, sha256, sha384, sha512, sm3, sha3-224, sha3-256, sha3-384, sha3-512.</dd> 
<dt><b>-S</b> <b>--self-sum</b></dt> 
<dd>Print checksum of this binary and exit</dd> 
<dt><b>-L</b> <b>--self-sum-lib</b></dt> 
<dd>Print checksum of the libkcapi library and exit</dd> 
<dt><b>-c</b> <b>--check</b> FILE</dt> 
<dd>Verify hash sums from file</dd> 
<dt><b>-u</b> <b>--unkeyed</b></dt> 
<dd>Force unkeyed hash</dd> 
<dt><b>-t</b> <b>--truncate</b> N</dt> 
<dd>Use hash truncated to N bits</dd> 
<dt><b>-q</b> <b>--status</b></dt> 
<dd>Suppress verification output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress only success messages</dd> 
<dt><b>-k</b> <b>--key-file</b> FILE</dt> 
<dd>Use HMAC key from given file</dd> 
<dt><b>-K</b> <b>--key</b> KEY</dt> 
<dd>Use KEY as the HMAC key</dd> 
<dt><b>--tag</b></dt> 
<dd>Create a BSD-style checksum</dd> 
<dt><b>-d</b></dt> 
<dd>Check directory for fipshmac; otherwise ignored</dd> 
<dt><b>-b</b>, <b>-P</b></dt> 
<dd>Compatibility hmaccalc options; ignored</dd> 
<dt><b>-z</b></dt> 
<dd>NUL line termination</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version number of the <i>kcapi-hasher</i> application.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kcapi-dgst</b>(1) <b>kcapi-enc</b>(1) <b>kcapi-rng</b>(1)</p>
