---
title: "Dist::Zilla::Util::Test::KENTNL::dztest(3)"
name: "dist-zilla-util-test-kentnl-dztest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-util-test-kentnl-dztest/"
description: "Dist::Zilla::Util::Test::KENTNL::dztest – Shared dist testing logic for easy dzil things"
---

<p>Dist::Zilla::Util::Test::KENTNL::dztest – Shared dist testing logic for easy dzil things</p> <h2>VERSION</h2>
<p>version 1.005014</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::DZil qw( simple_ini );
  use Dist::Zilla::Util::Test::KENTNL qw( dztest );
  my $test = dztest;
  ## utility method.
  $test-&gt;add_file( 'dist.ini', simple_ini( .... ));
  ## build the dist
  # 1x subtest
  $test-&gt;build_ok;
  ## assert prereqs are identical to the hash
  ## extracting them from distmeta
  # 1x subtest
  $test-&gt;prereqs_deeply( { } );
  ## Test for specific log messages by regex
  # 1x subtest
  #  - tests there are messages
  #  - each regex must match a message
  my @list = (
    [ $regex, $indepdent_reason ],
    [ $regex ],
  );
  $test-&gt;has_messages( $reason, \@list );
  ## Test for any deep structure addressed
  ## By a Data::DPath expression
  # 1x subtest
  #   - asserts the expression returns a result
  #   - compares the structure against the expected one.
  $test-&gt;meta_path_deeply(
      '/author/*/[1]',
      [ 'E. Xavier Ample &lt;example@example.org&gt;' ],
      'The 1st author is the example author emitted by simple_ini'
  );
  ## Test for a file existing on the build side
  ## and return it if it exists.
  my $file = $test-&gt;test_has_built_file('dist.ini');</code></pre><h2>METHODS</h2> <h3>&quot;add_file&quot;</h3>
<p>Add a file to the scratch directory to be built.</p>

<pre>  # -&gt;add_file( $path, $string );
  # -&gt;add_file( \@path, $string );
  $test-&gt;add_file('dist.ini', simple_ini() );
  $test-&gt;add_file('lib/Foo.pm', $content );
  $test-&gt;add_file([ 'lib','Foo.pm' ], $content );
</pre> <h3>&quot;build_ok&quot;</h3>
<p>Build the dist safely, and report &quot;ok&quot; if the dist builds &quot;ok&quot;, spewing file listings via &quot;note&quot;</p>
<p>&quot;BAIL_OUT&quot; is triggered if any of &quot;add_file&quot; don't arrive in the intended location.</p> <h3>&quot;prereqs_deeply&quot;</h3>
<p>Demand &quot;distmeta&quot; &quot;prereqs&quot; exactly match those specified.</p>

<pre>  $test-&gt;prereqs_deeply( { hash } );
</pre>
<p>This is just a more memorable version of</p>

<pre>  $test-&gt;meta_path_deeply('/prereqs/', { });
</pre> <h3>&quot;has_messages&quot;</h3>
<p>Test that there are messages, and all the given rules match messages.</p>

<pre>  $test-&gt;has_messages( 'Some descriptor', [
     [ $regex, $description ],
     [ $regex, $description ],
  ]);
</pre> <h3>&quot;meta_path_deeply&quot;</h3>
<pre>  $test-&gt;meta_path_deeply( $expression, $expected_data, $reason );
</pre>
<p>Uses $expression as a &quot;Data::DPath&quot; expression to pick a <i>LIST</i> of nodes from &quot;distmeta&quot;, and compare that <i>LIST</i> vs $expected_data</p>

<pre>  # Matches only the first author.
  $test-&gt;meta_path_deeply('/author/*/[1]', ['SomeAuthorName &lt;wadef@wath&gt;'], $reason );
  # Matches all authors
  $test-&gt;meta_path_deeply('/author/*/*', ['SomeAuthorName &lt;wadef@wath&gt;','Author2', ..], $reason );
</pre> <h3>&quot;test_has_built_file&quot;</h3>
<p>Test ( as in, &quot;Test::More::ok&quot; ) that a file exists in the &quot;dzil&quot; build output directory.</p>
<p>Also returns it if it exists.</p>

<pre>  $test-&gt;test_has_built_file('dist.ini');  # ok/fail
  my $object = test-&gt;test_has_built_file('dist.ini'); # ok/fail + return
</pre> <h3>&quot;create_plugin&quot;</h3>
<p>Create an instance of the named plugin and return it.</p>

<pre>  my $t = dztest();
  $t-&gt;add_file('dist.ini', simple_ini( ... ));
  my $plugin = $t-&gt;create_plugin('GatherDir' =&gt; { ignore_dotfiles =&gt; 1 });
  # poke at $plugin here
</pre>
<p>Note: This lets you test plugins outside the requirement of inter-operating with &quot;dzil&quot; phases, but has the downside of not interacting with &quot;dzil&quot; phases, or even being <i>*seen*</i> by &quot;dzil&quot; phases.</p>
<p>But this is OK if you want to directly test a modules interface instead of doing it through the proxy of &quot;dzil&quot;</p>
<p>You can also subsequently create many such objects without requiring a &quot;dzil build&quot; penalty.</p> <h3>&quot;source_file&quot;</h3>
<p>Re-fetch content added with &quot;add_file&quot;.</p>
<p>You probably want &quot;built_file&quot;.</p>

<pre>  $test-&gt;source_file( $path  );
  $test-&gt;source_file( \@path );
</pre>
<p>Returns &quot;undef&quot; if the file does not exist.</p>

<pre>  if ( my $content = $test-&gt;source_file('dist.ini') ) {
    print $content-&gt;slurp_raw;
  }
</pre> <h3>&quot;safe_build&quot;</h3>
<p>Ensure the distribution is built safely, returns exceptions or &quot;undef&quot;.</p>

<pre>  if ( $test-&gt;safe_build ) {
    say &quot;Failed build&quot;;
  }
</pre> <h3>&quot;safe_configure&quot;</h3>
<p>Construct the internal builder object safely. Returns exceptions or &quot;undef&quot;.</p>

<pre>  if( $test-&gt;configure ) { say &quot;configure failed&quot; }
</pre> <h3>&quot;built_file&quot;</h3>
<p>Returns the named file if it exists in the build, &quot;undef&quot; otherwise.</p>

<pre>  my $file = $test-&gt;built_file('dist.ini');
</pre> <h3>&quot;note_tempdir_files&quot;</h3>
<p>Recursively walk &quot;tempdir&quot; and note its contents.</p> <h3>&quot;note_builddir_files&quot;</h3>
<p>Recursively walk &quot;builddir&quot;(output) and note its contents.</p> <h3>&quot;has_message&quot;</h3>
<p>Assert there are messages, and this single message exists:</p>

<pre>  $test-&gt;has_message( $regex, $description );
</pre> <h3>&quot;run_command&quot;</h3>
<p>Execute a Dist::Zilla command in the constructed scratch directory.</p>

<pre>  $test-&gt;run_command(['build','foo']);
</pre>
<p>The syntax is technically:</p>

<pre>  $test-&gt;run_command( $argv, $arg );
</pre>
<p>But I'm yet to work out the meaning of the latter.</p> <h2>ATTRIBUTES</h2> <h3>&quot;configure&quot;</h3>
<p>Construct the internal builder object.</p>

<pre>  $test-&gt;configure;
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
