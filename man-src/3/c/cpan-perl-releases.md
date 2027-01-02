---
title: "CPAN::Perl::Releases(3)"
name: "cpan-perl-releases"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-perl-releases/"
description: "CPAN::Perl::Releases – Mapping Perl releases on CPAN to the location of the tarballs"
---

<p>CPAN::Perl::Releases – Mapping Perl releases on CPAN to the location of the tarballs</p> <h2>VERSION</h2>
<p>version 5.20260803</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Perl::Releases qw[perl_tarballs];
  my $perl = '5.14.0';
  my $hashref = perl_tarballs( $perl );
  print "Location: ", $_, "\n" for values %{ $hashref };</code></pre><h2>DESCRIPTION</h2>
<p>CPAN::Perl::Releases is a module that contains the mappings of all &quot;perl&quot; releases that have been uploaded to CPAN to the &quot;authors/id/&quot; path that the tarballs reside in.</p>
<p>This is static data, but newer versions of this module will be made available as new releases of &quot;perl&quot; are uploaded to CPAN.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;perl_tarballs&quot;</dt> 
<dd>Takes one parameter, a &quot;perl&quot; version to search for. Returns an hashref on success or &quot;undef&quot; otherwise. <p>The returned hashref will have a key/value for each type of tarball. A key of &quot;tar.gz&quot; indicates the location of a gzipped tar file and &quot;tar.bz2&quot; of a bzip2'd tar file. The values will be the relative path under &quot;authors/id/&quot; on CPAN where the indicated tarball will be located.</p>  <pre>  perl_tarballs( '5.14.0' );
  Returns a hashref like:
  {
    &quot;tar.bz2&quot; =&gt; &quot;J/JE/JESSE/perl-5.14.0.tar.bz2&quot;,
    &quot;tar.gz&quot; =&gt; &quot;J/JE/JESSE/perl-5.14.0.tar.gz&quot;
  }
    </pre> <p>Not all &quot;perl&quot; releases had &quot;tar.bz2&quot;, but only a &quot;tar.gz&quot;.</p> <p>Perl tarballs may also be compressed using &quot;xz&quot; and therefore have a &quot;tar.xz&quot; entry.</p> </dd> 
<dt>&quot;perl_versions&quot;</dt> 
<dd>Returns the list of all the perl versions supported by the module in ascending order. &quot;TRIAL&quot; and &quot;RC&quot; will be lower than an actual release.</dd> 
<dt>&quot;perl_pumpkins&quot;</dt> 
<dd>Returns a sorted list of all PAUSE IDs of Perl pumpkins.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://www.cpan.org/src/5.0/&gt;</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Chris Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
