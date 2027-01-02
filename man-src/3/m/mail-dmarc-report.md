---
title: "Mail::DMARC::Report(3)"
name: "mail-dmarc-report"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report/"
description: "Mail::DMARC::Report – A DMARC report interface"
---

<p>Mail::DMARC::Report – A DMARC report interface</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>DESCRIPTION</h2>
<p>DMARC reports are information that a DMARC implementing Mail Transfer Agent (MTA) sends to Author Domains and also something that an Author Domain owner receives from other DMARC implementing MTAs. Mail::DMARC supports both roles, as a sender and a receiver.</p>
<p>There are two report types, aggregate and forensic.</p> <h2>Aggregate Reports</h2>
<p>See Mail::DMARC::Report::Aggregate</p> <h3>Forensic Reports</h3>
<p>TODO</p> <h3>Report Sender</h3>
<p>See Mail::DMARC::Report::Send</p>

<pre>    1. store reports
    2. bundle aggregated reports
    3. format report in XML
    4. gzip the XML
    5. deliver report to Author Domain
</pre> <h3>Report Receiver</h3>
<p>See Mail::DMARC::Report::Receive</p>

<pre>    1. accept reports via HTTP or SMTP
    2. parse the compressed XML message
    3. store the report
    4. present stored data
</pre> <h3>Verify External Destinations</h3>
<pre>  1.  Extract the host portion of the authority component of the URI.
       Call this the &quot;destination host&quot;.
   2.  Prepend the string &quot;_report._dmarc&quot;.
   3.  Prepend the domain name from which the policy was retrieved.
   4.  Query the DNS for a TXT record at the constructed name.  If the
       result of this request is a temporary DNS error of some kind
       (e.g., a timeout), the Mail Receiver MAY elect to temporarily
       fail the delivery so the verification test can be repeated later.
   5.  If the result includes no TXT resource records or multiple TXT
       resource records, a positive determination of the external
       reporting relationship cannot be made; stop.
   6.  Parse the result, if any, as a series of &quot;tag=value&quot; pairs, i.e.,
       the same overall format as the policy record.  In particular, the
       &quot;v=DMARC1&quot; tag is mandatory and MUST appear first in the list.
       If at least that tag is present and the record overall is
       syntactically valid per Section 6.3, then the external reporting
       arrangement was authorized by the destination ADMD.
   7.  If a &quot;rua&quot; or &quot;ruf&quot; tag is thus discovered, replace the
       corresponding value extracted from the domain's DMARC policy
       record with the one found in this record.  This permits the
       report receiver to override the report destination.  However, to
       prevent loops or indirect abuse, the overriding URI MUST use the
       same destination host from the first step.
</pre> <h2>ERROR REPORTS</h2>
<p>12.2.4. Error Reports</p>
<p>When a Mail Receiver is unable to complete delivery of a report via any of the URIs listed by the Domain Owner, the Mail Receiver SHOULD generate an error message. An attempt MUST be made to send this report to all listed &quot;mailto&quot; URIs and MAY also be sent to any or all other listed URIs.</p>
<p>The error report MUST be formatted per [MIME]. A text/plain part MUST be included that contains field-value pairs such as those found in Section 2 of [DSN]. The fields required, which may appear in any order, are:</p>
<p>Report-Date: A [MAIL]-formatted date expression indicating when the transport failure occurred.</p>
<p>Report-Domain: The domain-name about which the failed report was generated.</p>
<p>Report-ID: The Report-ID: that the report tried to use.</p>
<p>Report-Size: The size, in bytes, of the report that was unable to be <br/> sent. This MUST represent the number of bytes that the Mail <br/> Receiver attempted to send. Where more than one transport system <br/> was attempted, the sizes may be different; in such cases, separate <br/> error reports MUST be generated so that this value matches the <br/> actual attempt that was made. For example, a &quot;mailto&quot; error <br/> report would be sent to the &quot;mailto&quot; URIs with one size, while the <br/> &quot;https&quot; reports might be POSTed to those URIs with a different <br/> size, as they have different transport and encoding requirements.</p>
<p>Submitter: The domain-name representing the Mail Receiver that generated, but was unable to submit, the report.</p>
<p>Submitting-URI: The URI(s) to which the Mail Receiver tried, but failed, to submit the report.</p>
<p>An additional text/plain part MAY be included that gives a human- readable explanation of the above, and MAY also include a URI that can be used to seek assistance.</p>
<p>[NOTE: A more rigorous syntax specification, including ABNF and possible registration of a new media type, will be added here when more operational experience is acquired.]</p>  <h2>IODEF reports</h2>
<p>https://datatracker.ietf.org/doc/draft-kucherawy-dmarc-base/?include_text=1</p>
<p>Section 3.5 Out of Scope:</p>

<pre>    This first version of DMARC supports only a single reporting format.
</pre> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
