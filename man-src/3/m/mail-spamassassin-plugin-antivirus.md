---
title: "Mail::SpamAssassin::Plugin::AntiVirus(3)"
name: "mail-spamassassin-plugin-antivirus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-antivirus/"
description: "AntiVirus – simple anti-virus tests"
---

<p>AntiVirus – simple anti-virus tests</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::AntiVirus
  body MICROSOFT_EXECUTABLE eval:check_microsoft_executable()
  body MIME_SUSPECT_NAME    eval:check_suspect_name()</code></pre><h2>DESCRIPTION</h2>
<p>The MICROSOFT_EXECUTABLE rule works by checking for 3 possibilities in the message in any application/* or text/* part in the message:</p>
<dl> 
<dt>- in text parts, look for a uuencoded executable start string</dt> 
 
<dt>- in application parts, look for filenames ending in an executable extension</dt> 
 
<dt>- in application parts, look for a base64 encoded executable start string</dt> 

</dl>
