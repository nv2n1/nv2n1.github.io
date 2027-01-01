---
title: "affcrypto(1)"
name: "affcrypto"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affcrypto/"
description: "affcrypto – handle encryption issues"
---

<p><b>affcrypto </b>- handle encryption issues</p> <h2>SYNOPSIS</h2>
<pre><code>affcrypto [options] filename.aff [filename2.aff ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Command for dealing with encryption issues.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>General <i>options</i>:</p> <dl> 
<dt><b><b>-j</b></b></dt> 
<dd>Just print the number of encrypted segments.</dd> 
<dt><b><b>-J</b></b></dt> 
<dd>Just print the number of unencrypted segments.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Output in XML.</dd>
</dl> <p>Data conversion <i>options</i>:</p> <dl> 
<dt><b><b>-e</b></b></dt> 
<dd>Encrypt the unencrypted non-signature segments.</dd> 
<dt><b><b>-d</b></b></dt> 
<dd>Decrypt the encrypted non-signature segments.</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>Change passphrase (take old and new from stdin).</dd> 
<dt><b><b>-O</b> &lt;old&gt;</b></dt> 
<dd>Specify an old passphrase.</dd> 
<dt><b><b>-N</b> &lt;new&gt;</b></dt> 
<dd>Specify new passphrase.</dd> 
<dt><b><b>-K</b> &lt;mykey.key&gt;</b></dt> 
<dd>Specifies a private keyfile for unsealing (may not be repeated).</dd> 
<dt><b><b>-C</b> &lt;mycert.crt&gt;</b></dt> 
<dd>Specifies a certificate file for sealing (may be repeated).</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Add symmetric encryptiong (passphrase) to AFFILE encrypted with public key (requires a private key and a specified passphrase).</dd> 
<dt><b><b>-A</b></b></dt> 
<dd>Add asymmetric encryption to a AFFILE encrypted with a passphrase (requires a certificate file spcified with the <b>-C</b> option).</dd>
</dl> <p>Password Cracking Options:</p> <dl> 
<dt><b><b>-f</b> &lt;file&gt;</b></dt> 
<dd>Crack passwords but read them from file.</dd> 
<dt><b><b>-k</b></b></dt> 
<dd>Attempt to crack passwords by reading a list of passwords from ~/.affpassphrase.</dd> 
<dt><b><b>-p</b> &lt;passphrase&gt;</b></dt> 
<dd>Checks to see if passphrase is the passphrase of the file. Exit code is 0 if yes and <b>-1</b> if not.</dd>
</dl> <p>Debugging:</p> <dl> 
<dt><b><b>-D</b></b></dt> 
<dd>debug; print out each key as it is tried.</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>List the installed hash and encryption algorithms.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <h2>NOTES</h2>
<p>This program ignores these environment variables:</p> <ul> <li>AFFLIB_PASSPHRASE</li> <li>AFFLIB_PASSPHRASE_FILE</li> <li>AFFLIB_PASSPHRASE_FD</li> <li>AFFLIB_DECRYPTING_PRIVATE_KEYFILE</li>
</ul> <h2>EXAMPLE</h2>
<p>Print if each file is encrypted or not:</p>

<pre>    $ affcrypto filename.aff filename2.aff</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
