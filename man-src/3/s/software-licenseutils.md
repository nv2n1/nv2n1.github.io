---
title: "Software::LicenseUtils(3)"
name: "software-licenseutils"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-licenseutils/"
description: "Software::LicenseUtils – little useful bits of code for licensey things"
---

<p>Software::LicenseUtils – little useful bits of code for licensey things</p> <h2>VERSION</h2>
<p>version 0.104007</p> <h2>PERL VERSION</h2>
<p>This module is part of CPAN toolchain, or is treated as such. As such, it follows the agreement of the Perl Toolchain Gang to require no newer version of perl than one released in the last ten years. This version may change by agreement of the Toolchain Gang, but for now is governed by the Lancaster Consensus &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/lancaster-consensus.md&gt; of 2013 and the Lyon Amendment of 2023 (described at the linked-to document).</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>guess_license_from_pod</h3>
<pre>  my @guesses = Software::LicenseUtils-&gt;guess_license_from_pod($pm_text);
</pre>
<p>Given text containing POD, like a .pm file, this method will attempt to guess at the license under which the code is available. This method will return either a list of Software::License classes names (as strings) or false.</p>
<p>This method looks for a POD heading like 'license', 'copyright', or 'legal'.</p>
<p>Calling this method in scalar context is a fatal error.</p> <h3>guess_license_from_meta</h3>
<pre>  my @guesses = Software::LicenseUtils-&gt;guess_license_from_meta($meta_str);
</pre>
<p>Given the content of the META.(yml|json) file found in a CPAN distribution, this method makes a guess as to which licenses may apply to the distribution. It will return a list of zero or more Software::License instances or classes.</p> <h3>guess_license_from_meta_key</h3>
<pre>  my @guesses = Software::LicenseUtils-&gt;guess_license_from_meta_key($key, $v);
</pre>
<p>This method returns zero or more Software::License classes known to use $key as their META key. If $v is supplied, it specifies whether to treat $key as a v1 or v2 meta entry. Any value other than 1 or 2 will raise an exception.</p> <h3>new_from_short_name</h3>
<pre>  my $license_object = Software::LicenseUtils-&gt;new_from_short_name( {
     short_name =&gt; 'GPL-1',
     holder =&gt; 'X. Ample'
  }) ;
</pre>
<p>Create a new Software::License object from the license specified with &quot;short_name&quot;. Known short license names are &quot;GPL-*&quot;, &quot;LGPL-*&quot; , &quot;Artistic&quot; and &quot;Artistic-*&quot;</p> <h3>new_from_spdx_expression</h3>
<pre>  my $license_object = Software::LicenseUtils-&gt;new_from_spdx_expression( {
     spdx_expression =&gt; 'MPL-2.0',
     holder =&gt; 'X. Ample'
  }) ;
</pre>
<p>Create a new Software::License object from the license specified with &quot;spdx_expression&quot;. Some licenses doesn't have an spdx identifier (for example Software::License::Perl_5), so you can pass spdx identifier but also expressions. Known spdx license identifiers are &quot;BSD&quot;, &quot;MPL-1.0&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
