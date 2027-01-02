---
title: "gnunet-identity(1)"
name: "gnunet-identity"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-identity/"
description: "gnunet-identity – maintain (create, delete or list) or perform actions with egos"
---

<p><code>gnunet-identity</code> – maintain (create, delete or list) or perform actions with egos</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-identity</code></td> <td>[<code>-C</code> <var>NAME</var> | <code>--create=</code><var>NAME</var>] [<code>-D</code> <var>NAME</var> | <code>--delete=</code><var>NAME</var>] [<code>-d</code> | <code>--display</code>] [<code>-e</code> <var>NAME</var> | <code>--ego=</code><var>NAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-k</code> <var>PUBLIC_KEY</var> | <code>--key=</code><var>PUBLIC_KEY</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-p</code> | <code>--private-keys</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-R</code> <var>MESSAGE</var> | <code>--read=</code><var>MESSAGE</var>] [<code>-V</code> | <code>--verbose</code>] [<code>-W</code> <var>MESSAGE</var> | <code>--write=</code><var>MESSAGE</var>] [<code>-X</code> | <code>--eddsa</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-identity</code> is a tool for managing egos. An ego is the persona that controls a namespace. It is identical to a public-private ECC key pair.</p>
<p>gnunet-identity can be used to list all of the egos that were created locally, to create new egos, and to delete existing egos (the namespace will continue to exist, but it will be impossible to add additional data to it).</p>
<p>In addition, it is possible to encrypt and decrypt messages (arbitrary strings) using a given public key (for encryption) or ego (for decryption).</p>
<p>Creating a new ego requires using the <code>-C</code> option together with an identifier (name) that is to be used for the new ego. This identifier is only used locally for this peer and not shared with other peers. The options are as follows:</p>
<dl> 
<dt><code>-C</code> <var>NAME</var> | <code>--create=</code><var>NAME</var></dt> 
<dd>Creates a new ego with the given <var>NAME</var>.</dd> 
<dt><code>-D</code> <var>NAME</var> | <code>--delete=</code><var>NAME</var></dt> 
<dd>Delete the ego with the given <var>NAME</var>.</dd> 
<dt><code>-d</code> | <code>--display</code></dt> 
<dd>Display all of our egos.</dd> 
<dt><code>-e</code> <var>NAME</var> | <code>--ego=</code><var>NAME</var></dt> 
<dd>Perform &quot;set&quot; operation with the respective ego or restrict &quot;display&quot; operation to the respective ego.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-k</code> <var>PUBLIC_KEY</var> | <code>--key=</code><var>PUBLIC_KEY</var></dt> 
<dd>The public key to use for a message recipient. Use together with <code>-W</code>. The recipient can obtain the desired ego's public key using the &quot;display&quot; operation.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>Run in monitor mode, listing all ouf our egos until CTRL-C is pressed. Each ego is listed together with a unique pointer value; if egos are renamed, that pointer value remains the same, if egos are deleted, they are listed one more time with a name of &quot;&lt;null&gt;&quot;.</dd> 
<dt><code>-p</code> | <code>--private-keys</code></dt> 
<dd>Print the private keys (in Crockford Base32 encoding), and not just the public keys. The second column shows the public key, the third column shows the private key.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Be quiet, in particular outputs only the public key when listing egos.</dd> 
<dt><code>-R</code> <var>MESSAGE</var> | <code>--read=</code><var>MESSAGE</var></dt> 
<dd>Decrypt (read) a message using the respective ego private key. Use together with <code>-e</code>. The message consists of an ephemeral key and the ciphertext, separated by a dot. Such messages can be created with <code>-W</code>.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose, in particular outputs the public key of freshly created egos.</dd> 
<dt><code>-W</code> <var>MESSAGE</var> | <code>--write=</code><var>MESSAGE</var></dt> 
<dd>Encrypt (write) the given message for the identity given with <code>-k</code>. The output contains an ephemeral message public key and the message separated by a dot. The entire line needs to be transferred to the recipient, who can use <code>-R</code> to decrypt the message.</dd> 
<dt><code>-X</code> | <code>--eddsa</code></dt> 
<dd>Use EdDSA instead of ECDSA.</dd>
</dl> <h2>FILES</h2>
<p>~/.local/share/gnunet/identity/egos Directory where the egos are stored by default</p> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-namestore(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
