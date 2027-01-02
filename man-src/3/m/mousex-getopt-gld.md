---
title: "MouseX::Getopt::GLD(3)"
name: "mousex-getopt-gld"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt-gld/"
description: "MouseX::Getopt::GLD"
---

<h2>NAME MouseX::Getopt::GLD - A Mouse role for processing command line options with Getopt::Long::Descriptive</h2> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Mouse;
  with 'MouseX::Getopt::GLD';
  has 'out' =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  has 'in'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl -in file.input -out file.dump</code></pre>
