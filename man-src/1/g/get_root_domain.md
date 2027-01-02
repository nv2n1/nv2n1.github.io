---
title: "get_root_domain(1)"
name: "get_root_domain"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get_root_domain/"
description: "get_root_domain – Retrieve suffix info from a domain using Domain::PublicSuffix"
---

<p>get_root_domain – Retrieve suffix info from a domain using Domain::PublicSuffix</p> <h2>DESCRIPTION</h2>
<p>The get_root_domain utility uses Domain::PublicSuffix to get the root or suffix for a fully qualified domain name. Given a FQDN, this utility will output the &quot;root domain&quot;, and the suffix and TLD used to calculate that root domain.</p>
<dl> 
<dt>•</dt> 
<dd>Public Info Site: <p>&lt;http://publicsuffix.org/&gt;</p> </dd>
</dl> <h2>SYNOPSIS</h2>
<pre><code>get_root_domain &lt;domainname&gt;</code></pre><h2>EXAMPLE USAGE</h2>
<p>$ get_root_domain www.google.com
<br/> Domain: www.google.com
<br/> Root Domain: google.com
<br/> Suffix: com
<br/> TLD: com</p><p>$ get_root_domain www.google.co.uk <br/> Domain: www.google.co.uk <br/> Root Domain: google.co.uk <br/> Suffix: co.uk <br/> TLD: uk</p> <h2>RETURN VALUES</h2>
<p>Returns 0 if a successful lookup is done, non-zero otherwise.</p> <h2>SEE ALSO</h2>
<p><b>Domain::PublicSuffix</b>(3pm)</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-domain-publicsuffix at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Domain-PublicSuffix&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
