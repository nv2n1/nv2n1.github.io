---
title: "MooseX::App::Simple(3)"
name: "moosex-app-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-simple/"
description: "MooseX::App::Simple – Single command applications"
---

<p>MooseX::App::Simple – Single command applications</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp;
  use MooseX::App::Simple qw(Config Color);
  
  parameter 'param' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Str',
      documentation =&gt; q[First parameter],
      required      =&gt; 1,
  ); # Positional parameter
  
  option 'my_option' =&gt; (
      is            =&gt; 'rw',
      isa           =&gt; 'Bool',
      documentation =&gt; q[Enable this to do fancy stuff],
  ); # Option (--my_option)
  
  has 'private' =&gt; (
      is              =&gt; 'rw',
  ); # not exposed
  
  sub run {
      my ($self) = @_;
      # Do something
  }</code></pre><p>And then in some simple wrapper script:</p><pre><code> #!/usr/bin/env perl
 use MyApp;
 MyApp-&gt;new_with_options-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::App::Simple works basically just as MooseX::App, however it does not search for commands and assumes that you have all options and parameters defined in the current class.</p>
<p>Read the Tutorial for getting started with a simple MooseX::App command line application.</p> <h2>METHODS</h2> <h3>new_with_options</h3>
<pre> my $myapp_command = MyApp-&gt;new_with_options();
</pre>
<p>This method reads the command line arguments from the user and tries to create instantiate the current class with the ARGV-input. If it fails it returns a MooseX::App::Message::Envelope object holding an error message.</p>
<p>You can pass a hash or hashref of default params to new_with_options</p>

<pre> MyApp-&gt;new_with_options( %default );
</pre>
<p>Optionally you can pass a custom ARGV to this constructor</p>

<pre> my $obj = MyApp-&gt;new_with_options( ARGV =&gt; \@myARGV );
</pre>
<p>However, if you do so you must take care of propper @ARGV encoding yourself.</p> <h2>OPTIONS</h2>
<p>Same as in MooseX::App, however all options regarding command loading such as app_namespace and app_exclude are not available.</p> <h2>PLUGINS</h2>
<p>Same as in MooseX::App. However plugings adding additional commands (eg. version) will have no effect with MooseX::App::Simple.</p> <h2>SEE ALSO</h2>
<p>Read the Tutorial for getting started with a simple MooseX::App command line application.</p>
<p>See MooseX::Getopt and MooX::Options for alternatives</p>
