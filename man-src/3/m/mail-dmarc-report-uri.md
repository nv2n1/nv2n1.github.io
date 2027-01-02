---
title: "Mail::DMARC::Report::URI(3)"
name: "mail-dmarc-report-uri"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-report-uri/"
description: "Mail::DMARC::Report::URI – a DMARC report URI"
---

<p>Mail::DMARC::Report::URI – a DMARC report URI</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::DMARC::URI;
  my $duri = Mail::DMARC::URI-&gt;new;
  my $uri_ref = $duri-&gt;parse('mailto:rua@example.com,mailto:rua@external.otherdomain.com');
  foreach my $u ( @$uri_ref ) {
      my $method = $u-&gt;{uri};
      my $max    = $u-&gt;{max_bytes};
      ... do some URI stuff ...
  };</code></pre><h2>DESCRIPTION</h2>
<p>defines a generic syntax for identifying a resource. The DMARC mechanism uses this as the format by which a Domain Owner specifies the destination for the two report types that are supported.</p>
<p>The place such URIs are specified (see Section 6.2) allows a list of these to be provided. A report is to be sent to each listed URI. Mail Receivers MAY impose a limit on the number of URIs that receive reports, but MUST support at least two. The list of URIs is separated by commas (ASCII 0x2C).</p>
<p>Each URI can have associated with it a maximum report size that may be sent to it. This is accomplished by appending an exclamation point (ASCII 0x21), followed by a maximum size indication, before a separating comma or terminating semi-colon.</p>
<p>Thus, a DMARC URI is a URI within which any commas or exclamation points are percent-encoded per [URI], followed by an OPTIONAL exclamation point and a maximum size specification, and, if there are additional reporting URIs in the list, a comma and the next URI.</p>
<p>For example, the URI &quot;mailto:reports@example.com!50m&quot; would request a report be sent via email to &quot;reports@example.com&quot; so long as the report payload does not exceed 50 megabytes.</p>
<p>A formal definition is provided in Section 6.3.</p> <h2>ABNF</h2>
<pre>  dmarc-uri = URI [ &quot;!&quot; 1*DIGIT [ &quot;k&quot; / &quot;m&quot; / &quot;g&quot; / &quot;t&quot; ] ]
            ; &quot;URI&quot; is imported from [URI]; commas (ASCII 0x2c)
            ; and exclamation points (ASCII 0x21) MUST be encoded
</pre>
<p>URI is imported from RFC 3986: https://www.ietf.org/rfc/rfc3986.txt</p>
<p>Only mailto, http, and https URIs are currently supported, examples:</p>

<pre>    https://www.ietf.org/rfc/rfc3986.txt
    mailto:John.Doe@example.com
</pre>
<p>With an optional size limit (see SIZE LIMIT).</p> <h2>SIZE LIMIT</h2>
<p>A size limitation in a dmarc-uri, if provided, is interpreted as a count of units followed by an OPTIONAL unit size (&quot;k&quot; for kilobytes, &quot;m&quot; for megabytes, &quot;g&quot; for gigabytes, &quot;t&quot; for terabytes). Without a unit, the number is presumed to be a basic byte count. Note that the units are considered to be powers of two; a kilobyte is 2^10, a megabyte is 2^20, etc.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
