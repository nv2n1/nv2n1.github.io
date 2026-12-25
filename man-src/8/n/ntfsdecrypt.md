---
title: "ntfsdecrypt(8)"
name: "ntfsdecrypt"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfsdecrypt/"
description: "ntfsdecrypt – decrypt or update NTFS files encrypted according to EFS"
---

<p>ntfsdecrypt – decrypt or update NTFS files encrypted according to EFS</p> <h2>SYNOPSIS</h2>
<pre><code>ntfsdecrypt [options] -k key.pfx device
    file</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfsdecrypt</b> decrypts a file from an unmounted device and print the decrypted data on the standard output. It can also update an encrypted file with the encryption key unchanged.</p>
<p>The NTFS file encryption (known as EFS) uses a two-level encryption : first, the file contents is encrypted with a random symmetric key, then this symmetric key is encrypted with the public keys of each of the users allowed to decrypt the file (RSA public key encryptions).</p>
<p>Three symmetric encryption modes are currently implemented in ntfsdecrypt : DESX (a DES variant), 3DES (triple DES) and AES_256 (an AES variant).</p>
<p>All the encrypted symmetric keys are stored along with the file in a special extended attribute named &quot;$LOGGED_UTILITY_STREAM&quot;. Usually, at least two users are allowed to read the file : its owner and the recovery manager who is able to decrypt all the files in a company. When backing up an encrypted file, it is important to also backup the corresponding $LOGGED_UTILITY_STREAM, otherwise the file cannot be decrypted, even by the recovery manager. Also note that encrypted files are slightly bigger than apparent, and the option &quot;efs_raw&quot; has to be used when backing up encrypted files with ntfs-3g.</p>
<p>When ntfsdecrypt is used to update a file, the keys and the $LOGGED_UTILITY_STREAM are kept unchanged, so a single key file has to be designated.</p>
<p>Note : the EFS encryption is only available in professional versions of Windows;</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfsdecrypt</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-i</b>, <b>--inode</b> NUM</dt> 
<dd>Display or update the contents of a file designated through its inode number instead of its name.</dd> 
<dt><b>-e</b>, <b>--encrypt</b></dt> 
<dd>Update an existing encrypted file and get the new contents from the standard input. The full public and private key file has to be designated, as the symmetric key is kept unchanged, so the private key is needed to extract it.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not using a mounted volume. Use this option with caution.</dd> 
<dt><b>-k</b>, <b>--keyfile-name</b> key.pfx</dt> 
<dd>Define the file which contains the public and private keys in PKCS#12 format. This file obviously contains the keys of one of the users allowed to decrypt or update the file. It has to be extracted from Windows in PKCS#12 format (its usual suffix is .p12 or .pfx), and it is protected by a passphrase which has to be typed in for the keys to be extracted. This can be the key file of any user allowed to read the file, including the one of the recovery manager.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license of <b>ntfsdecrypt</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the contents of the file hamlet.doc in the directory Documents of the root of the NTFS file system on the device /dev/sda1</p> <p><b>ntfsdecrypt -k foo.key /dev/sda1 Documents/hamlet.doc</b></p>
<p>Update the file hamlet.doc</p><p><b>ntfsdecrypt -k foo.key /dev/sda1 Documents/hamlet.doc &lt; new.doc</b></p>
 <h2>BUGS</h2>
<p>There are no known problems with <b>ntfsdecrypt</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfsdecrypt</b> was written by Yuval Fledel, Anton Altaparmakov and Yura Pakhuchiy. It was ported to ntfs-3g by Erik Larsson and upgraded by Jean-Pierre Andre.</p> <h2>AVAILABILITY</h2>
<p><b>ntfsdecrypt</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p>Read <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8) for details on option efs_raw, <br/> <b><a href="/docs/linux/man/8-ntfscat/">ntfscat</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
