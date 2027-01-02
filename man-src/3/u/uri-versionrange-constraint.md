---
title: "URI::VersionRange::Constraint(3)"
name: "uri-versionrange-constraint"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-versionrange-constraint/"
description: "URI::VersionRange::Constraint – Version Constraint for Version Range Specification"
---

<p>URI::VersionRange::Constraint – Version Constraint for Version Range Specification</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::VersionRange::Constraint;
  # OO-interface
  $constraint = URI::VersionRange::Constraint-&gt;new(
    comparator =&gt; '&gt;',
    version    =&gt; '2.00'
  );
  
  say $constraint; # &gt;2.00
  # Parse "vers" string
  $constraint = URI::VersionRange::Constraint-&gt;from_string('&gt;2.00');</code></pre><h2>DESCRIPTION</h2>
<p>A version range specifier (aka. &quot;vers&quot;) is a URI string using the &quot;vers&quot; URI-scheme with this syntax:</p>

<pre>    vers:&lt;versioning-scheme&gt;/&lt;version-constraint&gt;|&lt;version-constraint&gt;|...
</pre>
<p>&quot;vers&quot; is the URI-scheme and is an acronym for &quot;VErsion Range Specifier&quot;.</p>
<p>The pipe &quot;|&quot; is used as a simple separator between &quot;version-constraint&quot;. Each &quot;version-constraint&quot; in this pipe-separated list contains a comparator and a version:</p>

<pre>    &lt;comparator:version&gt;
</pre>
<p>This list of &quot;version-constraint&quot; are signposts in the version timeline of a package that specify version intervals.</p>
<p>A &quot;version&quot; satisfies a version range specifier if it is contained within any of the intervals defined by these &quot;version-constraint&quot;.</p>
<p>&lt;https://github.com/package-url/purl-spec&gt;</p> <h3>OBJECT-ORIENTED INTERFACE</h3>
<p><b><i>new</i></b><i></i></p>

<pre>    $constraint = URI::VersionRange::Constraint-&gt;new( comparator =&gt; STRING, version =&gt; STRING )
</pre>
<p>Create new <b>URI::VersionRange::Constraint</b> instance.</p>
<p><b><i>comparator</i></b><i></i></p>

<pre>    $constraint-&gt;comparator
</pre>
<p>Return the comparator.</p>
<p><b><i>version</i></b><i></i></p>

<pre>    $constraint-&gt;version
</pre>
<p>Return the version string.</p>
<p><b><i>to_string</i></b><i></i></p>

<pre>    $vers-&gt;to_string
</pre>
<p>Stringify &quot;vers&quot; components.</p>
<p><b><i>to_human_string</i></b><i></i></p>

<pre>    $vers-&gt;to_human_string
</pre>
<p>Convert the constraint into human-readable format.</p>

<pre>    $constraint = URI::VersionRange::Constraint-&gt;new(
        comparator =&gt; '&gt;=',
        version    =&gt; '2.10'
    );
    say $constraint-&gt;to_human_string; # greater than or equal 2.10
</pre>
<p><b><i>TO_JSON</i></b><i></i></p>

<pre>    $vers-&gt;TO_JSON
</pre>
<p>Helper method for JSON modules (JSON, JSON::PP, JSON::XS, Mojo::JSON, etc).</p>

<pre>    use Mojo::JSON qw(encode_json);
    say encode_json($constraint);  # {&quot;comparator&quot;:&quot;&gt;&quot;,&quot;version&quot;:&quot;2.00&quot;}
</pre>
<p><b><i>from_string</i></b><i></i></p>

<pre>    $vers = URI::VersionRange::Constraint-&gt;from_string($vers_string);
</pre>
<p>Converts the given &quot;constraint&quot; string to URI::VersionRange::Constraint object. Croaks on error.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
