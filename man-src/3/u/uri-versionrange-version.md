---
title: "URI::VersionRange::Version(3)"
name: "uri-versionrange-version"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-versionrange-version/"
description: "URI::VersionRange::Version – Version scheme helper class"
---

<p>URI::VersionRange::Version – Version scheme helper class</p> <h2>SYNOPSIS</h2>
<pre><code>  package URI::VersionRange::Scheme::generic {
      use Version::libversion::XS qw(version_compare2);
      use parent 'URI::VersionRange::Version';
      use overload ('cmp' =&gt; \&amp;compare, '&lt;=&gt;' =&gt; \&amp;compare, fallback =&gt; 1);
      sub compare {
          my ($left, $right) = @_;
          return version_compare2($left-&gt;[0], $right-&gt;[0]);
      }
  }
  my $vers = URI::VersionRange-&gt;from_string('vers:generic/&gt;v1.00|!=v2.10|&lt;=v3.00');
  if ($vers-&gt;contains('v2.50')) {
    # do stuff
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for the version scheme helper.</p> <h3>OBJECT-ORIENTED INTERFACE</h3>
<p><b><i>new</i></b><i></i></p>

<pre>    $v = URI::VersionRange::Version-&gt;new( $value )
</pre>
<p>Create new <b>URI::VersionRange::Version</b> instance using provided version &quot;value&quot;.</p>
<p><b><i>compare</i></b><i></i></p>

<pre>    $v-&gt;compare
</pre>
<p>Compare the version</p>
<p><b><i>from_native</i></b><i></i></p>

<pre>    $v-&gt;from_native( $native_range )
</pre>
<p>Convert the native range of the scheme into a VERS string.</p>
<p><b><i>load</i></b><i></i></p>

<pre>    $class = URI::VersionRange::Version-&gt;load( $scheme )
</pre>
<p>Load scheme class.</p> <h3>HOW TO CREATE A NEW SCHEME COMPARATOR CLASS</h3>
<ul> <li>Create a new package using the naming convention &quot;URI::VersionRange::Scheme::&lt;scheme&gt;&quot; by extending URI::VersionRange::Version.</li> <li>Implements the &quot;compare($left, $right)&quot; subroutine with the algorithm required by the &quot;scheme&quot;. <p>$left and $right arguments of &quot;compare&quot; are &quot;ARRAY&quot; and have as their first element the value of the version to be compared.</p> </li> <li>overload '&lt;=&gt;' and &quot;cmp&quot; operators using &quot;compare&quot; subroutine (MANDATORY)</li> <li>Implement the &quot;from_native($self, $native)&quot; subroutine to convert the native range of the scheme into a VERS string</li>
</ul>
<p>This is an example that implements a comparator for the &quot;generic&quot; scheme using Version::libversion::XS module:</p>

<pre>  package URI::VersionRange::Scheme::generic {
      use Version::libversion::XS;
      use parent 'URI::VersionRange::Version';
      use overload ('cmp' =&gt; \&amp;compare, '&lt;=&gt;' =&gt; \&amp;compare, fallback =&gt; 1);
      sub compare {
          my ($left, $right) = @_;
          return version_compare2($left-&gt;[0], $right-&gt;[0]);
      }
  }
</pre>
<p>This is an another example for the &quot;rpm&quot; scheme using RPM4 module:</p>

<pre>  package URI::VersionRange::Scheme::rpm {
      use RPM4;
      use parent 'URI::VersionRange::Version';
      use overload ('cmp' =&gt; \&amp;compare, '&lt;=&gt;' =&gt; \&amp;compare, fallback =&gt; 1);
      sub compare {
          my ($left, $right) = @_;
          return rpmvercmp($left-&gt;[0], $right-&gt;[0]);
      }
  }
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
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
