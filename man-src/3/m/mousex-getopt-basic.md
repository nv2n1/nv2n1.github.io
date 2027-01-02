---
title: "MouseX::Getopt::Basic(3)"
name: "mousex-getopt-basic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt-basic/"
description: "MouseX::Getopt::Basic – This is like MouseX::Getopt and can be used instead except that it doesn't make use of Getopt::Long::Descriptive (or \"GLD\" for short)."
---

<h2>NAME MouseX::Getopt::Basic - role to implement the Getopt::Long functionality</h2> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Mouse;
  with 'MouseX::Getopt::Basic';
  has 'out' =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  has 'in'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl --in file.input --out file.dump</code></pre><h2>DESCRIPTION</h2>
<p>This is like MouseX::Getopt and can be used instead except that it doesn't make use of Getopt::Long::Descriptive (or &quot;GLD&quot; for short).</p>
<dl> 
<dt>new_with_options</dt> 
<dd>See &quot;new_with_options&quot; in MouseX::Getopt.</dd>
</dl>
