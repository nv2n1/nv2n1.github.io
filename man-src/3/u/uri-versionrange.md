---
title: "URI::VersionRange(3)"
name: "uri-versionrange"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-versionrange/"
description: "URI::VersionRange – Perl extension for VERS (Version Range Specifier)"
---

<p>URI::VersionRange – Perl extension for VERS (Version Range Specifier)</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::VersionRange;
  # OO-interface
  $vers = URI::VersionRange-&gt;new(
    scheme      =&gt; 'cpan',
    constraints =&gt; ['&gt;2.00']
  );
  
  say $vers; # vers:cpan/&gt;2.00
  if ($vers-&gt;contains('2.10')) {
    say "The version is in range";
  }
  # Parse "vers" string
  $vers = URI::VersionRange-&gt;from_string('vers:cpan/&gt;2.00|&lt;2.25');
  # exported functions
  $vers = decode_vers('vers:cpan/&gt;2.00|&lt;2.25');
  say $vers-&gt;scheme;  # cpan
  $vers_string = encode_vers(scheme =&gt; cpan, constraints =&gt; ['&gt;2.00']);
  say $vers_string; # vers:cpan/&gt;2.00
  # alias
  $vers = VERS-&gt;new(
    scheme      =&gt; 'cpan',
    constraints =&gt; ['&gt;2.00']
  );
  $vers = VERS-&gt;from_string('vers:cpan/&gt;2.00|&lt;2.25');</code></pre><h2>DESCRIPTION</h2>
<p>A version range specifier (VERS) is a URI string using the &quot;vers&quot; URI-scheme with this syntax:</p>

<pre>  vers:&lt;versioning-scheme&gt;/&lt;version-constraint&gt;|&lt;version-constraint&gt;|...
</pre>
<p>&quot;vers&quot; is the URI-scheme and is an acronym for &quot;VErsion Range Specifier&quot;.</p>
<p>The pipe &quot;|&quot; is used as a simple separator between &quot;version-constraint&quot;. Each &quot;version-constraint&quot; in this pipe-separated list contains a comparator and a version:</p>

<pre>  &lt;comparator:version&gt;
</pre>
<p>This list of &quot;version-constraint&quot; are signposts in the version timeline of a package that specify version intervals.</p>
<p>A &quot;version&quot; satisfies a version range specifier if it is contained within any of the intervals defined by these &quot;version-constraint&quot;.</p>
<p>&lt;https://github.com/package-url/vers-spec&gt;</p>
<p>TC54 - Software and system transparency &lt;https://tc54.org/&gt;</p> <h3>FUNCTIONAL INTERFACE</h3>
<p>They are exported by default:</p>
<p><b><i>encode_vers</i></b><i></i></p>

<pre>    $vers_string = encode_vers(%params);
</pre>
<p>Converts the given &quot;vers&quot; components to &quot;vers&quot; string. Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $vers_string = URI::VersionRange-&gt;new(%params)-&gt;to_string;
</pre>
<p><b><i>decode_vers</i></b><i></i></p>

<pre>    $vers = decode_vers($vers_string);
</pre>
<p>Converts the given &quot;vers&quot; string to URI::VersionRange object. Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $vers = URI::VersionRange-&gt;from_string($vers_string);
</pre> <h3>OBJECT-ORIENTED INTERFACE</h3>
<p><b><i>new</i></b><i></i></p>

<pre>    $vers = URI::VersionRange-&gt;new( scheme =&gt; STRING, constraints =&gt; ARRAY )
    $vers = VERS-&gt;new( scheme =&gt; STRING, constraints =&gt; ARRAY )
</pre>
<p>Create new URI::VersionRange instance using provided VERS components (scheme, constraints).</p>
<p><b><i>scheme</i></b><i></i></p>

<pre>    $vers-&gt;scheme
</pre>
<p>By convention the versioning scheme should be the same as the URI::PackageURL package &quot;type&quot; for a given package ecosystem.</p>
<p><b><i>constraints</i></b><i></i></p>

<pre>    $vers-&gt;constraints
</pre>
<p>&quot;constraints&quot; is ARRAY of URI::VersionRange::Constraint object.</p>
<p><b><i>contains</i></b><i></i></p>

<pre>    $vers-&gt;contains($version)
</pre>
<p>Check if a version is contained within a range</p>

<pre>    my $vers = URI::VersionRange::from_string('vers:cpan/&gt;2.00|&lt;2.25');
    if ($vers-&gt;contains('2.10')) {
        say &quot;The version is in range&quot;;
    }
</pre>
<p>See URI::VersionRange::Version.</p>
<p><b><i>constraint_contains</i></b><i></i></p>

<pre>    $vers-&gt;constraint_contains
</pre>
<p>Check if a version is contained within a specific constraint.</p>
<p>See URI::VersionRange::Version.</p>
<p><b><i>to_hash</i></b><i></i></p>

<pre>    $vers-&gt;to_hash
</pre>
<p>Turn VERS components into a hash reference.</p>
<p><b><i>to_string</i></b><i></i></p>

<pre>    $vers-&gt;to_string
</pre>
<p>Stringify VERS components.</p>
<p><b><i>TO_JSON</i></b><i></i></p>

<pre>    $vers-&gt;TO_JSON
</pre>
<p>Helper method for JSON modules (JSON, JSON::PP, JSON::XS, Mojo::JSON, etc).</p>

<pre>    use Mojo::JSON qw(encode_json);
    say encode_json($vers);
    # {
    #   &quot;constraints&quot;: [
    #     {
    #       &quot;comparator&quot;: &quot;&gt;&quot;,
    #       &quot;version&quot;: &quot;2.00&quot;
    #     },
    #     {
    #       &quot;comparator&quot;: &quot;&lt;&quot;,
    #       &quot;version&quot;: &quot;2.25&quot;
    #     }
    #   ],
    #   &quot;scheme&quot;: &quot;cpan&quot;
    # }
</pre>
<p><b><i>from_string</i></b><i></i></p>

<pre>    $vers = URI::VersionRange-&gt;from_string($vers_string);
    $vers = VERS-&gt;from_string($vers_string);
</pre>
<p>Converts the given &quot;vers&quot; string to VERS components and return URI::VersionRange instance. Croaks on error.</p>
<p><b><i>from_native</i></b><i></i></p>
<p>Converts the specified native range string using &quot;native_range_to_vers&quot; and returns and return URI::VersionRange instance.</p>

<pre>    $vers = URI::VersionRange-&gt;from_native('npm', '~1.6.5 || &gt;=1.7.2');
</pre>
<p>Supported native range scheme:</p>
<dl> 
<dt>conan</dt> 
 
<dt>gem</dt> 
 
<dt>nginx</dt> 
 
<dt>npm</dt> 
 
<dt>nuget</dt> 
 
<dt>raku</dt> 
 
<dt>semver</dt> 

</dl>
<p>For other schemes, &quot;native_range_to_vers&quot; will attempt to convert the native range string to a VERS string, but this may not work perfectly.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
