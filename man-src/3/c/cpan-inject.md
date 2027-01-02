---
title: "CPAN::Inject(3)"
name: "cpan-inject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-inject/"
description: "CPAN::Inject – Base class for injecting distributions into CPAN sources"
---

<p>CPAN::Inject – Base class for injecting distributions into CPAN sources</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create the injector
  my $cpan = CPAN::Inject-&gt;new(
      sources =&gt; '/root/.cpan/sources',  # Required field
      author  =&gt; 'LOCAL',                # The default
      );
  
  # Add a file to the user
  $cpan-&gt;add( file =&gt; 'some/random/Perl-Tarball-1.02.tar.gz' );
  
  # What would have have to use when installing
  # $path = 'LOCAL/Perl-Tarball-1.02.tar.gz';
  my $path = $cpan-&gt;install_path( 'some/random/Perl-Tarball-1.02.tar.gz' );</code></pre><h2>DESCRIPTION</h2>
<p>Following the release of CPAN::Mini, the CPAN::Mini::Inject module was created to add additional distributions into a minicpan mirror.</p>
<p>While it was created for use with a minicpan mirror, similar functionality can be reused in other situations.</p>
<p><b>CPAN::Inject</b> replicates the basics of this functionality.</p>
<p>Specifically, it takes an arbitrary tarball and adds it to the CPAN sources directory for a particular author, and then add the new file to the <i>CHECKSUMS</i> file.</p>
<p>It does not reimplement the logic to add files to the indexes.</p>
<p>The initial use this module was created for was to inject tarballs into the CPAN sources directory for the reserved LOCAL user, so that the can be installed via the CPAN shell, with automated recursion to CPAN dependencies.</p>
<p>But although the number of functions is limited (current only &quot;add&quot; exists, with the others to be added as needed) the implementation is very generic and sub-classable, so that it can be reused in other situations.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  # Create the injector for the default LOCAL author
  $cpan = CPAN::Inject-&gt;new(
      sources =&gt; '/root/.cpan/sources',
      );
  
  # Create the injector for a specific author
  $cpan = CPAN::Inject-&gt;new(
      sources =&gt; '/root/.cpan/sources',
      author  =&gt; 'ADAMK',
      );
</pre>
<p>The &quot;new&quot; constructor takes a set of named params and create a cpan injection object.</p>
<p>* <b>sources</b> - The compulsory &quot;sources&quot; param should be the path to a directory that is the root of a mirror (or a partial mirror such as a CPAN::Cache or a CPAN::Mini).</p>
<p>To retain the permissions and ownership integrity of the sources tree, you must be the owner of the &quot;sources&quot; directory in order to inject the distribution tarballs.</p>
<p>* <b>author</b> - The optional &quot;author&quot; param should be the CPAN id of an author. By default, the reserved local CPAN id &quot;LOCAL&quot; will be used.</p>
<p>The author provided will be used as a default in all further actions.</p>
<p>Returns a &quot;CPAN::Inject&quot; object, or throws an exception on error.</p> <h3>from_cpan_config</h3>
<p>The &quot;from_cpan_config&quot; constructor loads the CPAN.pm configuration file, and uses the data contained within to specific the sources path for the object.</p>
<p>This constructor is otherwise the same.</p>
<p>Returns a <b>CPAN::Inject</b> object on success, or throws an exception on error.</p> <h3>sources</h3>
<p>The &quot;sources&quot; accessor returns the path to the root of the directory tree.</p> <h3>author</h3>
<p>The &quot;author&quot; accessor returns the CPAN id for the default author which will be &quot;LOCAL&quot; if you did not provide an alternative param to the the &quot;new&quot; constructor.</p> <h3>add</h3>
<pre>  # Add a file to the constructor/default author
  $cpan-&gt;add( file =&gt; 'any/arbitrary/Perl-Tarball-1.01.tar.gz' );
</pre>
<p>The &quot;add&quot; method takes a Perl distribution tarball from an arbitrary path, and adds it to the sources path.</p>
<p>The specific location the tarball is copied to will be in the root directory for the author provided to the constructor.</p>
<p>Returns the install_path value as a convenience, or throws an exception on error.</p> <h3>remove</h3>
<pre>  # Remove a distribution from the repository
  $cpan-&gt;remove( dist =&gt; 'LOCAL/Perl-Tarball-1.01.tar.gz' );
</pre>
<p>The &quot;remove&quot; method takes a distribution path and removes it from the sources path. The file is also removed.</p>
<p>Does not return anything useful and throws an exception on error.</p> <h3>author_subpath</h3>
<pre>  # $path = 'authors/id/L/LO/LOCAL'
  $path = $cpan-&gt;author_subpath;
</pre>
<p>The &quot;author_subpath&quot; method takes a CPAN author id (or uses the CPAN author id originally provided to the constructor) and returns the relative subpath for the AUTHOR within the sources tree.</p>
<p>Returns the subpath as a string.</p> <h3>author_path</h3>
<pre>  # $path = '/root/.cpan/sources/authors/id/L/LO/LOCAL'
  $path = $cpan-&gt;author_subpath;
</pre>
<p>The &quot;author_path&quot; method finds the full path for the root directory for the named author.</p>
<p>Returns the path as a string.</p> <h3>file_path</h3>
<pre>  # $path = '/root/.cpan/sources/authors/id/L/LO/LOCAL/Perl-Tarball-1.02.tar.gz'
  $path = $cpan-&gt;file_path( 'Perl-Tarball-1.02.tar.gz' );
  $path = $cpan-&gt;file_path( '/some/random/place/Perl-Tarball-1.02.tar.gz' );
</pre>
<p>The &quot;file_path&quot; method takes the name of a tarball (either just the name or a full path) and calculates the location that the file will end up at.</p>
<p>When files are copied into the sources directory, they are always copied to the top level of the author root.</p>
<p>Returns the path as a string.</p> <h3>install_path</h3>
<pre>  # $path = 'LOCAL/Perl-Tarball-1.01.tar.gz';
  $path = $cpan-&gt;install_path( 'Perl-Tarball-1.01.tar.gz' );
  $path = $cpan-&gt;install_path( '/some/random/place/Perl-Tarball-1.02.tar.gz' );
</pre>
<p>The &quot;install_path&quot; method returns the path for the distribution as the CPAN shell understands it.</p>
<p>Using this path, the CPAN shell can expand it to locate the distribution, and then can install it.</p>
<p>Returns the path as a string.</p> <h2>SUPPORT</h2>
<p>This module is stored in an Open Repository at the following address.</p>
<p>&lt;http://svn.ali.as/cpan/trunk/CPAN-Inject&gt;</p>
<p>Write access to the repository is made available automatically to any published CPAN author, and to most other volunteers on request.</p>
<p>If you are able to submit your bug report in the form of new (failing) unit tests, or can apply your fix directly instead of submitting a patch, you are <b>strongly</b> encouraged to do so as the author currently maintains over 100 modules and it can take some time to deal with non-Critcal bug reports or patches.</p>
<p>This will guarentee that your issue will be addressed in the next release of the module.</p>
<p>If you cannot provide a direct test or fix, or don't have time to do so, then regular bug reports are still accepted and appreciated via the CPAN bug tracker.</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CPAN-Inject&gt;</p>
<p>For other issues, for commercial enhancement or support, or to have your write access enabled for the repository, contact the author at the email address above.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>CPAN::Mini::Inject</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
