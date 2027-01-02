---
title: "profanity-ox(1)"
name: "profanity-ox"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-ox/"
description: "/ox – the Profanity /ox command."
---

<p>/ox – the Profanity /ox command.</p>
 <h2>DESCRIPTION</h2>
<p>OpenPGP (OX) commands to manage keys, and perform OpenPGP encryption during chat sessions. Your OpenPGP key needs a user-id with your JID URI (xmpp:local@domain.tld). A key can be generated with &quot;gpg --quick-gen-key xmpp:local@domain.tld future-default default 3y&quot;. See man profanity-ox-setup for details on how to set up OX the first time.</p>
 <h2>SYNOPSIS</h2>
<p>/ox keys</p><p>/ox contacts</p><p>/ox start [&lt;contact&gt;]</p><p>/ox end</p><p>/ox log on|off|redact</p><p>/ox char &lt;char&gt;</p><p>/ox announce &lt;file&gt;</p><p>/ox discover &lt;jid&gt;</p><p>/ox request &lt;jid&gt; &lt;keyid&gt;</p><h2>ARGUMENTS</h2>
<p><b>keys</b></p>
<p>List all keys known to the system.</p>
<p><b>contacts</b></p>
<p>Show contacts with assigned public keys.</p>
<p><b>start [&lt;contact&gt;]</b></p>
<p>Start PGP encrypted chat, current contact will be used if not specified.</p>
<p><b>end</b></p>
<p>End PGP encrypted chat with the current recipient.</p>
<p><b>log on|off</b></p>
<p>Enable or disable plaintext logging of PGP encrypted messages.</p>
<p><b>log redact</b></p>
<p>Log PGP encrypted messages, but replace the contents with [redacted].</p>
<p><b>char &lt;char&gt;</b></p>
<p>Set the character to be displayed next to PGP encrypted messages.</p>
<p><b>announce &lt;file&gt;</b></p>
<p>Announce a public key by pushing it on the XMPP Server</p>
<p><b>discover &lt;jid&gt;</b></p>
<p>Discover public keys of a jid. The OpenPGP Key IDs will be displayed</p>
<p><b>request &lt;jid&gt; &lt;keyid&gt;</b></p>
<p>Request public key. See /ox discover to to get available key IDs.</p>
 <h2>EXAMPLES</h2>
<p>/ox log off</p>

<p>/ox start odin@valhalla.edda</p>

<p>/ox end</p>

<p>/ox char X</p>
