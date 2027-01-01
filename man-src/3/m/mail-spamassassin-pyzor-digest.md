---
title: "Mail::SpamAssassin::Pyzor::Digest(3)"
name: "mail-spamassassin-pyzor-digest"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-pyzor-digest/"
description: "Mail::SpamAssassin::Pyzor::Digest – Pyzor Digest module"
---

<p>Mail::SpamAssassin::Pyzor::Digest – Pyzor Digest module</p> <h2>SYNOPSIS</h2>
<pre><code>    my $digest = Mail::SpamAssassin::Pyzor::Digest::get( $mime_text );</code></pre><h2>DESCRIPTION</h2>
<p>A reimplementation of &lt;https://github.com/SpamExperts/pyzor/blob/master/pyzor/digest.py&gt;.</p> <h2>FUNCTIONS</h2> <h3>$hex = get( $MSG )</h3>
<p>This takes an email message in raw MIME text format (i.e., as saved in the standard mbox format) and returns the message's Pyzor digest in lower-case hexadecimal.</p>
<p>The output from this function should normally be identical to that of the &quot;pyzor&quot; script's &quot;digest&quot; command. It is suitable for use in Mail::SpamAssassin::Pyzor::Client's request methods.</p>
