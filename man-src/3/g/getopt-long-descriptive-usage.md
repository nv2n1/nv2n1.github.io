---
title: "Getopt::Long::Descriptive::Usage(3)"
name: "getopt-long-descriptive-usage"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-long-descriptive-usage/"
description: "Getopt::Long::Descriptive::Usage – the usage description for GLD"
---

<p>Getopt::Long::Descriptive::Usage – the usage description for GLD</p> <h2>VERSION</h2>
<p>version 0.117</p> <h2>SYNOPSIS</h2>
<pre><code>  use Getopt::Long::Descriptive;
  my ($opt, $usage) = describe_options( ... );
  $usage-&gt;text; # complete usage message
  $usage-&gt;die;  # die with usage message</code></pre><h2>DESCRIPTION</h2>
<p>This document only describes the methods of the Usage object. For information on how to use Getopt::Long::Descriptive, consult its documentation.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $usage = Getopt::Long::Descriptive::Usage-&gt;new(\%arg);
</pre>
<p>You <b>really</b> don't need to call this. GLD will do it for you.</p>
<p>Valid arguments are:</p>

<pre>  options     - an arrayref of options
  leader_text - the text that leads the usage; this may go away!
</pre> <h3>text</h3>
<p>This returns the full text of the usage message.</p> <h3>leader_text</h3>
<p>This returns the text that comes at the beginning of the usage message.</p> <h3>option_text</h3>
<p>This returns the text describing the available options.</p> <h3>warn</h3>
<p>This warns with the usage message.</p> <h3>die</h3>
<p>This throws the usage message as an exception.</p>

<pre>  $usage_obj-&gt;die(\%arg);
</pre>
<p>Some arguments can be provided</p>

<pre>  pre_text  - text to be prepended to the usage message
  post_text - text to be appended to the usage message
</pre>
<p>The &quot;pre_text&quot; and &quot;post_text&quot; arguments are concatenated with the usage message with no line breaks, so supply this if you need them.</p> <h2>AUTHORS</h2>
<ul> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Hans Dieter Pearcey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
