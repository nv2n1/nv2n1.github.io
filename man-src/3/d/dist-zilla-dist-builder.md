---
title: "Dist::Zilla::Dist::Builder(3)"
name: "dist-zilla-dist-builder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-dist-builder/"
description: "Dist::Zilla::Dist::Builder – dist zilla subclass for building dists"
---

<p>Dist::Zilla::Dist::Builder – dist zilla subclass for building dists</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>built_in</h3>
<p>This is the Path::Tiny, if any, in which the dist has been built.</p> <h2>METHODS</h2> <h3>from_config</h3>
<pre>  my $zilla = Dist::Zilla-&gt;from_config(\%arg);
</pre>
<p>This routine returns a new Zilla from the configuration in the current working directory.</p>
<p>This method should not be relied upon, yet. Its semantics are <b>certain</b> to change.</p>
<p>Valid arguments are:</p>

<pre>  config_class - the class to use to read the config
                 default: Dist::Zilla::MVP::Reader::Finder
</pre> <h3>build_in</h3>
<pre>  $zilla-&gt;build_in($root);
</pre>
<p>This method builds the distribution in the given directory. If no directory name is given, it defaults to DistName-Version. If the distribution has already been built, an exception will be thrown.</p> <h3>build</h3>
<p>This method just calls &quot;build_in&quot; with no arguments. It gets you the default behavior without the weird-looking formulation of &quot;build_in&quot; with no object for the preposition!</p> <h3>ensure_built_in</h3>
<pre>  $zilla-&gt;ensure_built_in($root);
</pre>
<p>This method behaves like &quot;build_in&quot;, but if the dist is already built in $root (or the default root, if no root is given), no exception is raised.</p> <h3>ensure_built</h3>
<p>This method just calls &quot;ensure_built_in&quot; with no arguments. It gets you the default behavior without the weird-looking formulation of &quot;ensure_built_in&quot; with no object for the preposition!</p> <h3>dist_basename</h3>
<pre>  my $basename = $zilla-&gt;dist_basename;
</pre>
<p>This method will return the dist's basename (e.g. &quot;Dist-Name-1.01&quot;. The basename is used as the top-level directory in the tarball. It does not include &quot;-TRIAL&quot;, even if building a trial dist.</p> <h3>archive_basename</h3>
<pre>  my $basename = $zilla-&gt;archive_basename;
</pre>
<p>This method will return the filename, without the format extension (e.g. &quot;Dist-Name-1.01&quot; or &quot;Dist-Name-1.01-TRIAL&quot;).</p> <h3>archive_filename</h3>
<pre>  my $tarball = $zilla-&gt;archive_filename;
</pre>
<p>This method will return the filename (e.g. &quot;Dist-Name-1.01.tar.gz&quot;) of the tarball of this distribution. It will include &quot;-TRIAL&quot; if building a trial distribution, unless the version contains an underscore. The tarball might not exist.</p> <h3>build_archive</h3>
<pre>  $zilla-&gt;build_archive;
</pre>
<p>This method will ensure that the dist has been built, and will then build a tarball of the build directory in the current directory.</p> <h3>release</h3>
<pre>  $zilla-&gt;release;
</pre>
<p>This method releases the distribution, probably by uploading it to the CPAN. The actual effects of this method (as with most of the methods) is determined by the loaded plugins.</p> <h3>clean</h3>
<p>This method removes temporary files and directories suspected to have been produced by the Dist::Zilla build process. Specifically, it deletes the <i>.build</i> directory and any entity that starts with the dist name and a hyphen, like matching the glob &quot;Your-Dist-*&quot;.</p> <h3>ensure_built_in_tmpdir</h3>
<pre>  $zilla-&gt;ensure_built_in_tmpdir;
</pre>
<p>This method will consistently build the distribution in a temporary subdirectory. It will return the path for the temporary build location.</p> <h3>install</h3>
<pre>  $zilla-&gt;install( \%arg );
</pre>
<p>This method installs the distribution locally. The distribution will be built in a temporary subdirectory, then the process will change directory to that subdir and an installer will be run.</p>
<p>Valid arguments are:</p>

<pre>  keep_build_dir  - if true, don't rmtree the build dir, even if everything
                    seemed to work
  install_command - the command to run in the subdir to install the dist
                    default (roughly): $^X -MCPAN -einstall .
                    this argument should be an arrayref
</pre> <h3>test</h3>
<pre>  $zilla-&gt;test(\%arg);
</pre>
<p>This method builds a new copy of the distribution and tests it using &quot;run_tests_in&quot;.</p>
<p>&quot;\%arg&quot; may be omitted. Otherwise, valid arguments are:</p>

<pre>  keep_build_dir  - if true, don't rmtree the build dir, even if everything
                    seemed to work
</pre> <h3>run_tests_in</h3>
<pre>  my $error = $zilla-&gt;run_tests_in($directory, $arg);
</pre>
<p>This method runs the tests in $directory (a Path::Tiny), which must contain an already-built copy of the distribution. It will throw an exception if there are test failures.</p>
<p>It does <i>not</i> set any of the *_TESTING environment variables, nor does it clean up $directory afterwards.</p> <h3>run_in_build</h3>
<pre>  $zilla-&gt;run_in_build( \@cmd );
</pre>
<p>This method makes a temporary directory, builds the distribution there, executes all the dist's BuildRunners (unless directed not to, via &quot;$arg-&gt;{build} = 0&quot;), and then runs the given command in the build directory. If the command exits non-zero, the directory will be left in place.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
