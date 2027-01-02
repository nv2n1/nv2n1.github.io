---
title: "MooseX::SimpleConfig(3)"
name: "moosex-simpleconfig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-simpleconfig/"
description: "MooseX::SimpleConfig – A Moose role for setting attributes from a simple configuration file"
---

<p>MooseX::SimpleConfig – A Moose role for setting attributes from a simple configuration file</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>  ## A YAML configfile named /etc/my_app.yaml:
  foo: bar
  baz: 123
  ## In your class
  package My::App;
  use Moose;
  with 'MooseX::SimpleConfig';
  has 'foo' =&gt; (is =&gt; 'ro', isa =&gt; 'Str', required =&gt; 1);
  has 'baz'  =&gt; (is =&gt; 'rw', isa =&gt; 'Int', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_config(configfile =&gt; '/etc/my_app.yaml');
  # ... rest of the script here
  ####################
  ###### combined with MooseX::Getopt:
  ## In your class
  package My::App;
  use Moose;
  with 'MooseX::SimpleConfig';
  with 'MooseX::Getopt';
  has 'foo' =&gt; (is =&gt; 'ro', isa =&gt; 'Str', required =&gt; 1);
  has 'baz'  =&gt; (is =&gt; 'rw', isa =&gt; 'Int', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl -configfile /etc/my_app.yaml -otherthing 123</code></pre><h2>DESCRIPTION</h2>
<p>This role loads simple files to set object attributes. It is based on the abstract role MooseX::ConfigFromFile, and uses Config::Any to load your configuration file. Config::Any will in turn support any of a variety of different config formats, detected by the file extension. See Config::Any for more details about supported formats.</p>
<p>To pass additional arguments to Config::Any you must provide a &quot;config_any_args()&quot; method, for example:</p>

<pre>  sub config_any_args {
    return {
      driver_args =&gt; { General =&gt; { '-InterPolateVars' =&gt; 1 } }
    };
  }
</pre>
<p>Like all MooseX::ConfigFromFile -derived file loaders, this module is automatically supported by the MooseX::Getopt role as well, which allows specifying &quot;-configfile&quot; on the command line.</p> <h2>ATTRIBUTES</h2> <h3>configfile</h3>
<p>Provided by the base role MooseX::ConfigFromFile. You can provide a default configuration file pathname like so:</p>

<pre>  has '+configfile' =&gt; ( default =&gt; '/etc/myapp.yaml' );
</pre>
<p>You can pass an array of filenames if you want, but as usual the array has to be wrapped in a sub ref.</p>

<pre>  has '+configfile' =&gt; ( default =&gt; sub { [ '/etc/myapp.yaml', '/etc/myapp_local.yml' ] } );
</pre>
<p>Config files are trivially merged at the top level, with the right-hand files taking precedence.</p> <h2>CLASS METHODS</h2> <h3>new_with_config</h3>
<p>Provided by the base role MooseX::ConfigFromFile. Acts just like regular &quot;new()&quot;, but also accepts an argument &quot;configfile&quot; to specify the file from which to load other attributes. Explicit arguments to &quot;new_with_config&quot; will override anything loaded from the file.</p> <h3>get_config_from_file</h3>
<p>Called internally by either &quot;new_with_config&quot; or MooseX::Getopt's &quot;new_with_options&quot;. Invokes Config::Any to parse &quot;configfile&quot;.</p> <h2>AUTHOR</h2>
<p>Brandon L. Black &lt;blblack@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Brandon L. Black &lt;blblack@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Brandon L Black &lt;blblack@gmail.com&gt;</li> <li>Alexander Hartmaier &lt;alex.hartmaier@gmail.com&gt;</li> <li>lestrrat &lt;lestrrat+github@gmail.com&gt;</li> <li>XXXXXX XXXXXXX &lt;sromanov@cpan.org&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Zbigniew Lukasiak &lt;zby@cpan.org&gt;</li> <li>Alex Howarth &lt;alex.howarth@gmail.com&gt;</li>
</ul>
