---
title: "Dist::Zilla::Util::Test::KENTNL(3)"
name: "dist-zilla-util-test-kentnl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-util-test-kentnl/"
description: "Dist::Zilla::Util::Test::KENTNL – KENTNL's DZil plugin testing tool"
---

<p>Dist::Zilla::Util::Test::KENTNL – KENTNL's DZil plugin testing tool</p> <h2>VERSION</h2>
<p>version 1.005014</p> <h2>DESCRIPTION</h2>
<p>This module is KENTNL's kit for testing Dist::Zilla.</p>
<p>Most of his modules should be moving to using the `dztest` model instead which is more flexible source side.</p> <h2>METHODS</h2> <h3>&quot;dztest&quot;</h3>
<p>Creates a &quot;Dist::Zilla::Util::Test::KENTNL&quot; object.</p>
<p>This is a much more sane approach to testing than &quot;test_config&quot;</p> <h3>test_config</h3>
<p>This is pretty much why this module exists. Its a little perverse, but makes testing WAY easier.</p>

<pre>  my $plugin = test_config({
    dist_root =&gt; 'corpus/dist/DZT',
    ini       =&gt; [
      'GatherDir',
      [ 'Prereqs' =&gt; { 'Test::Simple' =&gt; '0.88' } ],
    ],
    post_build_callback =&gt; sub {
        my $config = shift;
        # Handy place to put post-construction test code.
        die $config-&gt;{error} if $config-&gt;{error};
    },
    find_plugin =&gt; 'SomePluginName'
  });
</pre>
<p>Additionally, you can add this section</p>

<pre>  callback =&gt; {
    method =&gt; 'metadata',
    args   =&gt; [],
    code   =&gt; sub {
      my $data = shift;
      print &quot;Errors ( if any ) $data-&gt;{error} &quot;;
      dump  $data-&gt;{response}; # response from -&gt;metadata
      $data-&gt;{instance}-&gt;doMorestuffbyhand();
      # ok( .... 'good place for a test!' )
    },
  }
</pre>
<p>Generally, I find it easier to do 1-off function wrappers, i.e.:</p>

<pre>  sub make_plugin {
    my @args = @_;
    return test_config({
        dist_root =&gt; 'corpus/dist/DZT',
        ini =&gt; [
          'GatherDir',
          [ 'Prereqs' =&gt; {'Test::Simple' =&gt; '0.88' } ],
          [ 'FakePlugin' =&gt; {@args } ],
        ],
        post_build_callback =&gt; sub {
          my $config = shift;
          die $config-&gt;{error} if $config-&gt;{error};
        },
        find_plugin =&gt; 'FakePlugin',
    });
  }
</pre>
<p>Which lets us do</p>

<pre>  ok( make_plugin( inherit_version =&gt; 1 )-&gt;inherit_version , 'inherit_verion = 1 propagates' );
</pre>
<p>parameters</p>

<pre>  my $foo = test_config({
      dist_root =&gt; 'Some/path'    # optional, strongly recommended.
      ini       =&gt; [              # optional, strongly recommended.
          'BasicPlugin',
          [ 'AdvancedPlugin' =&gt; { %pluginargs }],
      ],
      build    =&gt; 0/1              # works fine as 0, 1 tells it to call the -&gt;build() method.
      post_build_callback =&gt; sub {
        my ( $conf )  = shift;
        $conf-&gt;{error}    # any errors that occured during construction/build
        $conf-&gt;{instance} # the constructed instance
        # this is called immediately after construction, do what you will with this.
        # mostly for convenience
      },
      find_plugin =&gt; 'Some::Plugin::Name', # makes test_config find and return the plugin that matched that name instead of
                                           # the config instance
      callback =&gt; {                        # overrides the return value of find_plugin if it is called
        method =&gt; 'method_to_call',
        args   =&gt; [qw( hello world )],
        code   =&gt; sub {
          my ($conf) = shift;
          $conf-&gt;{plugin}   # the constructed plugin instance
          $conf-&gt;{error}    # any errors discovered when calling -&gt;method( args )
          $conf-&gt;{instance} # the zilla instance
          $conf-&gt;{response} # the return value of -&gt;method( args )
          # mostly just another convenience of declarative nature.
          return someValueHere # this value will be returned by test_config
        }
      },
  });
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
