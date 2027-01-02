---
title: "URI::VersionRange::Util(3)"
name: "uri-versionrange-util"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-versionrange-util/"
description: "URI::VersionRange::Util – Utility for URI::VersionRange"
---

<p>URI::VersionRange::Util – Utility for URI::VersionRange</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::VersionRange::Util qw(native_range_to_vers);
  $vers = native_range_to_vers('npm', '~1.6.5 || &gt;=1.7.2'); # vers:npm/&gt;=1.6.5|&lt;1.7.0|&gt;=1.7.2</code></pre><h2>DESCRIPTION</h2>
<p>URL::VersionRange::Util is the utility package for URL::VersionRange.</p>
<dl> 
<dt>$string = native_range_to_vers($scheme, $native_range)</dt> 
<dd>Converts the specified native range string and returns the corresponding VERS string.  <pre>    $vers = native_range_to_vers('npm', '~1.6.5 || &gt;=1.7.2'); # vers:npm/&gt;=1.6.5|&lt;1.7.0|&gt;=1.7.2
    </pre> <p>Supported native range scheme:</p> </dd>
</dl> <dl> 
<dt>conan</dt> 
 
<dt>gem</dt> 
 
<dt>nginx</dt> 
 
<dt>npm</dt> 
 
<dt>nuget</dt> 
 
<dt>raku</dt> 
 
<dt>semver</dt> 

</dl> <p>For other schemes, &quot;native_range_to_vers&quot; will attempt to convert the native range string to a VERS string, but this may not work perfectly.</p> <h3>Version compare utility</h3>
<dl> 
<dt>$int = version_compare($scheme, $a, $b)</dt> 
 
<dt>$int = generic_version_compare($a, $b)</dt> 
 
<dt>$int = semver_version_compare($a, $b)</dt> 

</dl> <h3>Semver utility</h3>
<dl> 
<dt>$string = hash_to_semver(%hash)</dt> 
 
<dt>$bool = is_semver($string)</dt> 
 
<dt>$string = normalize_semver($string)</dt> 
 
<dt>%hash = parse_semver($string)</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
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
