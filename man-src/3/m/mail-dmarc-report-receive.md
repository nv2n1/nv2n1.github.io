---
title: "Mail::DMARC::Report::Receive(3)"
name: "mail-dmarc-report-receive"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-receive/"
description: "Mail::DMARC::Report::Receive – process incoming DMARC reports"
---

<p>Mail::DMARC::Report::Receive – process incoming DMARC reports</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>DESCRIPTION</h2>
<p>Receive DMARC reports and save them to the report store/database.</p> <h2>METHODS</h2> <h3>from_imap, from_file, from_mbox</h3>
<p>These methods are called by dmarc_receive program, which has its own documentation and usage instructions.</p>
<p>&quot;from_file&quot; accepts a file path and auto-detects the file type:</p>
<ul> <li><b>gzip</b> (magic bytes &quot;\x1f\x8b&quot;) - decompresses with IO::Uncompress::Gunzip and parses as XML</li> <li><b>zip</b> (magic bytes &quot;PK\x03\x04&quot;) - decompresses with IO::Uncompress::Unzip and parses as XML</li> <li><b>XML</b> (content starting with &quot;&lt;&quot;) - parses directly</li> <li><b>email message</b> - falls back to passing the file to from_email_simple</li>
</ul>
<p>&quot;from_imap&quot; and &quot;from_mbox&quot; accept a message (or list of messages) and create an Email::Simple object from each, passing that object to from_email_simple.</p> <h3>from_email_simple</h3>
<p>Accepts an Email::Simple message object. Returns the type of DMARC report detected or undef if no DMARC report was detected.</p>
<p>When forensic reports are detected, no further processing is done.</p>
<p>When an aggregate report is detected, the report details are extracted from the message body as well as the Subject field/header and attachment metadata.</p>
<p>Parsing of the Subject and MIME metadata is necessary because the 2013 draft DMARC specification does not REQUIRE the envelope_to domain name to be included in the XML report. For example, the only way to <b>know</b> that the email which generated this particular report was sent to hotmail.com is to extract the envelope_to domain from the message metadata (Org Name=Microsoft, hotmail.com is not in the XML). So far, every messsage I have seen has had the envelope_to domain in one location or the other.</p>
<p>To extract messages from the message body, the MIME attachments are decompressed and passed to handle_body.</p> <h3>handle_body</h3>
<p>Accepts a XML message, parsing it with XML::LibXML and XPath expressions. The parsed data is stored in a Mail::DMARC::Report object. When the parsing is complete, the report object is saved to the report store.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
