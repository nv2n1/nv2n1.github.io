---
title: "URI::PackageURL::Util(3)"
name: "uri-packageurl-util"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-packageurl-util/"
description: "URI::PackageURL::Util – Utility for URI::PackageURL"
---

<p>URI::PackageURL::Util – Utility for URI::PackageURL</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::PackageURL::Util qw(purl_to_urls);
  $urls = purl_to_urls('pkg:cpan/GDT/URI-PackageURL@2.25');
  $filename = basename($urls-&gt;{download});
  $ua-&gt;mirror($urls-&gt;{download}, "/tmp/$filename");</code></pre><h2>DESCRIPTION</h2>
<p>URL::PackageURL::Util is the utility package for URL::PackageURL.</p> <h3>EXPORTED FUNCTIONS</h3>
<p><b><i>purl_types</i></b><i></i></p>

<pre>    use URI::PackageURL::Util qw(purl_types);
    @types = purl_types();
</pre>
<p>Return the list of known PURL types.</p>
<p><b><i>purl_to_urls</i></b><i></i></p>

<pre>    use URI::PackageURL::Util qw(purl_to_urls);
    $urls = purl_to_urls($purl_string // URI::PackageURL-&gt;new(...));
</pre>
<p>Converts the given Package URL string or URI::PackageURL instance and return the hash with &quot;repository&quot; and/or &quot;download&quot; URL.</p>
<p><b>NOTE</b>: This utility support few PURL types (&quot;bitbucket&quot;, &quot;cargo&quot;, &quot;composer&quot;, &quot;cpan&quot;, &quot;docker&quot;, &quot;gem&quot;, &quot;github&quot;, &quot;gitlab&quot;, &quot;luarocks&quot;, &quot;maven&quot;, &quot;npm&quot;, &quot;nuget&quot;, &quot;pypi&quot;).</p>

<pre>  +-----------+------------+--------------+
  | Type      | Repository | Download (*) |
  +-----------+------------+--------------|
  | bitbucket | YES        | YES          |
  | cargo     | YES        | YES          |
  | composer  | YES        | NO           |
  | cpan      | YES        | YES          |
  | docker    | YES        | NO           |
  | gem       | YES        | YES          |
  | generic   | NO         | YES (**)     |
  | github    | YES        | YES          |
  | gitlab    | YES        | YES          |
  | luarocks  | YES        | NO           |
  | maven     | YES        | YES          |
  | npm       | YES        | YES          |
  | nuget     | YES        | YES          |
  | pypi      | YES        | NO           |
  |-----------|------------|--------------+
</pre>
<p>(*) Only with <b>version</b> component (**) Only if <b>download_url</b> qualifier is provided</p>

<pre>  $urls = purl_to_urls('pkg:cpan/GDT/URI-PackageURL@2.25');
  print Dumper($urls);
  # $VAR1 = {
  #   'repository' =&gt; 'https://metacpan.org/release/GDT/URI-PackageURL-2.25',
  #   'download'   =&gt; 'http://www.cpan.org/authors/id/G/GD/GDT/URI-PackageURL-2.25.tar.gz'
  # };
</pre> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-URI-PackageURL/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-URI-PackageURL&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-URI-PackageURL.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2022-2026 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 523:</dt> 
<dd>=back without =over</dd>
</dl>
