---
title: "Parse::CPAN::Packages(3)"
name: "parse-cpan-packages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-cpan-packages/"
description: "Parse::CPAN::Packages – Parse 02packages.details.txt.gz"
---

<p>Parse::CPAN::Packages – Parse 02packages.details.txt.gz</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parse::CPAN::Packages;
  # must have downloaded
  my $p = Parse::CPAN::Packages-&gt;new("02packages.details.txt.gz");
  # either a filename as above or pass in the contents of the file
  # (uncompressed)
  my $p = Parse::CPAN::Packages-&gt;new($packages_details_contents);
  my $m = $p-&gt;package("Acme::Colour");
  # $m is a Parse::CPAN::Packages::Package object
  print $m-&gt;package, "\n";   # Acme::Colour
  print $m-&gt;version, "\n";   # 1.00
  my $d = $m-&gt;distribution();
  # $d is a Parse::CPAN::Packages::Distribution object
  print $d-&gt;prefix, "\n";    # L/LB/LBROCARD/Acme-Colour-1.00.tar.gz
  print $d-&gt;dist, "\n";      # Acme-Colour
  print $d-&gt;version, "\n";   # 1.00
  print $d-&gt;maturity, "\n";  # released
  print $d-&gt;filename, "\n";  # Acme-Colour-1.00.tar.gz
  print $d-&gt;cpanid, "\n";    # LBROCARD
  print $d-&gt;distvname, "\n"; # Acme-Colour-1.00
  # all the package objects
  my @packages = $p-&gt;packages;
  # all the distribution objects
  my @distributions = $p-&gt;distributions;
  # the latest distribution
  $d = $p-&gt;latest_distribution("Acme-Colour");
  is($d-&gt;prefix, "L/LB/LBROCARD/Acme-Colour-1.00.tar.gz");
  is($d-&gt;version, "1.00");
  # all the latest distributions
  my @distributions = $p-&gt;latest_distributions;</code></pre><h2>DESCRIPTION</h2>
<p>The Comprehensive Perl Archive Network (CPAN) is a very useful collection of Perl code. It has several indices of the files that it hosts, including a file named &quot;02packages.details.txt.gz&quot; in the &quot;modules&quot; directory. This file contains lots of useful information and this module provides a simple interface to the data contained within.</p>
<p>In a future release Parse::CPAN::Packages::Package and Parse::CPAN::Packages::Distribution might have more information.</p> <h3>Methods</h3>
<dl> 
<dt>new</dt> 
<dd>Creates a new instance from a details file. <p>The constructor can be passed either the path to the &quot;02packages.details.txt.gz&quot; file, a path to an ungzipped version of this file, or a scalar containing the entire uncompressed contents of the file.</p> <p>Note that this module does not concern itself with downloading this file. You should do this yourself. For example:</p>  <pre>   use LWP::Simple qw(get);
   my $data = get(&quot;http://www.cpan.org/modules/02packages.details.txt.gz&quot;);
   my $p = Parse::CPAN::Packages-&gt;new($data);
    </pre> <p>If you have a configured CPAN, then there's usually already a cached file available:</p>  <pre>   use CPAN;
   $CPAN::Be_Silent = 1;
   CPAN::HandleConfig-&gt;load;
   my $file = $CPAN::Config-&gt;{keep_source_where} . &quot;/modules/02packages.details.txt.gz&quot;;
   my $p = Parse::CPAN::Packages-&gt;new($file);
    </pre> </dd> 
<dt>package($packagename)</dt> 
<dd>Returns a &quot;Parse::CPAN::Packages::Package&quot; that represents the named package.  <pre>  my $p = Parse::CPAN::Packages-&gt;new($gzfilename);
  my $package = $p-&gt;package(&quot;Acme::Colour&quot;);
    </pre> </dd> 
<dt><b>packages()</b></dt> 
<dd>Returns a list of <b>Parse::CPAN::Packages::Package</b> objects representing all the packages that were extracted from the file.</dd> 
<dt><b>package_count()</b></dt> 
<dd>Returns the number of packages stored.</dd> 
<dt>distribution($filename)</dt> 
<dd>Returns a <b>Parse::CPAN::Packages::Distribution</b> object that represents the filename passed:  <pre>  my $p = Parse::CPAN::Packages-&gt;new($gzfilename);
  my $dist = $p-&gt;distribution('L/LB/LBROCARD/Acme-Colour-1.00.tar.gz');
    </pre> </dd> 
<dt><b>distributions()</b></dt> 
<dd>Returns a list of <b>Parse::CPAN::Packages::Distribution</b> objects representing all the known distributions.</dd> 
<dt><b>distribution_count()</b></dt> 
<dd>Returns the number of distributions stored.</dd> 
<dt>latest_distribution($distname)</dt> 
<dd>Returns the &quot;Parse::CPAN::Packages::Distribution&quot; object that represents the latest distribution for the named disribution passed, that is to say it returns the distribution that has the highest version number (as determined by version.pm or number comparison if that fails):  <pre>  my $p = Parse::CPAN::Packages-&gt;new($gzfilename);
  my $dist = $p-&gt;distribution('Acme-Color');
    </pre> </dd> 
<dt><b>latest_distrbutions()</b></dt> 
<dd>Returns a list of <b>Parse::CPAN::Packages::Distribution</b> objects representing all the latest distributions.</dd> 
<dt><b>latest_distribution_count()</b></dt> 
<dd>Returns the number of distributions stored.</dd>
</dl> <h3>Preamble Methods</h3>
<p>These methods return the information from the preamble at the start of the file. They return undef if for any reason no matching preamble line was found.</p>
<dl> 
<dt><b>file()</b></dt> 
 
<dt><b>url()</b></dt> 
 
<dt><b>description()</b></dt> 
 
<dt><b>columns()</b></dt> 
 
<dt><b>intended_for()</b></dt> 
 
<dt><b>written_by()</b></dt> 
 
<dt><b>line_count()</b></dt> 
 
<dt><b>last_updated()</b></dt> 

</dl> <h3>Addtional Methods</h3>
<p>These are additional methods that you may find useful.</p>
<dl> 
<dt>parse($filename)</dt> 
<dd>Parses the filename. Works in a similar fashion to the the constructor (i.e. you can pass it a filename for a compressed/1uncompressed file, a uncompressed scalar containing the file. You can also pass nothing to indicate to load the compressed file from the current working directory.) <p>Note that each time this function is run the packages and distribtions found will be &quot;added&quot; to the current list of packages.</p> </dd> 
<dt>add_quick($package_name, $package_version, $prefix)</dt> 
<dd>Quick way of adding a new package and distribution.</dd> 
<dt>add_package($package_obj)</dt> 
<dd>Adds a package. Note that you'll probably want to add the corrisponding distribution for that package too (it's not done automatically.)</dd> 
<dt>add_distribution($distribution_obj)</dt> 
<dd>Adds a distribution. Note that you'll probably want to add the corresponding packages for that distribution too (it's not done automatically.)</dd> 
<dt>distribution_from_prefix($prefix)</dt> 
<dd>Returns a distribution given a prefix.</dd> 
<dt>latest_distributions</dt> 
<dd>Returns all the latest distributions:  <pre>  my @distributions = $p-&gt;latest_distributions;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-9, Leon Brocard</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>This module leaks memory as packages hold distributions and distributions hold packages. No attempt has been made to fix this as it's not anticpated that this will be used in long running programs that will dispose of the objects once created.</p>
<p>The old interface for &quot;new&quot; where if you passed no arguments it would look for a &quot;02packages.details.txt.gz&quot; in your current directory is no longer supported.</p> <h2>TODO</h2>
<p>delete_* methods. merge_into method. Documentation for other modules.</p> <h2>SEE ALSO</h2>
<p>CPAN::DistInfoname, Parse::CPAN::Packages::Writer.</p>
