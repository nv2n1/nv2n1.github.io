---
title: "URI::PackageURL(3)"
name: "uri-packageurl"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-packageurl/"
description: "URI::PackageURL – Perl extension for PURL (Package URL)"
---

<p>URI::PackageURL – Perl extension for PURL (Package URL)</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::PackageURL;
  # OO-interface
  
  # Encode components in PURL string
  $purl = URI::PackageURL-&gt;new(
    type      =&gt; 'cpan',
    namespace =&gt; 'GDT',
    name      =&gt; 'URI-PackageURL',
    version   =&gt; '2.25'
  );
  
  say $purl; # pkg:cpan/GDT/URI-PackageURL@2.25
  # Parse a PURL string
  $purl = URI::PackageURL-&gt;from_string('pkg:cpan/GDT/URI-PackageURL@2.25');
  
  
  # use setter methods
  
  my $purl = URI::PackageURL-&gt;new(type =&gt; 'cpan', namespace =&gt; 'GDT', name =&gt; 'URI-PackageURL');
  say $purl; # pkg:cpan/GDT/URI-PackageURL
  say $purl-&gt;version; # undef
  $purl-&gt;version('2.25');
  say $purl; # pkg:cpan/GDT/URI-PackageURL@2.25
  say $purl-&gt;version; # 2.25
  
  
  # exported functions
  $purl = decode_purl('pkg:cpan/GDT/URI-PackageURL@2.25');
  say $purl-&gt;type;  # cpan
  $purl_string = encode_purl(type =&gt; cpan, namespace =&gt; 'GDT', name =&gt; 'URI-PackageURL', version =&gt; '2.25');
  say $purl_string; # pkg:cpan/GDT/URI-PackageURL@2.25
  
  
  # uses the legacy CPAN PURL type, to be used only for compatibility (will be removed in the future)
  
  $ENV{PURL_LEGACY_CPAN_TYPE} = 1;
  URI::PackageURL-&gt;new(type =&gt; 'cpan', name =&gt; 'URI::PackageURL');
  # alias
  $purl = PURL-&gt;new(
    type      =&gt; 'cpan',
    namespace =&gt; 'GDT',
    name      =&gt; 'URI-PackageURL',
    version   =&gt; '2.25'
  );
  $purl = PURL-&gt;from_string('pkg:cpan/GDT/URI-PackageURL');
  # clone
  $cloned = $purl-&gt;clone;
  $cloned-&gt;version('1.00');
  say $cloned; # pkg:cpan/GDT/URI-PackageURL@1.00
  say $purl;   # pkg:cpan/GDT/URI-PackageURL@2.25</code></pre><h2>DESCRIPTION</h2>
<p>This module converts PURL components to PURL string and vice versa.</p>
<p>A PURL (Package URL) is a URL string used to identify and locate a software package in a mostly universal and uniform way across programing languages, package managers, packaging conventions, tools, APIs and databases.</p>
<p>&lt;https://github.com/package-url/purl-spec&gt;</p>
<p>TC54 - Software and system transparency &lt;https://tc54.org/&gt;</p>
<p>ECMA-427 - Package-URL (PURL) specification &lt;https://ecma-international.org/publications-and-standards/standards/ecma-427/&gt;</p>
<p>A purl is a URL composed of seven components:</p>

<pre>    scheme:type/namespace/name@version?qualifiers#subpath
</pre>
<p>Components are separated by a specific character for unambiguous parsing.</p>
<p>The definition for each components is:</p>
<ul> <li>&quot;scheme&quot;: this is the URL scheme with the constant value of &quot;pkg&quot;. One of the primary reason for this single scheme is to facilitate the future official registration of the &quot;pkg&quot; scheme for package URLs. Required.</li> <li>&quot;type&quot;: the package &quot;type&quot; or package &quot;protocol&quot; such as cpan, maven, npm, nuget, gem, pypi, etc. Required.</li> <li>&quot;namespace&quot;: some name prefix such as a Maven groupid, a Docker image owner, a GitHub user or organization. Optional and type-specific.</li> <li>&quot;name&quot;: the name of the package. Required.</li> <li>&quot;version&quot;: the version of the package. Optional.</li> <li>&quot;qualifiers&quot;: extra qualifying data for a package such as an OS, architecture, a distro, etc. Optional and type-specific.</li> <li>&quot;subpath&quot;: extra subpath within a package, relative to the package root. Optional.</li>
</ul> <h3>CPAN PURL TYPE</h3>
<p>&quot;cpan&quot; is an official PURL type (&lt;https://github.com/package-url/purl-spec/blob/main/types-doc/cpan-definition.md&gt;)</p>
<ul> <li>The default repository is &quot;https://www.cpan.org/&quot;.</li> <li>The &quot;namespace&quot; is the CPAN id of the author/publisher. It MUST be written uppercase and is required.</li> <li>The &quot;name&quot; is the distribution name and is case sensitive. A distribution name MUST NOT contain the string &quot;::&quot;.</li> <li>The &quot;version&quot; is the distribution version.</li> <li>Optional qualifiers may include:</li>
</ul> <ul> <li>&quot;repository_url&quot;: CPAN/MetaCPAN/BackPAN/DarkPAN repository base URL (default is https://www.cpan.org)</li> <li>&quot;download_url&quot;: URL of package or distribution</li> <li>&quot;vcs_url&quot;: extra URL for a package version control system</li> <li>&quot;ext&quot;: file extension (default is tar.gz)</li>
</ul> 
<p><i>Examples</i></p>

<pre>    pkg:cpan/DROLSKY/DateTime@1.55
    pkg:cpan/GDT/URI-PackageURL
    pkg:cpan/OALDERS/libwww-perl@6.76
</pre>
<p><i>Legacy CPAN PURL type</i></p>
<p>Add &quot;PURL_LEGACY_CPAN_TYPE&quot; environment variable for use the legacy CPAN PURL type.</p>
<p><b>NOTE</b>: This is only to be used for compatibility purposes (it will be removed in the future).</p> <h3>FUNCTIONAL INTERFACE</h3>
<p>They are exported by default:</p>
<p><b><i>encode_purl</i></b><i></i></p>

<pre>    $purl_string = encode_purl(%purl_components)
</pre>
<p>Converts the given PURL components to PURL string. Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $purl_string = URI::PackageURL-&gt;new(%purl_components)-&gt;to_string;
</pre>
<p><b><i>decode_purl</i></b><i></i></p>

<pre>    $purl_components = decode_purl($purl_string)
</pre>
<p>Converts the given PURL string to PURL components. Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $purl = URI::PackageURL-&gt;from_string($purl_string);
</pre> <h3>OBJECT-ORIENTED INTERFACE</h3>
<p><b><i>new</i></b><i></i></p>

<pre>    $purl = URI::PackageURL-&gt;new(%components)
    $purl = PURL-&gt;new(%components)
</pre>
<p>Create new URI::PackageURL instance using provided PURL components (type, name, version, etc).</p>
<p>Disable PURL-type validation:</p>

<pre>    $purl = URI::PackageURL-&gt;new(validate =&gt; 0, ...);
</pre>
<p>Allowed parameters:</p>
<ul> <li>&quot;validate&quot;, Enable/Disable PURL-type validation (default: 1).</li> <li>&quot;type&quot;, PURL &quot;type&quot; component.</li> <li>&quot;namespace&quot;, PURL &quot;namespace&quot; component.</li> <li>&quot;name&quot;, PURL &quot;name&quot; component.</li> <li>&quot;version&quot;, PURL &quot;version&quot; component.</li> <li>&quot;qualifiers&quot;, PURL &quot;qualifiers&quot; component (default: &quot;{}&quot;).</li> <li>&quot;subpath&quot;, PURL &quot;subpath&quot; component.</li>
</ul>
<p><b><i>scheme</i></b><i></i></p>
<p>The scheme is a constant with the value &quot;pkg&quot;.</p>
<p><b><i>type</i></b><i></i></p>
<p>The package &quot;type&quot; or package &quot;protocol&quot; such as cpan, maven, npm, nuget, gem, pypi, etc.</p>
<p><b><i>namespace</i></b><i></i></p>
<p>Some name prefix such as a Maven groupid, a Docker image owner, a GitHub user or organization. Optional and type-specific.</p>
<p><b><i>name</i></b><i></i></p>
<p>The &quot;name&quot; of the package.</p>
<p><b><i>version</i></b><i></i></p>
<p>The &quot;version&quot; of the package.</p>
<p><b><i>qualifiers</i></b><i></i></p>
<p>Extra qualifying data for a package such as an OS, architecture, a distro, etc.</p>
<p><b><i>subpath</i></b><i></i></p>
<p>Extra subpath within a package, relative to the package root.</p>
<p><b><i>to_string</i></b><i></i></p>
<p>Stringify Package URL components.</p>
<p><b><i>to_urls</i></b><i></i></p>
<p>Return <b>download</b> and/or <b>repository</b> URLs.</p>
<p><b><i>download_url</i></b><i></i></p>
<p>Return <b>download</b> URL.</p>
<p>See &quot;purl_to_urls&quot; in URI::PackageURL::Util.</p>
<p><b><i>repository_url</i></b><i></i></p>
<p>Return <b>repository</b> URL.</p>
<p>See &quot;purl_to_urls&quot; in URI::PackageURL::Util.</p>
<p><b><i>to_hash</i></b><i></i></p>
<p>Turn PURL components into a hash reference.</p>
<p><b><i>definition</i></b><i></i></p>
<p>Return URI::PackageURL::Type instance.</p>
<p><b><i>clone</i></b><i></i></p>
<p>Clone PURL object.</p>

<pre>    $cloned = $purl-&gt;clone;
    $cloned-&gt;version('1.00');
    say $cloned; # pkg:cpan/GDT/URI-PackageURL@1.00
    say $purl;   # pkg:cpan/GDT/URI-PackageURL@2.25
</pre>
<p><b><i>TO_JSON</i></b><i></i></p>
<p>Helper method for JSON modules (JSON, JSON::PP, JSON::XS, Cpanel::JSON::XS, Mojo::JSON, etc).</p>

<pre>    use Mojo::JSON qw(encode_json);
    say encode_json($purl);
    # {
    #    &quot;name&quot; : &quot;URI-PackageURL&quot;,
    #    &quot;namespace&quot; : &quot;GDT&quot;,
    #    &quot;qualifiers&quot; : {},
    #    &quot;scheme&quot; : &quot;pkg&quot;,
    #    &quot;subpath&quot; : null,
    #    &quot;type&quot; : &quot;cpan&quot;,
    #    &quot;version&quot; : &quot;2.25&quot;
    # }
</pre>
<p><b><i>from_string</i></b><i></i></p>

<pre>    $purl = URI::PackageURL-&gt;from_string($purl_string);
    $purl = PURL-&gt;from_string($purl_string);
</pre>
<p>Converts the given PURL string to PURL components and return URI::PackageURL instance. Croaks on error.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
