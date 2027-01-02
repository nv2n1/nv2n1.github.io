---
title: "profanity-rooms(1)"
name: "profanity-rooms"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-rooms/"
description: "/rooms – the Profanity /rooms command."
---

<p>/rooms – the Profanity /rooms command.</p>
 <h2>DESCRIPTION</h2>
<p>List the chat rooms available at the specified conference service. If no argument is supplied, the account preference 'muc.service' is used, 'conference.&lt;domain-part&gt;' by default. The filter argument only shows rooms that contain the provided text, case insensitive.</p>
 <h2>SYNOPSIS</h2>
<p>/rooms</p><p>/rooms filter &lt;text&gt;</p><p>/rooms service &lt;service&gt;</p><p>/rooms service &lt;service&gt; filter &lt;text&gt;</p><p>/rooms cache on|off|clear</p><h2>ARGUMENTS</h2>
<p><b>service &lt;service&gt;</b></p>
<p>The conference service to query.</p>
<p><b>filter &lt;text&gt;</b></p>
<p>The text to filter results by.</p>
<p><b>cache on|off</b></p>
<p>Enable or disable caching of rooms list response, enabled by default.</p>
<p><b>cache clear</b></p>
<p>Clear the rooms response cache if enabled.</p>
 <h2>EXAMPLES</h2>
<p>/rooms</p>

<p>/rooms filter development</p>

<p>/rooms service conference.jabber.org</p>

<p>/rooms service conference.jabber.org filter &quot;News Room&quot;</p>
