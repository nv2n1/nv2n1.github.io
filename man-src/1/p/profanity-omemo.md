---
title: "profanity-omemo(1)"
name: "profanity-omemo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-omemo/"
description: "/omemo – the Profanity /omemo command."
---

<p>/omemo – the Profanity /omemo command.</p>
 <h2>DESCRIPTION</h2>
<p>OMEMO commands to manage keys, and perform encryption during chat sessions. The title bar will show the OMEMO session status: [OMEMO][trusted] - All active devices for the contact are trusted. [OMEMO][untrusted] - One or more active devices for the contact are untrusted.</p>

 <h2>SYNOPSIS</h2>
<p>/omemo gen</p><p>/omemo log on|off|redact</p><p>/omemo start [&lt;contact&gt;]</p><p>/omemo trust [&lt;contact&gt;] &lt;fingerprint&gt;</p><p>/omemo end</p><p>/omemo fingerprint [&lt;contact&gt;]</p><p>/omemo char &lt;char&gt;</p><p>/omemo trustmode manual|firstusage|blind</p><p>/omemo policy manual|automatic|always</p><p>/omemo clear_device_list</p><p>/omemo qrcode</p><h2>ARGUMENTS</h2>
<p><b>gen</b></p>
<p>Generate OMEMO cryptographic materials for current account.</p>
<p><b>start [&lt;contact&gt;]</b></p>
<p>Start an OMEMO session with contact, or current recipient if omitted.</p>
<p><b>end</b></p>
<p>End the current OMEMO session.</p>
<p><b>log on|off</b></p>
<p>Enable or disable plaintext logging of OMEMO encrypted messages.</p>
<p><b>log redact</b></p>
<p>Log OMEMO encrypted messages, but replace the contents with [redacted].</p>
<p><b>trust [&lt;contact&gt;] &lt;fp&gt;</b></p>
<p>Trust a fingerprint for a contact, or current recipient if omitted. If all active devices are trusted, the title bar will show [trusted]. Otherwise, it will show [untrusted].</p>
<p><b>untrust [&lt;contact&gt;] &lt;fp&gt;</b></p>
<p>Untrust a fingerprint for a contact, or current recipient if omitted.</p>
<p><b>fingerprint [&lt;contact&gt;]</b></p>
<p>Show contact's fingerprints, or current recipient's if omitted.</p>
<p><b>char &lt;char&gt;</b></p>
<p>Set the character to be displayed next to OMEMO encrypted messages.</p>
<p><b>trustmode manual</b></p>
<p>Set the global OMEMO trust mode to manual, OMEMO keys has to be trusted manually.</p>
<p><b>trustmode firstusage</b></p>
<p>Set the global OMEMO trust mode to ToFu, first OMEMO keys trusted automatically.</p>
<p><b>trustmode blind</b></p>
<p>Set the global OMEMO trust mode to blind, ALL OMEMO keys trusted automatically.</p>
<p><b>policy manual</b></p>
<p>Set the global OMEMO policy to manual, OMEMO sessions must be started manually.</p>
<p><b>policy automatic</b></p>
<p>Set the global OMEMO policy to opportunistic, an OMEMO session will be attempted upon starting a conversation.</p>
<p><b>policy always</b></p>
<p>Set the global OMEMO policy to always, an error will be displayed if an OMEMO session cannot be initiated upon starting a conversation.</p>
<p><b>clear_device_list</b></p>
<p>Clear your own device list on server side. Each client will reannounce itself when connected back.</p>
<p><b>qrcode</b></p>
<p>Display QR code of your OMEMO fingerprint</p>
 <h2>EXAMPLES</h2>
<p>/omemo gen</p>

<p>/omemo start odin@valhalla.edda</p>

<p>/omemo trust c4f9c875-144d7a3b-0c4a05b6-ca3be51a-a037f329-0bd3ae62-07f99719-55559d2a</p>

<p>/omemo untrust loki@valhalla.edda c4f9c875-144d7a3b-0c4a05b6-ca3be51a-a037f329-0bd3ae62-07f99719-55559d2a</p>

<p>/omemo char *</p>
