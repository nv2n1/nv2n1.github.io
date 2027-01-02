---
title: "xsec-cipher(1)"
name: "xsec-cipher"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-cipher/"
description: "xmlsec-cipher – Perform basic encryption and decryption of XML documents"
---

<p>xmlsec-cipher – Perform basic encryption and decryption of XML documents</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-cipher [-i] ([-d] | -de | -ef | -ex) [-x]
[-o output] -k [kek] (filename [password] | key-string)
input</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-cipher</b> encrypts or decrypts an XML document following the XML Digital Signature and Encryption specifications using the Apache XML Security for C++ library. The default action is to decrypt the input file. Other operations can be selected with the <b>-de</b>, <b>-ef</b>, or <b>-ex</b> options. The result of the operation, whether encryption or decryption, will be printed to standard output.</p> <h2>OPTIONS</h2>
<p>Note that each option must be given as a separate argument.</p>
<dl> 
<dt><b>--decrypt</b>, <b>-d</b></dt> 
<dd>Reads in the input file as an XML file, searches for an EncryptedData node, and decrypts the output, printing it to standard output. This is the default operation and does not need to be specified.</dd> 
<dt><b>--decrypt-element</b>, <b>-de</b></dt> 
<dd>Reads in the input file as an XML file and prints it out with the fist encrypted element decrypted.</dd> 
<dt><b>--encrypt-file</b>, <b>-ef</b></dt> 
<dd>Reads the input file as raw data and creates an XML EncryptedData document as output, containing the encrypted version of that input data.</dd> 
<dt><b>--encrypt-xml</b>, <b>-ex</b></dt> 
<dd>Parse the input file as XML, find the document element, and encrypt the document, outputting the result as an XML EncryptedData document.</dd> 
<dt>(<b>--key</b> | <b>-k</b>) [kek] <i>type</i> <i>filename</i> [<i>password</i>]</dt> 
 
<dt>(<b>--key</b> | <b>-k</b>) [kek] <i>type</i> <i>key-string</i></dt> 
<dd>Specifies the key to use for encryption or decryption. <p>If the first argument following the <b>--key</b> or <b>-k</b> option is the string &quot;kek&quot;, the following key argument will be used as a Key EncryptionKey.</p> <p><i>type</i> specifies the key type and must be one of X509, RSA, AES128, AES192, AES256, AES128-GCM, AES192-GCM, AES256-GCM, or 3DES.</p> <p>The remaining arguments depend on the key type. For X509, only a <i>filename</i> may be given and must contain an RSA KEK certificate. For RSA, a <i>filename</i> and <i>password</i> may specify an RSA private key file and its password (this must be a KEK). For the other key types, the last argument is the string to use as the key.</p> </dd> 
<dt><b>--xkms</b>, <b>-x</b></dt> 
<dd>The key specified after this argument on the command line is interpreted as an XKMS RSAKeyPair encryption key.</dd> 
<dt><b>--interop</b>, <b>-i</b></dt> 
<dd>Use hte interop resolver for Baltimore interop examples.</dd> 
<dt><b>--out-file</b> <i>file</i>, <b>-o</b> <i>file</i></dt> 
<dd>Rather than printing the result to standard output, write it to the specified file.</dd>
</dl> <h2>RETURN STATUS</h2>
<p><b>xmlsec-cipher</b> exits with status 0 if the encryption or decryption operation was successful and with status 1 if it failed. If it cannot process the input file for some reason, it exits with status 2.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>
