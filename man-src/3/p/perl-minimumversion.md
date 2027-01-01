---
title: "Perl::MinimumVersion(3)"
name: "perl-minimumversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-minimumversion/"
description: "Perl::MinimumVersion – Find a minimum required version of perl for Perl code"
---

<p>Perl::MinimumVersion – Find a minimum required version of perl for Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create the version checking object
  $object = Perl::MinimumVersion-&gt;new( $filename );
  $object = Perl::MinimumVersion-&gt;new( \$source  );
  $object = Perl::MinimumVersion-&gt;new( $ppi_document );
  # Find the minimum version
  $version = $object-&gt;minimum_version;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Perl::MinimumVersion&quot; takes Perl source code and calculates the minimum version of perl required to be able to run it. Because it is based on PPI, it can do this without having to actually load the code.</p>
<p>Currently it tests both the syntax of your code, and the use of explicit version dependencies such as &quot;require 5.008&quot;.</p>
<p>Future plans are to also add support for tracing module dependencies.</p>
<p>Using &quot;Perl::MinimumVersion&quot; is dead simple, the synopsis pretty much covers it.</p>
<p>The distribution comes with a script called perlver, which is the easiest way to run &quot;Perl::MinimumVersion&quot; on your code:</p>

<pre> % perlver lib/Foo/Bar.pm
</pre>
<p>See the documentation for perlver for more details.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  # Create the version checking object
  $object = Perl::MinimumVersion-&gt;new( $filename );
  $object = Perl::MinimumVersion-&gt;new( \$source  );
  $object = Perl::MinimumVersion-&gt;new( $ppi_document );
</pre>
<p>The &quot;new&quot; constructor creates a new version checking object for a PPI::Document. You can also provide the document to be read as a file name, or as a &quot;SCALAR&quot; reference containing the code.</p>
<p>Returns a new &quot;Perl::MinimumVersion&quot; object, or &quot;undef&quot; on error.</p> <h3>Document</h3>
<p>The &quot;Document&quot; accessor can be used to get the PPI::Document object back out of the version checker.</p> <h3>minimum_version</h3>
<p>The &quot;minimum_version&quot; method is the primary method for finding the minimum perl version required based on &quot;all&quot; factors in the document.</p>
<p>At the present time, this is just syntax and explicit version checks, as Perl::Depends is not yet completed.</p>
<p>Returns a version object, or &quot;undef&quot; on error.</p> <h3>minimum_explicit_version</h3>
<p>The &quot;minimum_explicit_version&quot; method checks through Perl code for the use of explicit version dependencies such as.</p>

<pre>  use 5.006;
  require 5.005_03;
</pre>
<p>Although there is almost always only one of these in a file, if more than one are found, the highest version dependency will be returned.</p>
<p>Returns a version object, false if no dependencies could be found, or &quot;undef&quot; on error.</p> <h3>minimum_syntax_version $limit</h3>
<p>The &quot;minimum_syntax_version&quot; method will explicitly test only the Document's syntax to determine it's minimum version, to the extent that this is possible.</p>
<p>It takes an optional parameter of a version object defining the lowest known current value. For example, if it is already known that it must be 5.006 or higher, then you can provide a param of qv(5.006) and the method will not run any of the tests below this version. This should provide dramatic speed improvements for large and/or complex documents.</p>
<p>The limitations of parsing Perl mean that this method may provide artificially low results, but should not artificially high results.</p>
<p>For example, if &quot;minimum_syntax_version&quot; returned 5.006, you can be confident it will not run on anything lower, although there is a chance that during actual execution it may use some untestable feature that creates a dependency on a higher version.</p>
<p>Returns a version object, false if no dependencies could be found, or &quot;undef&quot; on error.</p> <h3>minimum_external_version</h3>
<p><b>WARNING: This method has not been implemented. Any attempted use will throw</b> <b>an exception</b></p>
<p>The &quot;minimum_external_version&quot; examines code for dependencies on other external files, and recursively traverses the dependency tree applying the same tests to those files as it does to the original.</p>
<p>Returns a &quot;version&quot; object, false if no dependencies could be found, or &quot;undef&quot; on error.</p> <h3>version_markers</h3>
<p>This method returns a list of pairs in the form:</p>

<pre>  ($version, \@markers)
</pre>
<p>Each pair represents all the markers that could be found indicating that the version was the minimum needed version. @markers is an array of strings. Currently, these strings are not as clear as they might be, but this may be changed in the future. In other words: don't rely on them as specific identifiers.</p> <h2>BUGS</h2>
<p><b>Perl::MinimumVersion</b> does a reasonable job of catching the best-known explicit version dependencies.</p>
<p><b>However</b> it is exceedingly easy to add a new syntax check, so if you find something this is missing, copy and paste one of the existing 5 line checking functions, modify it to find what you want, and report it to rt.cpan.org, along with the version needed.</p>
<p>I don't even need an entire diff... just the function and version.</p> <h2>TO DO</h2>
<p><b>Write lots more version checkers</b></p>
<p>- Perl 5.10 operators and language structures</p>
<p>- Three-argument open</p>
<p><b>Write the explicit version checker</b></p>
<p><b>Write the recursive module descend stuff</b></p>
<p>_while_readdir for postfix while without brackets</p>
<p><b>Check for more 5.12 features (currently only detecting</b> <b></b><b>&quot;package NAME VERSION;&quot;</b><b>, </b><b>&quot;...&quot;</b><b>, and </b><b>&quot;use feature ':5.12'&quot;</b><b>)</b></p> <h2>SUPPORT</h2>
<p>All bugs should be filed via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Perl-MinimumVersion&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>perlver - the command-line script for running &quot;Perl::MinimumVersion&quot; on your code.</p>
<p>Perl::MinimumVersion::Fast - another module which does the same thing. It's a lot faster, but only supports Perl 5.8.1+.</p>
<p>&lt;http://ali.as/&gt;, PPI, version</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Perl-MinimumVersion&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2014 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
