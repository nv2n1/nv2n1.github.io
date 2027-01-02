---
title: "Dist::Zilla::Util::ConfigDumper(3)"
name: "dist-zilla-util-configdumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-util-configdumper/"
description: "Dist::Zilla::Util::ConfigDumper – A Dist::Zilla plugin configuration extraction utility"
---

<p>Dist::Zilla::Util::ConfigDumper – A Dist::Zilla plugin configuration extraction utility</p> <h2>VERSION</h2>
<p>version 0.003009</p> <h2>SYNOPSIS</h2>
<pre><code>  ...
  with 'Dist::Zilla::Role::Plugin';
  use Dist::Zilla::Util::ConfigDumper qw( config_dumper );
  around dump_config =&gt; config_dumper( __PACKAGE__, qw( foo bar baz ) );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a utility function for use within the &quot;Dist::Zilla&quot; plugin ecosystem, to simplify extraction of plugin settings for plugin authors, in order for plugins like &quot;Dist::Zilla::Plugin::MetaConfig&quot; to expose those values to consumers.</p>
<p>Primarily, it specializes in:</p>
<ul> <li>Making propagating configuration from the plugins inheritance hierarchy nearly foolproof.</li> <li>Providing simple interfaces to extract values of lists of named methods or accessors</li> <li>Providing a way to intelligently and easily probe the value of lazy attributes without triggering their vivification.</li>
</ul> <h2>FUNCTIONS</h2> <h3>&quot;config_dumper&quot;</h3>
<pre>  config_dumper( __PACKAGE__, qw( method list ) );
</pre>
<p>Returns a function suitable for use with &quot;around dump_config&quot;.</p>

<pre>  my $sub = config_dumper( __PACKAGE__, qw( method list ) );
  around dump_config =&gt; $sub;
</pre>
<p>Or</p>

<pre>  around dump_config =&gt; sub {
    my ( $orig, $self, @args ) = @_;
    return config_dumper(__PACKAGE__, qw( method list ))-&gt;( $orig, $self, @args );
  };
</pre>
<p>Either way:</p>

<pre>  my $function = config_dumper( $package_name_for_config, qw( methods to call on $self ));
  my $hash = $function-&gt;( $function_that_returns_a_hash, $instance_to_call_methods_on, @somethinggoeshere );
</pre>
<p>=~ All of this approximates:</p>

<pre>  around dump_config =&gt; sub {
    my ( $orig , $self , @args ) = @_;
    my $conf = $self-&gt;$orig( @args );
    my $payload = {};
    for my $method ( @methods ) {
      try {
        $payload-&gt;{ $method } = $self-&gt;$method();
      };
    }
    $config-&gt;{+__PACKAGE__} = $payload;
  }
</pre>
<p>Except with some extra &quot;things dun goofed&quot; handling.</p> <h3>&quot;dump_plugin&quot;</h3>
<p>This function serves the other half of the equation, emulating &quot;dzil&quot;'s own internal behavior for extracting the &quot;plugin&quot; configuration data.</p>

<pre>  for my $plugin ( @{ $zilla-&gt;plugins } ) {
    pp( dump_plugin( $plugin )); # could prove useful somewhere.
  }
</pre>
<p>Its not usually something you need, but its useful in:</p>
<ul> <li>Tests</li> <li>Crazy Stuff like injecting plugins</li> <li>Crazy Stuff like having &quot;Child&quot; plugins</li>
</ul>
<p>This serves to be a little more complicated than merely calling &quot;-&gt;dump_config&quot;, as the structure &quot;dzil&quot; uses is:</p>

<pre>  {
    class   =&gt; ...
    name    =&gt; ...
    version =&gt; ...
    config  =&gt; $dump_config_results_here
  }
</pre>
<p>And of course, there's a bunch of magic stuff with &quot;meta&quot;, &quot;can&quot; and &quot;if keys %$configresults&quot;</p>
<p>All that insanity is wrapped in this simple interface.</p> <h2>ADVANCED USE</h2> <h3>CALLBACKS</h3>
<p>Internally</p>

<pre>  config_dumper( $pkg, qw( method list ) );
</pre>
<p>Maps to a bunch of subs, so its more like:</p>

<pre>  config_dumper( $pkg, sub {
    my ( $instance, $payload ) = @_;
    $payload-&gt;{'method'} = $instance-&gt;method;
  }, sub {
    $_[1]-&gt;{'list'} = $_[0]-&gt;list;
  });
</pre>
<p>So if you want to use that because its more convenient for some problem, be my guest.</p>

<pre>  around dump_config =&gt; config_dumper( __PACKAGE__, sub {
    $_[1]-&gt;{'x'} = 'y'
  });
</pre>
<p>is much less ugly than</p>

<pre>  around dump_config =&gt; sub {
    my ( $orig, $self, @args ) = @_;
    my $conf = $self-&gt;$orig(@args);
    $config-&gt;{+__PACKAGE__} = { # if you forget the +, things break
       'x' =&gt; 'y'
    };
    return $config;
  };
</pre> <h3>DETAILED CONFIGURATION</h3>
<p>There's an additional feature for advanced people:</p>

<pre>  config_dumper( $pkg, \%config );
</pre>
<p><i></i><i>&quot;attrs&quot;</i><i></i></p>

<pre>  config_dumper( $pkg, { attrs =&gt; [qw( foo bar baz )] });
</pre>
<p>This is for cases where you want to deal with &quot;Moose&quot; attributes, but want added safety of <b>NOT</b> loading attributes that have no value yet.</p>
<p>For each item in &quot;attrs&quot;, we'll call &quot;Moose&quot; attribute internals to determine if the attribute named has a value, and only then will we fetch it.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
