---
title: "Mail::SpamAssassin::Message::Metadata(3)"
name: "mail-spamassassin-message-metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-message-metadata/"
description: "Mail::SpamAssassin::Message::Metadata – extract metadata from a message"
---

<p>Mail::SpamAssassin::Message::Metadata – extract metadata from a message</p> <h2>DESCRIPTION</h2>
<p>This class is tasked with extracting &quot;metadata&quot; from messages for use as Bayes tokens, fodder for eval tests, or other rules. Metadata is supplemental data inferred from the message, like the examples below.</p>
<p>It is held in two forms:</p>
<p>1. as name-value pairs of strings, presented in mail header format. For <br/> example, &quot;X-Languages&quot; =&gt; &quot;en&quot;. This is the general form for simple <br/> metadata that's useful as Bayes tokens, can be added to marked-up <br/> messages using &quot;add_header&quot;, etc., such as the trusted-relay inference <br/> and language detection.</p>
<p>2. as more complex data structures on the $msg-&gt;{metadata} object. This <br/> is the form used for metadata like the HTML parse data, which is stored <br/> there for access by eval rule code. Because it's not simple strings, <br/> it's not added as a Bayes token by default (Bayes needs simple strings).</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 

</dl>
