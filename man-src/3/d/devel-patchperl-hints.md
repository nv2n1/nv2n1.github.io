---
title: "Devel::PatchPerl::Hints(3)"
name: "devel-patchperl-hints"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-patchperl-hints/"
description: "Devel::PatchPerl::Hints – replacement 'hints' files"
---

<p>Devel::PatchPerl::Hints – replacement 'hints' files</p> <h2>VERSION</h2>
<p>version 2.14</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::PatchPerl::Hints;
  if ( my $content = Devel::PatchPerl::Hints-&gt;hint_file() ) {
    chmod 0644, 'hints/netbsd.sh' or die "$!";
    open my $hints, '&gt;', 'hints/netbsd.sh' or die "$!";
    print $hints $content;
    close $hints;
  }
  # Get a list of OS for which we have hints
  my @os = Devel::PatchPerl::Hints-&gt;hints();</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes there is a problem with Perls &quot;hints&quot; file for a particular perl port. This module provides fixed &quot;hints&quot; files encoded using &quot;MIME::Base64&quot;.</p> <h2>FUNCTION</h2>
<p>The function is exported, but has to implicitly imported into the requesting package.</p>

<pre>  use Devel::PatchPerl::Hints qw[hint_file];
</pre>
<p>It may also be called as a class method:</p>

<pre>  use Devel::PatchPerl::Hints;
  my $content = Devel::PatchPerl::Hints-&gt;hint_file();
</pre>
<dl> 
<dt>&quot;hint_file&quot;</dt> 
<dd>Takes an optional argument which is the OS name ( as would be returned by $^O ). By default it will use $^O. <p>In a scalar context, Will return the decoded content of the &quot;hints&quot; file suitable for writing straight to a file handle or undef list if there isn't an applicable &quot;hints&quot; file for the given or derived OS.</p> <p>If called in a list context, will return a list, the first item will be the name of the &quot;hints&quot; file that will need to be amended, the second item will be a string with the decoded content of the &quot;hints&quot; file suitable for writing straight to a file handle. Otherwise an empty list will be returned.</p> </dd> 
<dt>&quot;hints&quot;</dt> 
<dd>Takes no arguments, returns a list of OS names for which there are &quot;hints&quot; files.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Chris Williams and Marcus Holland-Moritz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
