---
title: "dmarc_lookup(1)"
name: "dmarc_lookup"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmarc_lookup/"
description: "dmarc_lookup – look up DMARC policy for a domain"
---

<p>dmarc_lookup – look up DMARC policy for a domain</p> <h2>SYNOPSIS</h2>
<pre><code>   dmarc_lookup example.com [ --verbose ]</code></pre><h2>DESCRIPTION</h2>
<p>Query the DNS for a DMARC policy for a (sub)domain. Displays any found results as the DNS record as a perl object. In the simplest case, where the domain name in the email From header matches the <i>Organizational Domain</i>, this is roughly equivalent to the following commands:</p>

<pre>    dig +short _dmarc.example.com TXT
    print $_-&gt;txtdata.&quot;\n&quot;
      for Net::DNS::Resolver-&gt;new(dnsrch=&gt;0)-&gt;send('_dmarc.example.com','TXT')-&gt;answer;
</pre>
<p>When the domain name in the email From header (header_from) is not an Organizational Domain (ex: www.example.com), an attempt is made to determine the O.D. using the Mozilla Public Suffix List. When the O.D. differs from the header_from, a second DNS query is sent to _dmarc.[O.D.].</p> <h2>EXAMPLES</h2>
<p>A DMARC record in DNS format looks like this:</p>
<p>v=DMARC1; p=reject; adkim=s; aspf=s; rua=mailto:dmarc@example.com; pct=100;</p>
<p>DMARC records are stored as TXT resource records in the DNS, at _dmarc.example.com.</p>
<p>Other ways to retrieve a DMARC record for a domain are:</p> <h2>SEE ALSO</h2>
<p>Mail::DMARC::Policy</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul>
