---
title: "Sisimai::ARF(3)"
name: "sisimai-arf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-arf/"
description: "\"Sisimai::ARF\" – Decoder class for detecting ARF: Abuse Feedback Reporting Format."
---

<p>&quot;Sisimai::ARF&quot; – Decoder class for detecting ARF: Abuse Feedback Reporting Format.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::ARF;
    my $v = Sisimai::ARF-&gt;inquire($header, $body);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::ARF&quot; is a decoder for email returned as a Feedback Loop report message.</p> <h2>FEEDBACK TYPES</h2>
<dl> 
<dt><b>abuse</b> spam or some other kind of email abuse</dt> 
 
<dt><b>fraud</b> Indicates some kind of fraud or phishing activity</dt> 
 
<dt><b>virus</b> report of a virus found in the originating message</dt> 
 
<dt><b>other</b> any other feedback that doesn't fit into other types</dt> 
 
<dt><b>not-spam</b> can be used to report an email message that was mistakenly marked as spam</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://tools.ietf.org/html/rfc5965&gt;</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2021,2023-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
