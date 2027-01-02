---
title: "Module::Manifest(3)"
name: "module-manifest"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-manifest/"
description: "Module::Manifest – Parse and examine a Perl distribution MANIFEST file"
---

<p>Module::Manifest – Parse and examine a Perl distribution MANIFEST file</p> <h2>VERSION</h2>
<p>version 1.09</p> <h2>SYNOPSIS</h2>
<p>Open and parse a MANIFEST and MANIFEST.SKIP:</p><pre><code>  my $manifest = Module::Manifest-&gt;new( 'MANIFEST', 'MANIFEST.SKIP' );</code></pre><p>Check if a given file matches any known skip masks:</p><pre><code>  print "yes\n" if $manifest-&gt;skipped('.svn');</code></pre><h2>DESCRIPTION</h2>
<p><b>Module::Manifest</b> is a simple utility module created originally for use in Module::Inspector.</p>
<p>It can load a <i>MANIFEST</i> file that comes in a Perl distribution tarball, examine the contents, and perform some simple tasks. It can also load the <i>MANIFEST.SKIP</i> file and check that.</p>
<p>Granted, the functionality needed to do this is quite simple, but the Perl distribution <i>MANIFEST</i> specification contains a couple of little idiosyncracies, such as line comments and space-seperated inline comments.</p>
<p>The use of this module means that any little nigglies are dealt with behind the scenes, and you can concentrate the main task at hand.</p> <h3>Comparison to ExtUtil::Manifest</h3>
<p>This module is quite similar to ExtUtils::Manifest, or is at least similar in scope. However, there is a general difference in approach.</p>
<p>ExtUtils::Manifest is imperative, requires the existence of the actual <i>MANIFEST</i> file on disk, and requires that your current directory remains the same.</p>
<p>Module::Manifest treats the <i>MANIFEST</i> file as an object, can load a the file from anywhere on disk, and can run some of the same functionality without having to change your current directory context.</p>
<p>That said, note that Module::Manifest is aimed at reading and checking existing MANFIFEST files, rather than creating new ones.</p> <h2>COMPATIBILITY</h2>
<p>This module should be compatible with Perl 5.005 and above. However, it has only been rigorously tested under Perl 5.10.0 on Linux.</p>
<p>If you encounter any problems on a different version or architecture, please contact the maintainer.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  Module::Manifest-&gt;new( $manifest, $skip )
</pre>
<p>Creates a &quot;Module::Manifest&quot; object, which either parses the files referenced by the $manifest (for MANIFEST) and $skip (for MANIFEST.SKIP). If no parameters are specified, it creates an empty object.</p>
<p>Example code:</p>

<pre>  my $manifest = Module::Manifest-&gt;new;
  my $manifest = Module::Manifest-&gt;new( $manifest );
  my $manifest = Module::Manifest-&gt;new( $manifest, $skip );
</pre>
<p>This method will return an appropriate <b>Module::Manifest</b> object or throws an exception on error.</p> <h3>open</h3>
<pre>  $manifest-&gt;open( $type =&gt; $filename )
</pre>
<p>Open and parse the file given by $filename, which may be a relative path. The available $type options are either: 'skip' or 'manifest'</p>
<p>Example code:</p>

<pre>  $manifest-&gt;open( skip =&gt; 'MANIFEST.SKIP' );
  $manifest-&gt;open( manifest =&gt; 'MANIFEST' );
</pre>
<p>This method doesn't return anything, but may throw an exception on error.</p> <h3>parse</h3>
<pre>  $manifest-&gt;parse( $type =&gt; \@files )
</pre>
<p>Parse &quot;\@files&quot;, which is an array reference containing a list of files or regular expression masks. The available $type options are either: 'skip' or 'manifest'</p>
<p>Example code:</p>

<pre>  $manifest-&gt;parse( skip =&gt; [
       '\B\.svn\b',
       '^Build$',
       '\bMakefile$',
  ]);
</pre>
<p>This method doesn't return anything, but may throw an exception on error.</p> <h3>skipped</h3>
<pre>  $manifest-&gt;skipped( $filename )
</pre>
<p>Check if $filename matches any masks that should be skipped, given the regular expressions provided to either the &quot;parse&quot; or &quot;open&quot; methods.</p>
<p>Absolute path names must first be relativized and converted to a Unix-like path string by using the &quot;normalize&quot; method.</p>
<p>Example code:</p>

<pre>  if ($manifest-&gt;skipped('Makefile.PL')) {
    # do stuff
  }
</pre>
<p>This method returns a boolean true or false value indicating whether the file path is skipped according the &quot;skipfile&quot;.</p> <h3>normalize</h3>
<pre>  Module::Manifest-&gt;normalize( $path, $rel )
  $manifest-&gt;normalize( $path, $rel )
</pre>
<p>This method takes a given platform-specific path string and converts it to a Unix-style string compatible with the MANIFEST and MANIFEST.SKIP specifications.</p>
<p>Note that this method normalizes paths depending on the platform detected by $^O -- that is, Win32 style paths can only be normalized if the module is currently running under Win32.</p>
<p>By default, this method will relativize file paths to the current working directory (using File::Spec's &quot;abs2rel&quot; method without a $root). To disable this behaviour, set $rel to a false value.</p>
<p>Example code:</p>

<pre>  # Useful for normalizing Win32-style paths
  my $normal = Module::Manifest-&gt;normalize('t\\test\\file');
  # Returns: t/test/file (ie, in Unix style for MANIFEST)
</pre>
<p>This returns a normalized version of the given path.</p> <h3>file</h3>
<pre>  $manifest-&gt;file
</pre>
<p>The &quot;file&quot; accessor returns the absolute path of the MANIFEST file that was loaded.</p> <h3>skipfile</h3>
<pre>  $manifest-&gt;skipfile
</pre>
<p>The &quot;skipfile&quot; accessor returns the absolute path of the MANIFEST.SKIP file that was loaded.</p> <h3>dir</h3>
<pre>  $manifest-&gt;dir
</pre>
<p>The &quot;dir&quot; accessor returns the path to the directory that contains the MANIFEST or skip file, and thus SHOULD be the root of the distribution.</p> <h3>files</h3>
<pre>  $manifest-&gt;files
</pre>
<p>The &quot;files&quot; method returns the (relative, unix-style) list of files within the manifest. In scalar context, returns the number of files in the manifest.</p>
<p>Example code:</p>

<pre>  my @files = $manifest-&gt;files;
</pre> <h2>LIMITATIONS</h2>
<p>The directory returned by the &quot;dir&quot; method is overwritten whenever &quot;open&quot; is called. This means that, if MANIFEST and MANIFEST.SKIP are not in the same directory, the module may get a bit confused.</p> <h2>SUPPORT</h2>
<p>This module is stored in an Open Repository at the following address:</p>
<p>&lt;http://svn.ali.as/cpan/trunk/Module-Manifest&gt;</p>
<p>Write access to the repository is made available automatically to any published CPAN author, and to most other volunteers on request.</p>
<p>If you are able to submit your bug report in the form of new (failing) unit tests, or can apply your fix directly instead of submitting a patch, you are <b>strongly</b> encouraged to do so. The author currently maintains over 100 modules and it may take some time to deal with non-critical bug reports or patches.</p>
<p>This will guarantee that your issue will be addressed in the next release of the module.</p>
<p>If you cannot provide a direct test or fix, or don't have time to do so, then regular bug reports are still accepted and appreciated via the CPAN bug tracker.</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Module-Manifest&gt;</p>
<p>For other issues, for commercial enhancement and support, or to have your write access enabled for the repository, contact the author at the email address above.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h3>CONTIRBUTORS</h3>
<p>Jonathan Yu &lt;jawnsy@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Manifest</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2010 Adam Kennedy</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
