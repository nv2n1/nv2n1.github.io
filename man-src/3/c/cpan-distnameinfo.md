---
title: "CPAN::DistnameInfo(3)"
name: "cpan-distnameinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-distnameinfo/"
description: "CPAN::DistnameInfo – Extract distribution name and version from a distribution filename"
---

<p>CPAN::DistnameInfo – Extract distribution name and version from a distribution filename</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pathname = "authors/id/G/GB/GBARR/CPAN-DistnameInfo-0.02.tar.gz";
  my $d = CPAN::DistnameInfo-&gt;new($pathname);
  my $dist      = $d-&gt;dist;      # "CPAN-DistnameInfo"
  my $version   = $d-&gt;version;   # "0.02"
  my $maturity  = $d-&gt;maturity;  # "released"
  my $filename  = $d-&gt;filename;  # "CPAN-DistnameInfo-0.02.tar.gz"
  my $cpanid    = $d-&gt;cpanid;    # "GBARR"
  my $distvname = $d-&gt;distvname; # "CPAN-DistnameInfo-0.02"
  my $extension = $d-&gt;extension; # "tar.gz"
  my $pathname  = $d-&gt;pathname;  # "authors/id/G/GB/GBARR/..."
  my %prop = $d-&gt;properties;</code></pre><h2>DESCRIPTION</h2>
<p>Many online services that are centered around CPAN attempt to associate multiple uploads by extracting a distribution name from the filename of the upload. For most distributions this is easy as they have used ExtUtils::MakeMaker or Module::Build to create the distribution, which results in a uniform name. But sadly not all uploads are created in this way.</p>
<p>&quot;CPAN::DistnameInfo&quot; uses heuristics that have been learnt by &lt;http://search.cpan.org/&gt; to extract the distribution name and version from filenames and also report if the version is to be treated as a developer release</p>
<p>The constructor takes a single pathname, returning an object with the following methods</p>
<dl> 
<dt>cpanid</dt> 
<dd>If the path given looked like a CPAN authors directory path, then this will be the the CPAN id of the author.</dd> 
<dt>dist</dt> 
<dd>The name of the distribution</dd> 
<dt>distvname</dt> 
<dd>The file name with any suffix and leading directory names removed</dd> 
<dt>filename</dt> 
<dd>If the path given looked like a CPAN authors directory path, then this will be the path to the file relative to the detected CPAN author directory. Otherwise it is the path that was passed in.</dd> 
<dt>maturity</dt> 
<dd>The maturity of the distribution. This will be either &quot;released&quot; or &quot;developer&quot;</dd> 
<dt>extension</dt> 
<dd>The extension of the distribution, often used to denote the archive type (e.g. 'tar.gz')</dd> 
<dt>pathname</dt> 
<dd>The pathname that was passed to the constructor when creating the object.</dd> 
<dt>properties</dt> 
<dd>This will return a list of key-value pairs, suitable for assigning to a hash, for the known properties.</dd> 
<dt>version</dt> 
<dd>The extracted version</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
