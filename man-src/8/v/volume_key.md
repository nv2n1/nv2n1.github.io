---
title: "volume_key(8)"
name: "volume_key"
section: "8"
letter: "v"
url: "/docs/linux/man/8-volume_key/"
description: "volume_key – work with volume encryption secrets and escrow packets"
---

<p>volume_key – work with volume encryption secrets and escrow packets</p>
 <h2>SYNOPIS</h2>
<p><b>volume_key</b> [<i>OPTION</i>]... <i>OPERAND</i>...</p>
 <h2>DESCRIPTION</h2>
<p><b>volume_key</b> extracts &quot;secrets&quot; used for volume encryption (for example keys or passphrases) and stores them into separate encrypted &quot;escrow packets&quot;, uses a previously created escrow packet to restore access to a volume (e.g. if the user forgets a passphrase), or manipulates the information in escrow packets.</p>
<p>The mode of operation and operands of <b>volume_key</b> are determined by specifying one of the <b>--save</b>, <b>--restore</b>, <b>--setup-volume</b>, <b>--reencrypt</b>, <b>--dump</b> or <b>--secrets</b> options. See the OPTIONS sections for details.</p>
 <h2>OPTIONS</h2>
<p>In all options described below, <i>VOLUME</i> is a LUKS device, not the plaintext device contained within:</p>
<p><b>blkid -s TYPE</b> <i>VOLUME</i></p><p>should report <b>TYPE=&quot;crypto_LUKS&quot;</b>.</p><p>The following options determine the mode of operation and expected operands of <b>volume_key</b>:</p>

<dl> 
<dt><b>--save</b></dt> 
<dd>Expects operands <i>VOLUME</i> [<i>PACKET</i>]. Open <i>VOLUME</i>. If <i>PACKET</i> is provided, load the secrets from it. Otherwise, extract secrets from <i>VOLUME</i>, prompting the user if necessary. In any case, store secrets in one or more output packets.  </dd> 
<dt><b>--restore</b></dt> 
<dd>Expects operands <i>VOLUME</i> <i>PACKET</i>. Open <i>VOLUME</i> and use the secrets in <i>PACKET</i> to make <i>VOLUME</i> accessible again, prompting the user if necessary (e.g. by letting the user enter a new passphrase).  </dd> 
<dt><b>--setup-volume</b></dt> 
<dd>Expects operands <i>VOLUME PACKET</i> <i>NAME</i>. Open <i>VOLUME</i> and use the secrets in <i>PACKET</i> to set up <i>VOLUME</i> for use of the decrypted data as <i>NAME</i>. <p>Currently <i>NAME</i> is a name of a dm-crypt volume, and this operation makes the decrypted volume available as <b>/dev/mapper/</b><i>NAME</i>.</p> <p>This operation should not permanently alter <i>VOLUME</i> (e.g. by adding a new passphrase); the user can of course access and modify the decrypted volume, modifying <i>VOLUME</i> in the process.</p>  </dd> 
<dt><b>--reencrypt</b></dt> 
<dd>Expects operand <i>PACKET</i>. Open <i>PACKET</i>, decrypting it if necessary, and store the information in one or more new output packets.  </dd> 
<dt><b>--dump</b></dt> 
<dd>Expects operand <i>PACKET</i>. Open <i>PACKET</i>, decrypting it if necessary, and output the contents of <i>PACKET</i>. The secrets are not output by default.  </dd> 
<dt><b>--secrets</b></dt> 
<dd>Expects operand <i>PACKET</i>. Open <i>PACKET</i>, decrypting it if necessary, and output secrets contained in <i>PACKET</i>.  </dd> 
<dt><b>--help</b></dt> 
<dd>Show usage information.  </dd> 
<dt><b>--version</b></dt> 
<dd>Show version of <b>volume_key</b>.  </dd>
</dl>
<p>The following options alter the behavior of the specified operation:</p>

<dl> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Run in batch mode. Read passwords and passphrases from standard input, each terminated by a NUL character. If a packet does not match a volume exactly, fail instead of prompting the user.  </dd> 
<dt><b>-d</b>, <b>--nss-dir</b> <i>DIR</i></dt> 
<dd>Use private keys in NSS database in <i>DIR</i> to decrypt public key-encrypted packets.  </dd> 
<dt><b>-o</b>, <b>--output</b> <i>PACKET</i></dt> 
<dd>Write the default secret to <i>PACKET</i>. <p>Which secret is the default depends on volume format: it should not be likely to expire, and it should allow restoring access to the volume using <b>--restore</b>.</p>  </dd> 
<dt><b>--output-data-encryption-key</b> <i>PACKET</i></dt> 
<dd>Write the data encryption key (the key directly used to encrypt the actual volume data) to <i>PACKET</i>.  </dd> 
<dt><b>--output-passphrase</b> <i>PACKET</i></dt> 
<dd>Write a passphrase that can be used to access the volume to <i>PACKET</i>.  </dd> 
<dt><b>--create-random-passphrase</b> <i>PACKET</i></dt> 
<dd>Generate a random alphanumeric passphrase, add it to <i>VOLUME</i> (without affecting other passphrases) and store the random passphrase into <i>PACKET</i>.   </dd> 
<dt><b>-c</b>, <b>--certificate</b> <i>CERT</i></dt> 
<dd>Load a certificate from the file specified by <i>CERT</i> and encrypt all output packets using the public key contained in the certificate. If this option is not specified, all output packets are encrypted using a passphrase. <p>Note that <i>CERT</i> is a certificate file name, not a NSS certificate nickname.</p>  </dd> 
<dt><b>--output-format</b> <i>FORMAT</i></dt> 
<dd>Use <i>FORMAT</i> for all output packets. <i>FORMAT</i> can currently be one of <b>asymmetric</b> (use CMS to encrypt the whole packet, requires a certificate), <b>asymmetric_wrap_secret_only</b> (wrap only the secret, requires a certificate), <b>passphrase</b> (use GPG to encrypt the whole packet, requires a passphrase).  </dd> 
<dt><b>--unencrypted</b></dt> 
<dd>Only dump the unencrypted parts of the packet, if any, with <b>--dump</b>. Do not require any passphrase or private key access.  </dd> 
<dt><b>--with-secrets</b></dt> 
<dd>Include secrets in the output of <b>--dump</b>  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>volume_key</b> returns with exit status 0 on success, 1 on error.</p>
 <h2>NOTES</h2>
<p>The only currently supported volume format is LUKS.</p>
 <h2>EXAMPLE</h2>
<p>Typical usage of <b>volume_key</b> proceeds as follows. During system installation or soon after, back up the default secret of a volume, and add a system-specific random passphrase. Encrypt both using a certificate:</p>
<p><b>volume_key --save</b> <i>VOLUME</i> <b>-c</b> <i>CERT</i> <b>-o</b> <i>PACKET_DEFAULT</i> <b>--create-random-passphrase</b> <i>PACKET_PASSPHRASE</i></p><p>Store <i>PACKET_DEFAULT</i> and <i>PACKET_PASSPHRASE</i> outside of the computer.</p><p>If the user forgets a passphrase, and you can access the computer, decrypt <i>PACKET_DEFAULT</i> using the certificate private key (which should never leave a secure machine):</p>
<p><b>volume_key --reencrypt -d</b> <i>NSS_DB</i> <i>PACKET_DEFAULT</i> <b>-o</b> <i>PACKET_DEFAULT_PW</i></p><p>Then boot the computer (e.g. using a &quot;rescue mode&quot;), copy <i>PACKET_DEFAULT_PW</i> to it, and restore access to the volume:</p><p><b>volume_key --restore</b> <i>VOLUME PACKET_DEFAULT_PW</i></p>
<p>If the user forgets the passphrase, and you cannot access the computer, decrypt the backup passphrase:</p>
<p><b>volume_key --secrets</b> <i>PACKET_PASSPHRASE</i></p><p>and tell the backup passphrase to the user. (You can later generate a new backup passphrase.)</p>
