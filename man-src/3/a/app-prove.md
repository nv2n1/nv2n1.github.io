---
title: "App::Prove(3)"
name: "app-prove"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove/"
description: "App::Prove – Implements the \"prove\" command."
---

<p>App::Prove – Implements the &quot;prove&quot; command.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>Test::Harness provides a command, &quot;prove&quot;, which runs a TAP based test suite and prints a report. The &quot;prove&quot; command is a minimal wrapper around an instance of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::Prove;
    my $app = App::Prove-&gt;new;
    $app-&gt;process_args(@ARGV);
    $app-&gt;run;</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Create a new &quot;App::Prove&quot;. Optionally a hash ref of attribute initializers may be passed.</p>
<p><i>&quot;state_class&quot;</i><i></i></p>
<p>Getter/setter for the name of the class used for maintaining state. This class should either subclass from &quot;App::Prove::State&quot; or provide an identical interface.</p>
<p><i>&quot;state_manager&quot;</i><i></i></p>
<p>Getter/setter for the instance of the &quot;state_class&quot;.</p>
<p><i>&quot;add_rc_file&quot;</i><i></i></p>

<pre>    $prove-&gt;add_rc_file('myproj/.proverc');
</pre>
<p>Called before &quot;process_args&quot; to prepend the contents of an rc file to the options.</p>
<p><i>&quot;process_args&quot;</i><i></i></p>

<pre>    $prove-&gt;process_args(@args);
</pre>
<p>Processes the command-line arguments. Attributes will be set appropriately. Any filenames may be found in the &quot;argv&quot; attribute.</p>
<p>Dies on invalid arguments.</p>
<p><i>&quot;run&quot;</i><i></i></p>
<p>Perform whatever actions the command line args specified. The &quot;prove&quot; command line tool consists of the following code:</p>

<pre>    use App::Prove;
    my $app = App::Prove-&gt;new;
    $app-&gt;process_args(@ARGV);
    exit( $app-&gt;run ? 0 : 1 );  # if you need the exit code
</pre>
<p><i>&quot;require_harness&quot;</i><i></i></p>
<p>Load a harness replacement class.</p>

<pre>  $prove-&gt;require_harness($for =&gt; $class_name);
</pre>
<p><i>&quot;print_version&quot;</i><i></i></p>
<p>Display the version numbers of the loaded TAP::Harness and the current Perl.</p> <h3>Attributes</h3>
<p>After command line parsing the following attributes reflect the values of the corresponding command line switches. They may be altered before calling &quot;run&quot;.</p>
<dl> 
<dt>&quot;archive&quot;</dt> 
 
<dt>&quot;argv&quot;</dt> 
 
<dt>&quot;backwards&quot;</dt> 
 
<dt>&quot;blib&quot;</dt> 
 
<dt>&quot;color&quot;</dt> 
 
<dt>&quot;directives&quot;</dt> 
 
<dt>&quot;dry&quot;</dt> 
 
<dt>&quot;exec&quot;</dt> 
 
<dt>&quot;extensions&quot;</dt> 
 
<dt>&quot;failures&quot;</dt> 
 
<dt>&quot;comments&quot;</dt> 
 
<dt>&quot;formatter&quot;</dt> 
 
<dt>&quot;harness&quot;</dt> 
 
<dt>&quot;ignore_exit&quot;</dt> 
 
<dt>&quot;includes&quot;</dt> 
 
<dt>&quot;jobs&quot;</dt> 
 
<dt>&quot;lib&quot;</dt> 
 
<dt>&quot;merge&quot;</dt> 
 
<dt>&quot;modules&quot;</dt> 
 
<dt>&quot;parse&quot;</dt> 
 
<dt>&quot;plugins&quot;</dt> 
 
<dt>&quot;quiet&quot;</dt> 
 
<dt>&quot;really_quiet&quot;</dt> 
 
<dt>&quot;recurse&quot;</dt> 
 
<dt>&quot;rules&quot;</dt> 
 
<dt>&quot;show_count&quot;</dt> 
 
<dt>&quot;show_help&quot;</dt> 
 
<dt>&quot;show_man&quot;</dt> 
 
<dt>&quot;show_version&quot;</dt> 
 
<dt>&quot;shuffle&quot;</dt> 
 
<dt>&quot;state&quot;</dt> 
 
<dt>&quot;state_class&quot;</dt> 
 
<dt>&quot;taint_fail&quot;</dt> 
 
<dt>&quot;taint_warn&quot;</dt> 
 
<dt>&quot;test_args&quot;</dt> 
 
<dt>&quot;timer&quot;</dt> 
 
<dt>&quot;verbose&quot;</dt> 
 
<dt>&quot;warnings_fail&quot;</dt> 
 
<dt>&quot;warnings_warn&quot;</dt> 
 
<dt>&quot;tapversion&quot;</dt> 
 
<dt>&quot;trap&quot;</dt> 

</dl> <h2>PLUGINS</h2>
<p>&quot;App::Prove&quot; provides support for 3rd-party plugins. These are currently loaded at run-time, <i>after</i> arguments have been parsed (so you can not change the way arguments are processed, sorry), typically with the &quot;-P<i>plugin</i>&quot; switch, eg:</p>

<pre>  prove -PMyPlugin
</pre>
<p>This will search for a module named &quot;App::Prove::Plugin::MyPlugin&quot;, or failing that, &quot;MyPlugin&quot;. If the plugin can't be found, &quot;prove&quot; will complain &amp; exit.</p>
<p>You can pass an argument to your plugin by appending an &quot;=&quot; after the plugin name, eg &quot;-PMyPlugin=foo&quot;. You can pass multiple arguments using commas:</p>

<pre>  prove -PMyPlugin=foo,bar,baz
</pre>
<p>These are passed in to your plugin's load() class method (if it has one), along with a reference to the &quot;App::Prove&quot; object that is invoking your plugin:</p>

<pre>  sub load {
      my ($class, $p) = @_;
      my @args = @{ $p-&gt;{args} };
      # @args will contain ( 'foo', 'bar', 'baz' )
      $p-&gt;{app_prove}-&gt;do_something;
      ...
  }
</pre> <h3>Sample Plugin</h3>
<p>Here's a sample plugin, for your reference:</p>

<pre>  package App::Prove::Plugin::Foo;
  # Sample plugin, try running with:
  # prove -PFoo=bar -r -j3
  # prove -PFoo -Q
  # prove -PFoo=bar,My::Formatter
  use strict;
  use warnings;
  sub load {
      my ($class, $p) = @_;
      my @args = @{ $p-&gt;{args} };
      my $app  = $p-&gt;{app_prove};
      print &quot;loading plugin: $class, args: &quot;, join(', ', @args ), &quot;\n&quot;;
      # turn on verbosity
      $app-&gt;verbose( 1 );
      # set the formatter?
      $app-&gt;formatter( $args[1] ) if @args &gt; 1;
      # print some of App::Prove's state:
      for my $attr (qw( jobs quiet really_quiet recurse verbose )) {
          my $val = $app-&gt;$attr;
          $val    = 'undef' unless defined( $val );
          print &quot;$attr: $val\n&quot;;
      }
      return 1;
  }
  1;
</pre> <h2>SEE ALSO</h2>
<p>prove, TAP::Harness</p>
