---
title: "Pandoc::Version(3)"
name: "pandoc-version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-version/"
description: "Pandoc::Version – version number of pandoc and its libraries"
---

<p>Pandoc::Version – version number of pandoc and its libraries</p> <h2>SYNOPSIS</h2>
<pre><code>  $version = Pandoc::Version-&gt;new("1.17.2");     # create version
  $version = bless [1,17,2], 'Pandoc::Version';  # equivalent
  "$version";       # stringify to "1.17.2"
  $version &gt; 1.9;   # compare
  $version-&gt;[0];    # major
  $version-&gt;[1];    # minor
  $version-&gt;match('1.17');   # true for 1.17, 1.17.x, 1.17.x.y...</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to store and compare version numbers of pandoc executable and Haskell libraries compiled into pandoc. A Pandoc::Version object is an array reference of one or more non-negative integer values.</p>
<p>In most cases there is no need to create Pandoc::Version objects by hand. Just use the instances returned by methods &quot;version&quot; and &quot;libs&quot; of module Pandoc and trust in overloading.</p> <h2>METHODS</h2> <h3>string</h3>
<p>Return a string representation of a version, for instance &quot;1.17.0.4&quot;. This method is automatically called by overloading in string context.</p> <h3>number</h3>
<p>Return a number representation of a version, for instance 1.017000004. This method is automatically called by overloading in number context.</p> <h3>cmp( $version )</h3>
<p>Compare two version numbers. This is method is used automatically by overloading to compare version objects with strings or numbers (operators &quot;eq&quot;, &quot;lt&quot;, &quot;le&quot;, &quot;ge&quot;, &quot;==&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&lt;=&quot;, and &quot;&gt;=&quot;).</p> <h3>match( $version )</h3>
<p>Return whether a version number matches another version number if cut to the same number of parts. For instance 1.2.3 matches 1, 1.2, and 1.2.3.</p> <h3>fulfills( $version_requirement )</h3>
<p>Return whether a version number fullfills a version requirement, such as &quot;!=1.16, &lt;=1.17&quot;. See &quot;Version Ranges&quot; in CPAN::Meta::Spec for possible values.</p> <h3>TO_JSON</h3>
<p>Return an array reference of the version number to serialize in JSON format.</p> <h2>SEE ALSO</h2>
<p>version is a similar module for Perl version numbers.</p>
<p>SemVer extends versions to Semantic Versioning as described at &lt;http://semver.org/&gt;.</p>
<p>Pandoc::Release to get information about and download pandoc releases.</p>
