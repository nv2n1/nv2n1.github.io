---
title: "Module::Install::PAR(3)"
name: "module-install-par"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-par/"
description: "Module::Install::PAR – Module::Install Support for PAR::Dist packages"
---

<p>Module::Install::PAR – Module::Install Support for PAR::Dist packages</p> <h2>SYNOPSIS</h2>
<p>To offer your users the possibility to install binaries if we cannot compile an XS version of the module, you could use this simplistic stub:</p><pre><code>    use inc::Module::Install;
    
    name            'Foo';
    all_from        'lib/Foo.pm';
    
    # Which CPAN directory do we fetch binaries from?
    par_base        'SMUELLER';
    
    unless ( can_xs ) {
        my $okay = extract_par( fetch_par );
        if (not $okay) {
            die "No compiler and no binary package found. Aborting.\n";
        }
    }
    
    WriteAll;</code></pre><h2>DESCRIPTION</h2>
<p>This module adds a couple of directives to Module::Install related to installing and creating PAR::Dist distributions.</p> <h3>par_base</h3>
<p>This directive sets the CPAN ID from whose CPAN directory to fetch binaries from. For example, you can choose to download binaries from http://www.cpan.org/authors/id/S/SM/SMUELLER/ or its ftp counterpart by writing:</p>

<pre>  par_base 'SMUELLER';
</pre>
<p>By default, the name of the file to fetch is generated from the distribution name, its version, your platform name and your perl version concatenated with dashes.</p>
<p>The directive, however, takes an optional second argument which specifies the name of the file to fetch. (Though &quot;par_base&quot; does not fetch files itself, see below.)</p>

<pre>  par_base 'SMUELLER', 'foo';
</pre>
<p>Once &quot;fetch_par&quot; is called, the file 'foo' will be downloaded from SMUELLER's CPAN directory. (It doesn't exist.)</p>
<p>The second argument could be used to fetch platform-agnostic binaries:</p>

<pre>  par_base 'SMUELLER', &quot;Some-Distribution-0.01.par&quot;;
</pre>
<p>(Documentation TODO: Use the previously defined distribution name and version in example.)</p> <h3>fetch_par</h3>
<p>Fetches the .par file previously referenced in the documentation of the &quot;par_base&quot; directive.</p>
<p>&quot;fetch_par&quot; can be used without arguments given the &quot;par_base&quot; directive was used before. It will return the name of the file it fetched.</p>
<p>If the first argument is an URL or a CPAN user ID, the file is fetched from that directory unless an URL has been previously set. (Read that again.)</p>
<p>If the second argument is a file name it is used as the name of the file to download.</p>
<p>If the file could not be fetched, a suitable error message about no package being available, yada yada yada, is printed. You can turn this off by specifying a true third argument.</p>

<pre>  # Try to fetch the package (see par_base) but
  # don't be verbose about failures
  my $file = fetch_par('', '', undef);
</pre> <h3>extract_par</h3>
<p>Takes the name of a PAR::Dist archive file as first argument. The 'blib/' directory of this archive is extracted and the 'pm_to_blib' is created.</p>
<p>Typical shorthand usage:</p>

<pre>  extract_par( fetch_par ) or die &quot;Could not install PAR::Dist archive.&quot;;
</pre> <h3>make_par</h3>
<p>This directive requires PAR::Dist (version 0.03 or up) on your system. (And checks that it is available before continuing.)</p>
<p>Creates a PAR::Dist archive from the 'blib/' subdirectory.</p>
<p>First argument must be the name of the PAR::Dist archive to create.</p>
<p>If your Makefile.PL has a &quot;par_base&quot; directive, the &quot;make par&quot; make target will be available. It uses this &quot;make_par&quot; directive internally, so on your development system, you can do this to create a .par binary archive for your platform:</p>

<pre>  perl Makefile.PL
  make
  make par
</pre> <h2>AUTHOR</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>With documentation from Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006. Audrey Tang.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
