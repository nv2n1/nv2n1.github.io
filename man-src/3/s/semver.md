---
title: "SemVer(3)"
name: "semver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semver/"
description: "SemVer – Use semantic version numbers"
---

<p>SemVer - Use semantic version numbers</p> <h2>Synopsis</h2>
<pre><code>  use SemVer; our $VERSION = SemVer-&gt;new('1.2.0-b1');</code></pre><h2>Description</h2>
<p>This module subclasses version to create semantic versions, as defined by the Semantic Versioning 2.0.0 Specification &lt;https://semver.org/spec/v2.0.0.html&gt;. The three salient points of the specification, for the purposes of version formatting, are:</p>
<dl> 
<dt>1.</dt> 
<dd>A normal version number MUST take the form X.Y.Z where X, Y, and Z are non-negative integers, and MUST NOT contain leading zeroes. X is the major version, Y is the minor version, and Z is the patch version. Each element MUST increase numerically. For instance: &quot;1.9.0 -&gt; 1.10.0 -&gt; 1.11.0&quot;.</dd> 
<dt>2.</dt> 
<dd>A pre-release version MAY be denoted by appending a hyphen and a series of dot separated identifiers immediately following the patch version. Identifiers MUST comprise only ASCII alphanumerics and hyphen &quot;[0-9A-Za-z-]&quot;. Identifiers MUST NOT be empty. Numeric identifiers MUST NOT include leading zeroes. Pre-release versions have a lower precedence than the associated normal version. A pre-release version indicates that the version is unstable and might not satisfy the intended compatibility requirements as denoted by its associated normal version: &quot;1.0.0-alpha, 1.0.0-alpha.1, 1.0.0-0.3.7, 1.0.0-x.7.z.92&quot;</dd> 
<dt>3.</dt> 
<dd>Build metadata MAY be denoted by appending a plus sign and a series of dot separated identifiers immediately following the patch or pre-release version. Identifiers MUST comprise only ASCII alphanumerics and hyphen &quot;[0-9A-Za-z-]&quot;. Identifiers MUST NOT be empty. Build metadata SHOULD be ignored when determining version precedence. Thus two versions that differ only in the build metadata, have the same precedence. Examples: &quot;1.0.0-alpha+001, 1.0.0+20130313144700, 1.0.0-beta+exp.sha.5114f85&quot;.</dd>
</dl> <h3>Usage</h3>
<p>For strict parsing of semantic version numbers, use the &quot;new()&quot; constructor. If you need something more flexible, use &quot;declare()&quot;. And if you need something more comparable with what version expects, try &quot;parse()&quot;. Compare how these constructors deal with various version strings (with values shown as returned by &quot;normal()&quot;:</p>

<pre>    Argument  | new      | declare     | parse
 -------------+----------+---------------------------
  '1.0.0'     | 1.0.0    | 1.0.0       | 1.0.0
  '5.5.2-b1'  | 5.5.2-b1 | 5.5.2-b1    | 5.5.2-b1
  '1.05.0'    | &lt;error&gt;  | 1.5.0       | 1.5.0
  '1.0'       | &lt;error&gt;  | 1.0.0       | 1.0.0
  '  012.2.2' | &lt;error&gt;  | 12.2.2      | 12.2.2
  '1.1'       | &lt;error&gt;  | 1.1.0       | 1.100.0
   1.1        | &lt;error&gt;  | 1.1.0       | 1.100.0
  '1.1.0+b1'  | 1.1.0+b1 | 1.1.0+b1    | 1.1.0+b1
  '1.1-b1'    | &lt;error&gt;  | 1.1.0-b1    | 1.100.0-b1
  '1.2.b1'    | &lt;error&gt;  | 1.2.0-b1    | 1.2.0-b1
  '9.0-beta4' | &lt;error&gt;  | 9.0.0-beta4 | 9.0.0-beta4
  '9'         | &lt;error&gt;  | 9.0.0       | 9.0.0
  '1-b'       | &lt;error&gt;  | 1.0.0-b     | 1.0.0-b
   0          | &lt;error&gt;  | 0.0.0       | 0.0.0
  '0-rc1'     | &lt;error&gt;  | 0.0.0-rc1   | 0.0.0-rc1
  '1.02_30'   | &lt;error&gt;  | 1.23.0      | 1.23.0
   1.02_30    | &lt;error&gt;  | 1.23.0      | 1.23.0
</pre>
<p>Note that, unlike in version, the &quot;declare&quot; and &quot;parse&quot; methods ignore underscores. That is, version strings with underscores are treated as decimal numbers. Hence, the last two examples yield exactly the same semantic versions.</p>
<p>As with version objects, the comparison and stringification operators are all overloaded, so that you can compare semantic versions. You can also compare semantic versions with version objects (but not the other way around, alas). Boolean operators are also overloaded, such that all semantic version objects except for those consisting only of zeros (ignoring prerelease and metadata) are considered true.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i></i><i>&quot;new&quot;</i><i></i></p>

<pre>  my $semver = SemVer-&gt;new('1.2.2');
</pre>
<p>Performs a validating parse of the version string and returns a new semantic version object. If the version string does not adhere to the semantic version specification an exception will be thrown. See &quot;declare&quot; and &quot;parse&quot; for more forgiving constructors.</p>
<p><i></i><i>&quot;declare&quot;</i><i></i></p>

<pre>  my $semver = SemVer-&gt;declare('1.2'); # 1.2.0
</pre>
<p>This parser strips out any underscores from the version string and passes it to to &quot;version&quot;'s &quot;declare&quot; constructor, which always creates dotted-integer version objects. This is the most flexible way to declare versions. Consider using it to normalize version strings.</p>
<p><i></i><i>&quot;parse&quot;</i><i></i></p>

<pre>  my $semver = SemVer-&gt;parse('1.2'); # 1.200.0
</pre>
<p>This parser dispatches to &quot;version&quot;'s &quot;parse&quot; constructor, which tries to be more flexible in how it converts simple decimal strings and numbers. Not really recommended, since it's treatment of decimals is quite different from the dotted-integer format of semantic version strings, and thus can lead to inconsistencies. Included only for proper compatibility with version.</p> <h3>Instance Methods</h3>
<p><i></i><i>&quot;normal&quot;</i><i></i></p>

<pre>  SemVer-&gt;declare('v1.2')-&gt;normal;       # 1.2.0
  SemVer-&gt;parse('1.2')-&gt;normal;          # 1.200.0
  SemVer-&gt;declare('1.02.0-b1')-&gt;normal;  # 1.2.0-b1
  SemVer-&gt;parse('1.02_30')-&gt;normal       # 1.230.0
  SemVer-&gt;parse(1.02_30)-&gt;normal         # 1.23.0
</pre>
<p>Returns a normalized representation of the version string. This string will always be a strictly-valid dotted-integer semantic version string suitable for passing to &quot;new()&quot;. Unlike version's &quot;normal&quot; method, there will be no leading &quot;v&quot;.</p>
<p><i></i><i>&quot;stringify&quot;</i><i></i></p>

<pre>  SemVer-&gt;declare('v1.2')-&gt;stringify;    # v1.2
  SemVer-&gt;parse('1.200')-&gt;stringify;     # v1.200
  SemVer-&gt;declare('1.2-r1')-&gt;stringify;  # v1.2-r1
  SemVer-&gt;parse(1.02_30)-&gt;stringify;     # v1.0230
  SemVer-&gt;parse(1.02_30)-&gt;stringify;     # v1.023
</pre>
<p>Returns a string that is as close to the original representation as possible. If the original representation was a numeric literal, it will be returned the way perl would normally represent it in a string. This method is used whenever a version object is interpolated into a string.</p>
<p><i></i><i>&quot;numify&quot;</i><i></i></p>
<p>Throws an exception. Semantic versions cannot be numified. Just don't go there.</p>
<p><i></i><i>&quot;is_alpha&quot;</i><i></i></p>

<pre>  my $is_alpha = $semver-&gt;is_alpha;
</pre>
<p>Returns true if a prerelease and/or metadata string is appended to the end of the version string. This also means that the version number is a &quot;special version&quot;, in the semantic versioning specification meaning of the phrase.</p>
<p><i></i><i>&quot;vbool&quot;</i><i></i></p>

<pre>  say &quot;Version $semver&quot; if $semver;
  say &quot;Not a $semver&quot; if !$semver;
</pre>
<p>Returns true for a non-zero semantic semantic version object, without regard to the prerelease or build metadata parts. Overloads boolean operations.</p>
<p><i></i><i>&quot;vcmp&quot;</i><i></i></p>
<p>Compares the semantic version object to another version object or string and returns 0 if they're the same, -1 if the invocant is smaller than the argument, and 1 if the invocant is greater than the argument.</p>
<p>Mostly you don't need to worry about this: Just use the comparison operators instead:</p>

<pre>  if ($semver &lt; $another_semver) {
      die &quot;Need $another_semver or higher&quot;;
  }
</pre>
<p>Note that in addition to comparing other semantic version objects, you can also compare regular version objects:</p>

<pre>  if ($semver &lt; $version) {
      die &quot;Need $version or higher&quot;;
  }
</pre>
<p>You can also pass in a version string. It will be turned into a semantic version object using &quot;declare&quot;. So if you're using numeric versions, you may or may not get what you want:</p>

<pre>  my $semver  = version::Semver-&gt;new('1.2.0');
  my $version = '1.2';
  my $bool    = $semver == $version; # true
</pre>
<p>If that's not what you want, pass the string to &quot;parse&quot; first:</p>

<pre>  my $semver  = Semver-&gt;new('1.2.0');
  my $version = Semver-&gt;parse('1.2'); # 1.200.0
  my $bool    = $semver == $version; # false
</pre> <h2>See Also</h2>
<ul> <li>Semantic Versioning Specification &lt;https://semver.org/&gt;.</li> <li>version</li> <li>version::AlphaBeta</li>
</ul> <h2>Support</h2>
<p>This module is managed in an open GitHub repository &lt;https://github.com/theory/semver/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/theory/semver.git&gt; and send patches!</p>
<p>Found a bug? Please post &lt;https://github.com/theory/semver/issues&gt; a report!</p> <h2>Acknowledgements</h2>
<p>Many thanks to version author John Peacock for his suggestions and debugging help.</p> <h2>Authors</h2>
<ul> <li>David E. Wheeler &lt;david@kineticode.com&gt;</li> <li>Johannes Kilian &lt;hoppfrosch@gmx.de&gt;</li>
</ul> <h2>Copyright and License</h2>
<p>Copyright (c) 2010-2020 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
