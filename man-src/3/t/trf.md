---
title: "trf(3)"
name: "trf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trf/"
description: "trf-intro – Introduction to Trf"
---

<p>trf-intro – Introduction to Trf</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.2?</p><p>package require Trf ?2.1.3?</p><h2>DESCRIPTION</h2>
<p>The package <b>Trf</b> provides a number of commands which take data and transform them in various ways.</p> <h2>BACKGROUND</h2>
<p>The implementation of Trf began as proof-of-concept of the validity and usefulness of the &quot;stacked channel&quot; patches to the core. These patches allow the writing of extensions to the generic I/O system of the core which are able to intercept all read/write operations on designated channels, thus giving it the ability to transform the data flowing through these channels as desired.</p>
<p>This allows things like transparent encryption, compression, charset recoding, etc.</p>
<p>Since version 8.2 of the tcl core the aforementioned patches are part of the tcl core itself, changing the status of <b>trf</b> from &quot;extension requiring core patches&quot; to &quot;normal extension&quot;.</p>
<p>Other packages built upon either the stackd channels directly, or Trf are:</p>
<dl> 
<dt>[1]</dt> 
<dd><b>TrfCrypt</b>, by myself, contains various encryption systems</dd> 
<dt>[2]</dt> 
<dd><b>TLS</b>, an SSL/TLS implementation by Matt Newman.</dd> 
<dt>[3]</dt> 
<dd><b>Tcl MIME</b> by Marshall Rose.</dd>
</dl> <h2>API</h2>
<p>The commands provide by <b>trf</b> can be placed into the three categories listed below. Note that all commands are added to the global namespace.</p>
<dl> 
<dt><i>Encodings</i></dt> 
<dd>The encoding commands either take some data and return the same data in encoded form, or take encoded data and return a decoded result.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>oct</b></dd> 
<dt>[2]</dt> 
<dd><b>hex</b></dd> 
<dt>[3]</dt> 
<dd><b>oct</b></dd> 
<dt>[4]</dt> 
<dd><b>base64</b></dd> 
<dt>[5]</dt> 
<dd><b>uuencode</b></dd> 
<dt>[6]</dt> 
<dd><b>ascii85</b></dd> 
<dt>[7]</dt> 
<dd><b>otp_words</b></dd> 
<dt>[8]</dt> 
<dd><b>quoted-printable</b></dd>
</dl> 
<dl> 
<dt><i>Message Digests</i></dt> 
<dd>The second category are message digests in general, simple ones like <b>crc</b>, and cryptographically strong algorithms like <b>md5</b>.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>crc-zlib</b></dd> 
<dt>[2]</dt> 
<dd><b>crc</b></dd> 
<dt>[3]</dt> 
<dd><b>adler</b></dd> 
<dt>[4]</dt> 
<dd><b>md2</b></dd> 
<dt>[5]</dt> 
<dd><b>md5</b></dd> 
<dt>[6]</dt> 
<dd><b>md5_otp</b></dd> 
<dt>[7]</dt> 
<dd><b>sha</b></dd> 
<dt>[8]</dt> 
<dd><b>sha1</b></dd> 
<dt>[9]</dt> 
<dd><b>sha1_otp</b></dd> 
<dt>[10]</dt> 
<dd><b>haval</b></dd> 
<dt>[11]</dt> 
<dd><b>ripemd-160</b></dd> 
<dt>[12]</dt> 
<dd><b>ripemd-128</b></dd>
</dl> 
<dl> 
<dt>Miscellaneous</dt> 
<dd>At last a number of commands not readily placed into categories providing password crypting, general transformations, data compression, error correction and others.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>crypt</b></dd> 
<dt>[2]</dt> 
<dd><b>md5crypt</b></dd> 
<dt>[3]</dt> 
<dd><b>transform</b></dd> 
<dt>[4]</dt> 
<dd><b>rs_ecc</b></dd> 
<dt>[5]</dt> 
<dd><b>zip</b></dd> 
<dt>[6]</dt> 
<dd><b>bz2</b></dd> 
<dt>[7]</dt> 
<dd><b>unstack</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>adler, ascii85, base64, bz2, crc, crc-zlib, crypt, haval, hex, md2, md5, md5_otp, md5crypt, oct, otp_words, quoted-printable, ripemd-128, ripemd-160, rs_ecc, sha, sha1, sha1_otp, transform, uuencode, zip</p> <h2>KEYWORDS</h2>
<p>compression, encoding, error correction, message digest, transformation</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1996-2003, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
