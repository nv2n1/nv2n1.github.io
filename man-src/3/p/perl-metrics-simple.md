---
title: "Perl::Metrics::Simple(3)"
name: "perl-metrics-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-metrics-simple/"
description: "Perl::Metrics::Simple – Count packages, subs, lines, etc. of many files."
---

<p>Perl::Metrics::Simple – Count packages, subs, lines, etc. of many files.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perl::Metrics::Simple;
  my $analyzer = Perl::Metrics::Simple-&gt;new;
  my $analysis = $analyzer-&gt;analyze_files(@paths, @refs_to_file_contents);
  $file_count    = $analysis-&gt;file_count;
  $package_count = $analysis-&gt;package_count;
  $sub_count     = $analysis-&gt;sub_count;
  $lines         = $analysis-&gt;lines;
  $main_stats    = $analysis-&gt;main_stats;
  $file_stats    = $analysis-&gt;file_stats;</code></pre><h2>DESCRIPTION</h2>
<p><b>Perl::Metrics::Simple</b> provides just enough methods to run static analysis of one or many Perl files and obtain a few metrics: packages, subroutines, lines of code, and an approximation of cyclomatic (mccabe) complexity for the subroutines and the &quot;main&quot; portion of the code.</p>
<p><b>Perl::Metrics::Simple</b> is far simpler than Perl::Metrics.</p>
<p>Installs a script called <b>countperl</b>.</p> <h2>USAGE</h2>
<p>See the <i>countperl</i> script (included with this distribution) for a simple example of usage.</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<p>Takes no arguments and returns a new Perl::Metrics::Simple object.</p> <h3>is_perl_file</h3>
<p>Takes a path and returns true if the target is a Perl file.</p> <h2>OBJECT METHODS</h2> <h3>analyze_files( @paths, @refs_to_file_contents )</h3>
<p>Takes an array of files and or directory paths, and/or SCALAR refs to file contents and returns an Perl::Metrics::Simple::Analysis object.</p> <h3>find_files( @directories_and_files )</h3>
<p>Uses <i>list_perl_files</i> to find all the readable Perl files and returns a reference to a (possibly empty) list of paths.</p> <h3>list_perl_files</h3>
<p>Takes a list of one or more paths and returns an alphabetically sorted list of only the perl files. Uses <i>is_perl_file</i> so may throw an exception if a file is unreadable.</p> <h3>is_perl_file($path)</h3>
<p>Takes a path to a file and returns true if the file appears to be a Perl file, otherwise returns false.</p>
<p>If the file name does not match any of @Perl::Metrics::Simple::PERL_FILE_SUFFIXES then the file is opened for reading and the first line examined for a a Perl 'shebang' line. An exception is thrown if the file cannot be opened in this case.</p> <h3>should_be_skipped($path)</h3>
<p>Returns true if the <i>path</i> should be skipped when looking for Perl files. Currently skips <i>.svn</i>, <i>CVS</i>, and <i>_darcs</i> directories.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>See: http://rt.cpan.org/NoAuth/Bugs.html?Dist=Perl-Metrics-Simple</p> <h2>SUPPORT</h2>
<p>Via CPAN:</p> <h3>Disussion Forum</h3>
<p>http://www.cpanforum.com/dist/Perl-Metrics-Simple</p> <h3>Bug Reports</h3>
<p>http://rt.cpan.org/NoAuth/Bugs.html?Dist=Perl-Metrics-Simple</p> <h2>AUTHOR</h2>
<pre>    Matisse Enzer
    CPAN ID: MATISSE
    Eigenstate Consulting, LLC
    matisse@eigenstate.net
    http://www.eigenstate.net/
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2021 by Eigenstate Consulting, LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>The <i>countperl</i> script included with this distribution.</dt> 
 
<dt>PPI</dt> 
 
<dt>Perl::Critic</dt> 
 
<dt>Perl::Metrics</dt> 
 
<dt>http://en.wikipedia.org/wiki/Cyclomatic_complexity</dt> 

</dl>
