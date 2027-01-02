---
title: "App::pod2pandoc(3)"
name: "app-pod2pandoc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pod2pandoc/"
description: "App::pod2pandoc – implements pod2pandoc command line script"
---

<p>App::pod2pandoc – implements pod2pandoc command line script</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::pod2pandoc;
  # pod2pandoc command line script
  my ($input, $opt, @args) = parse_arguments(@ARGV);
  pod2pandoc($input, $opt, @args);
  # parse a Perl/Pod file and print its JSON serialization
  pod2pandoc( ['example.pl'], {} );
  # parse a Perl/Pod file and convert to HTML with a template
  pod2pandoc( ['example.pl'], {}, '--template', 'template.html' );
  # process directory of Perl modules
  pod2pandoc( [ lib =&gt; 'doc'], { ext =&gt; 'html' }, '--standalone' );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the command line script pod2pandoc.</p> <h2>FUNCTIONS</h2> <h3>pod2pandoc( \@input, [ \%options, ] \@arguments )</h3>
<p>Processed input files with given pod2pandoc options (&quot;data-sections&quot;, &quot;podurl&quot;, &quot;ext&quot;, &quot;wiki&quot;, &quot;meta&quot;, &quot;update&quot;, and &quot;quiet&quot;) . Additional arguments are passed to &quot;pandoc&quot; executable via module Pandoc.</p>
<p>Input can be either files and/or module names or directories to recursively search for &quot;.pm&quot; and &quot;.pod&quot; files. If no input is specified, Pod is read from STDIN. When processing directories, the last input directory is used as output directory.</p>
<p>This function is exported by default.</p> <h3>parse_arguments( @argv )</h3>
<p>Parses options and input arguments from given command line arguments. May terminate the program with message, for instance with argument &quot;--help&quot;.</p> <h2>SEE ALSO</h2>
<p>This module is part of Pod::Pandoc and based on the modules Pod::Simple::Pandoc, Pod::Pandoc::Modules, Pandoc::Element and Pandoc.</p>
