---
title: "profanity-otr(1)"
name: "profanity-otr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-otr/"
description: "/otr – the Profanity /otr command."
---

<p>/otr – the Profanity /otr command.</p>
 <h2>DESCRIPTION</h2>
<p>Off The Record (OTR) commands to manage keys, and perform OTR encryption during chat sessions.</p>
 <h2>SYNOPSIS</h2>
<p>/otr libver</p><p>/otr gen</p><p>/otr myfp|theirfp</p><p>/otr start [&lt;contact&gt;]</p><p>/otr end</p><p>/otr trust|untrust</p><p>/otr secret &lt;secret&gt;</p><p>/otr question &lt;question&gt; &lt;answer&gt;</p><p>/otr answer &lt;answer&gt;</p><p>/otr policy manual|opportunistic|always [&lt;contact&gt;]</p><p>/otr log on|off|redact</p><p>/otr char &lt;char&gt;</p><p>/otr sendfile on|off</p><h2>ARGUMENTS</h2>
<p><b>libver</b></p>
<p>Show which version of the libotr library is being used.</p>
<p><b>gen</b></p>
<p>Generate your private key.</p>
<p><b>myfp</b></p>
<p>Show your fingerprint.</p>
<p><b>theirfp</b></p>
<p>Show contacts fingerprint.</p>
<p><b>start [&lt;contact&gt;]</b></p>
<p>Start an OTR session with contact, or current recipient if omitted.</p>
<p><b>end</b></p>
<p>End the current OTR session.</p>
<p><b>trust|untrust</b></p>
<p>Indicate whether or not you trust the contact's fingerprint.</p>
<p><b>secret &lt;secret&gt;</b></p>
<p>Verify a contact's identity using a shared secret.</p>
<p><b>question &lt;question&gt; &lt;answer&gt;</b></p>
<p>Verify a contact's identity using a question and expected answer.</p>
<p><b>answer &lt;answer&gt;</b></p>
<p>Respond to a question answer verification request with your answer.</p>
<p><b>policy manual</b></p>
<p>Set the global OTR policy to manual, OTR sessions must be started manually.</p>
<p><b>policy manual &lt;contact&gt;</b></p>
<p>Set the OTR policy to manual for a specific contact.</p>
<p><b>policy opportunistic</b></p>
<p>Set the global OTR policy to opportunistic, an OTR session will be attempted upon starting a conversation.</p>
<p><b>policy opportunistic &lt;contact&gt;</b></p>
<p>Set the OTR policy to opportunistic for a specific contact.</p>
<p><b>policy always</b></p>
<p>Set the global OTR policy to always, an error will be displayed if an OTR session cannot be initiated upon starting a conversation.</p>
<p><b>policy always &lt;contact&gt;</b></p>
<p>Set the OTR policy to always for a specific contact.</p>
<p><b>log on|off</b></p>
<p>Enable or disable plaintext logging of OTR encrypted messages.</p>
<p><b>log redact</b></p>
<p>Log OTR encrypted messages, but replace the contents with [redacted].</p>
<p><b>char &lt;char&gt;</b></p>
<p>Set the character to be displayed next to OTR encrypted messages.</p>
<p><b>sendfile on|off</b></p>
<p>Allow /sendfile to send unencrypted files while in an OTR session.</p>
 <h2>EXAMPLES</h2>
<p>/otr log off</p>

<p>/otr policy manual</p>

<p>/otr policy opportunistic odin@valhalla.edda</p>

<p>/otr gen</p>

<p>/otr start odin@valhalla.edda</p>

<p>/otr myfp</p>

<p>/otr theirfp</p>

<p>/otr question &quot;What is the name of my rabbit?&quot; fiffi</p>

<p>/otr end</p>

<p>/otr char *</p>
