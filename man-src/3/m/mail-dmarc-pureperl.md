---
title: "Mail::DMARC::PurePerl(3)"
name: "mail-dmarc-pureperl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-pureperl/"
description: "Mail::DMARC::PurePerl – Pure Perl implementation of DMARC"
---

<p>Mail::DMARC::PurePerl – Pure Perl implementation of DMARC</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>METHODS</h2> <h3>init</h3>
<p>Reset the Mail::DMARC object, preparing it for a fresh request.</p> <h3>validate</h3>
<p>This method does the following:</p>

<p>* check if the RFC5322.From domain exists (exists_in_dns)</p><p>* query DNS for a DMARC policy (discover_policy)</p>
<p>* check DKIM alignment (is_dkim_aligned)</p>
<p>* check SPF alignment (is_spf_aligned)</p>
<p>* determine DMARC alignment (is_aligned)</p>
<p>* calculate the <i>effective</i> DMARC policy</p>
<p>* apply the DMARC policy (see Mail::DMARC::Result)</p> <h3>discover_policy</h3>
<p>Query the DNS to determine if a DMARC policy exists. When the domain name in the email From header (header_from) is not an Organizational Domain (ex: www.example.com), an attempt is made to determine the O.D. using the Mozilla Public Suffix List. When the O.D. differs from the header_from, a second DNS query is sent to _dmarc.[O.D.].</p>
<p>If a DMARC DNS record is found, it is parsed as a Mail::DMARC::Policy object and returned.</p> <h3>is_aligned</h3>
<p>Determine if this message is DMARC aligned. To pass this test, the message must pass at least one of the alignment test (DKIM or SPF).</p> <h3>is_dkim_aligned</h3>
<p>Determine if a valid DKIM signature in the message is aligned with the message's From header domain. This match can be in strict (exact match) or relaxed (subdomains match) alignment.</p> <h3>is_spf_aligned</h3>
<p>Same as DKIM, but for SPF.</p> <h3>has_valid_reporting_uri</h3>
<p>Check for the presence of a valid reporting URI in the rua or ruf DMARC policy tags.</p> <h3>get_organizational_domain</h3>
<p>From the 2013 DMARC spec, section 4:</p>

<pre>  Organizational Domain: ..is the domain that was registered with a domain
  name registrar. Heuristics are used to determine this...
</pre> <h3>exists_in_dns</h3>
<p>Determine if a domain exists, reliably. The DMARC draft says:</p>

<pre>  9.6 If the RFC5322.From domain does not exist in the DNS, Mail Receivers
      SHOULD direct the receiving SMTP server to reject the message {R9}.
</pre>
<p>And in Appendix A.4:</p>

<pre>   A common practice among MTA operators, and indeed one documented in
   [ADSP], is a test to determine domain existence prior to any more
   expensive processing.  This is typically done by querying the DNS for
   MX, A or AAAA resource records for the name being evaluated, and
   assuming the domain is non-existent if it could be determined that no
   such records were published for that domain name.
   The original pre-standardization version of this protocol included a
   mandatory check of this nature.  It was ultimately removed, as the
   method's error rate was too high without substantial manual tuning
   and heuristic work.  There are indeed use cases this work needs to
   address where such a method would return a negative result about a
   domain for which reporting is desired, such as a registered domain
   name that never sends legitimate mail and thus has none of these
   records present in the DNS.
</pre>
<p>I went back to the ADSP (which led me to the ietf-dkim email list where some 'experts' failed to agree on The Right Way to test domain validity. They pointed out: MX records aren't mandatory, and A or AAAA aren't reliable.</p>
<p>Some experimentation proved both arguments in real world usage. This module tests for existence by searching for a MX, NS, A, or AAAA record. Since this search may be repeated for the Organizational Name, if the NS query fails, there is no delegation from the TLD. That has proven very reliable.</p> <h3>fetch_dmarc_record</h3>
<p>Query the DNS for the presence of a DMARC record at the header from domain name and the Organizational Domain name. Returns the discovered DNS record answers.</p> <h3>get_from_dom</h3>
<p>Returns the header_from attribute, if defined.</p>
<p>When header_from is not defined, crudely, and very quickly parse a From header and return the domain name (aka, the header_from domain).</p>
<p>The From header format is defined in RFC 822 and is very complex. The From header can contain multiple email addresses, each with different domains. This method returns the last one. If you want to handle this differently, parse the From header yourself and set header_from.</p> <h3>external_report</h3>
<p>Determine if a report URL is external. If the domain name portion of the URI is not the same as the domain where the DMARC record was discovered, the report address is considered external.</p> <h3>verify_external_reporting</h3>
<p><i>8.2. Verifying External Destinations</i></p>
<p>It is possible to specify destinations for the different reports that are outside the domain making the request. This is enabled to allow domains that do not have mail servers to request reports and have them go someplace that is able to receive and process them.</p>
<p>Without checks, this would allow a bad actor to publish a DMARC policy record that requests reports be sent to a victim address, and then send a large volume of mail that will fail both DKIM and SPF checks to a wide variety of destinations, which will in turn flood the victim with unwanted reports. Therefore, a verification mechanism is included.</p>
<p>When a Mail Receiver discovers a DMARC policy in the DNS, and the domain at which that record was discovered is not identical to the host part of the authority component of a [URI] specified in the &quot;rua&quot; or &quot;ruf&quot; tag, the following verification steps SHOULD be taken:</p>

<pre>  1.  Extract the host portion of the authority component of the URI.
      Call this the &quot;destination host&quot;.
  2.  Prepend the string &quot;_report._dmarc&quot;.
  3.  Prepend the domain name from which the policy was retrieved,
      after conversion to an A-label if needed.
  4.  Query the DNS for a TXT record at the constructed name.
  5.  For each record, parse the result...same overall format:
      &quot;v=DMARC1&quot; tag is mandatory and MUST appear first in the list.
  6.  If the result includes no TXT resource records...stop
  7.  If &gt; 1 TXT resource record remains, external reporting authorized
  8.  If a &quot;rua&quot; or &quot;ruf&quot; tag is discovered, replace the
      corresponding value with the one found in this record.
</pre>
<p>The overriding URI MUST use the same destination host from the first step.</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
