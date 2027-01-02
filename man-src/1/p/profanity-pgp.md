---
title: "profanity-pgp(1)"
name: "profanity-pgp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-pgp/"
description: "/pgp – the Profanity /pgp command."
---

<p>/pgp – the Profanity /pgp command.</p>
 <h2>DESCRIPTION</h2>
<p>Open PGP commands to manage keys, and perform PGP encryption during chat sessions. See the /account command to set your own PGP key.</p>
 <h2>SYNOPSIS</h2>
<p>/pgp libver</p><p>/pgp keys</p><p>/pgp contacts</p><p>/pgp setkey &lt;contact&gt; &lt;keyid&gt;</p><p>/pgp start [&lt;contact&gt;]</p><p>/pgp end</p><p>/pgp log on|off|redact</p><p>/pgp char &lt;char&gt;</p><p>/pgp sendfile on|off</p><p>/pgp sendpub [&lt;contact&gt;]</p><h2>ARGUMENTS</h2>
<p><b>libver</b></p>
<p>Show which version of the libgpgme library is being used.</p>
<p><b>keys</b></p>
<p>List all keys known to the system.</p>
<p><b>contacts</b></p>
<p>Show contacts with assigned public keys.</p>
<p><b>setkey &lt;contact&gt; &lt;keyid&gt;</b></p>
<p>Manually associate a contact with a public key.</p>
<p><b>start [&lt;contact&gt;]</b></p>
<p>Start PGP encrypted chat, current contact will be used if not specified.</p>
<p><b>end</b></p>
<p>End PGP encrypted chat with the current recipient.</p>
<p><b>log on|off</b></p>
<p>Enable or disable plaintext logging of PGP encrypted messages.</p>
<p><b>log redact</b></p>
<p>Log PGP encrypted messages, but replace the contents with [redacted]. This is the default.</p>
<p><b>char &lt;char&gt;</b></p>
<p>Set the character to be displayed next to PGP encrypted messages.</p>
<p><b>sendfile on|off</b></p>
<p>Allow /sendfile to send unencrypted files while otherwise using PGP.</p>
<p><b>autoimport on|off</b></p>
<p>Autoimport PGP keys from messages.</p>
<p><b>sendpub [&lt;contact&gt;]</b></p>
<p>Sends a message to the current recipient with your PGP public key, current contact will be used if not specified.</p>
 <h2>EXAMPLES</h2>
<p>/pgp log off</p>

<p>/pgp setkey odin@valhalla.edda BA19CACE5A9592C5</p>

<p>/pgp start odin@valhalla.edda</p>

<p>/pgp end</p>

<p>/pgp char P</p>
