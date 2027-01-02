---
title: "gocryptfs-xray(1)"
name: "gocryptfs-xray"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gocryptfs-xray/"
description: "gocryptfs-xray – examine gocryptfs-related data"
---

<p>gocryptfs-xray – examine gocryptfs-related data</p> <h2>SYNOPSIS</h2>
<h3>Examine encrypted file/directory</h3><p>gocryptfs-xray CIPHERDIR/ENCRYPTED-FILE-OR-DIR</p><h3>Decrypt and show master key</h3><p>gocryptfs-xray -dumpmasterkey CIPHERDIR/gocryptfs.conf</p><h3>Encrypt paths</h3><p>gocryptfs-xray -encrypt-paths SOCKET</p><h2>DESCRIPTION</h2>
<p>Available options are listed below.</p> <h3>-0</h3>
<p>Use \0 instead of \n as separator for -decrypt-paths and -encrypt-paths.</p> <h3>-aessiv</h3>
<p>Assume AES-SIV mode instead of AES-GCM when examining an encrypted file. Is not needed and has no effect in -dumpmasterkey mode.</p> <h3>-decrypt-paths</h3>
<p>Decrypt file paths using gocryptfs control socket. Reads from stdin. See -ctlsock in gocryptfs(1).</p> <h3>-dumpmasterkey</h3>
<p>Decrypts and shows the master key.</p> <h3>-encrypt-paths</h3>
<p>Encrypt file paths using gocryptfs control socket. Reads from stdin. See -ctlsock in gocryptfs(1).</p> <h2>EXAMPLES</h2>
<p>Examine an encrypted file:</p>
<dl> 
 
<dd> <pre>gocryptfs-xray myfs/mCXnISiv7nEmyc0glGuhTQ
    </pre> </dd>
</dl>
<p>Print the master key:</p>
<dl> 
 
<dd> <pre>gocryptfs-xray -dumpmasterkey myfs/gocryptfs.conf
    </pre> </dd>
</dl>
<p>Mount gocryptfs with control socket and use gocryptfs-xray to encrypt some paths:</p>
<dl> 
 
<dd> <pre>gocryptfs -ctlsock myfs.sock myfs myfs.mnt
echo -e &quot;foo\nbar&quot; | gocryptfs-xray -encrypt-paths myfs.sock
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>gocryptfs(1) fuse(8)</p> <h2>AUTHORS</h2>
<p>github.com/rfjakob.</p>
