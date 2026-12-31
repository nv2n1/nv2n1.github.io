---
title: "pmt-ehd(8)"
name: "pmt-ehd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pmt-ehd/"
description: "pmt-ehd – create an encrypted disk image"
---

<p>pmt-ehd - create an encrypted disk image</p> <h2>Syntax</h2>
<p><b>pmt-ehd</b> [<b>-DFx</b>] [<b>-c</b> <i>fscipher</i>] [<b>-h</b> <i>hash</i>] [<b>-k</b> <i>fscipher_keybits</i>] [<b>-t</b> <i>fstype</i>] [<b>-H</b> <i>header_path</i>] <b>-f</b> <i>container_path</i> <b>-s</b> <i>size_in_mb</i></p> <h2>Options</h2>
<p>Mandatory options that are absent are inquired interactively, and pmt-ehd will exit if stdin is not a terminal.</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>Turn on debugging strings.</dd> 
<dt><b>-F</b></dt> 
<dd>Force operation that would otherwise ask for interactive confirmation. Multiple <b>-F</b> can be specified to apply more force.</dd> 
<dt><b>-c</b> <i>cipher</i></dt> 
<dd>The cipher to be used for the filesystem. This can take any value that <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8) recognizes, usually in the form of &quot;cipher-mode[-extras]&quot;. Recommended are <b>aes-cbc-essiv:sha256</b> (this is the default) or <b>aes-xts-essiv:sha256</b>.</dd> 
<dt><b>-f</b> <i>path</i></dt> 
<dd>Store the new disk image at <i>path</i>. If the file already exists, pmt-ehd will prompt before overwriting unless -F is given. If <i>path</i> refers to a symlink, pmt-ehd will act even more cautious.</dd> 
<dt><b>-H</b> <i>path</i></dt> 
<dd>Store a detached (separate) metadata file with a new LUKS header at <i>path</i>. If the file already exists, pmt-ehd will prompt before overwriting unless -F is given. If <i>path</i> refers to a symlink, pmt-ehd will act even more cautious. The default is to not use a detached header. Correlates with the `cryptsetup --header` option.</dd> 
<dt><b>-h</b> <i>hash</i></dt> 
<dd>Message digest/hash used for key derivation in the PBKDF2 stage. The default is <b>sha512</b>.</dd> 
<dt><b>-i</b> <i>cipher</i></dt> 
<dd>(This option had been removed in pam_mount/pmt_ehd 2.11.)</dd> 
<dt><b>-k</b> <i>keybits</i></dt> 
<dd>The keysize for the cipher specified with -c. Some ciphers support multiple keysizes, AES for example is available with at least the keysizes 192 and 256. Defaults to <b>256</b> (to match aes-cbc-essiv). Note that XTS uses two keys, but drawn from the same key material, so aes-cbc-256 is equivalent to aes-xts-512, and aes-cbc-128 is to aes-xts-256.</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>(This option had been removed in pam_mount/pmt_ehd 2.11.)</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd>The initial size of the encrypted filesystem, in megabytes. This option is ignored when the filesystem is created on a block device.</dd> 
<dt><b>-t</b> <i>fstype</i></dt> 
<dd>Filesystem to use for the encrypted filesystem. Defaults to xfs.</dd> 
<dt><b>-u</b> <i>user</i></dt> 
<dd>Give the container and fskey files to <i>user</i> (because the program is usually runs as root, and the files would otherwise retain root ownership).</dd> 
<dt><b>-x</b></dt> 
<dd>Do not initialize the container with random bytes. This may impact secrecy.</dd>
</dl> <h3>Description</h3>
<p><b>pmt-ehd</b> can be used to create a new encrypted container, and replaces the previous mkehd script as well as any HOWTOs that explain how to do it manually. Without any arguments, pmt-ehd will interactively ask for all missing parameters. To create a container with a size of 256 MB, use:</p>
<p>pmt-ehd -f /home/user.cont -s 256</p>
