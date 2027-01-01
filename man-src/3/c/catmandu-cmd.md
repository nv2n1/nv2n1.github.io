---
title: "Catmandu::Cmd(3)"
name: "catmandu-cmd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd/"
description: "Catmandu::Cmd – A base class for extending the Catmandu command line"
---

<p>Catmandu::Cmd – A base class for extending the Catmandu command line</p> <h2>SYNOPSIS</h2>
<pre><code>  # to create a command:
  $ catmandu hello_world
  # you need a package:
  package Catmandu::Cmd::hello_world;
  use parent 'Catmandu::Cmd';
  sub command_opt_spec {
     (
         [ "greeting|g=s", "provide a greeting text" ],
     );
  }
  sub description {
     &lt;&lt;EOS;
  examples:
  catmandu hello_world --greeting "Hoi"
  options:
  EOS
  }
  sub command {
     my ($self, $opts, $args) = @_;
     my $greeting = $opts-&gt;greeting // 'Hello';
     print "$greeting, World!\n"
  }
  =head1 NAME
  Catmandu::Cmd::hello_world - prints a funny line
  =cut</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu:Cmd is a base class to extend the commands that can be provided for the 'catmandu' command line tools. New catmandu commands should be defined in the Catmandu::Cmd namespace and extend Catmandu::Cmd.</p>
<p>Every command needs to implement 4 things:</p>

<pre>  * command_opt_spec - which should return an array of command options with documentation
  * description - a long description of the command
  * command - the body which is executed
  * head1 NAME - a short description of the command
</pre> <h2>METHODS</h2> <h3><b>log()</b></h3>
<p>Access to the logger</p> <h3><b>command_opt_spec()</b></h3>
<p>This method should be overridden to provide option specifications. (This is list of arguments passed to describe_options from Getopt::Long::Descriptive, after the first.)</p>
<p>If not overridden, it returns an empty list.</p> <h3><b>description()</b></h3>
<p>This method should return a string containing the long documentation of the command</p> <h3><b>command()</b></h3>
<p>This method does whatever it is the command should do! It is passed a hash reference of the parsed command-line options and an array reference of left over arguments.</p> <h2>DOCUMENTATION</h2>
<p>At least provide for every command a NAME documentation</p> <h2>SEE ALSO</h2>
<p>Catmandu::Cmd::config , Catmandu::Cmd::convert , Catmandu::Cmd::count , Catmandu::Cmd::data , Catmandu::Cmd::delete , Catmandu::Cmd::export, Catmandu::Cmd::import , Catmandu::Cmd::move , Catmandu::Cmd::run</p>
