---
title: "Getopt::Complete::Compgen(3)"
name: "getopt-complete-compgen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-complete-compgen/"
description: "Getopt::Complete::Compgen – standard tab-completion callbacks"
---

<p>Getopt::Complete::Compgen – standard tab-completion callbacks</p> <h2>VERSION</h2>
<p>This document describes Getopt::Complete::Compgen 0.26.</p> <h2>SYNOPSIS</h2>
<pre><code> # A completion spec can use any of the following, specified by a single
 # word, or a single character, automatically:
 
 use Getopt::Complete(
    'myfile'    =&gt; 'files',         # or 'f'
    'mydir'     =&gt; 'directories',   # or 'd'
    'mycommand' =&gt; 'commands',      # or 'c'
    'myuser'    =&gt; 'users',         # or 'u'
    'mygroup'   =&gt; 'groups',        # or 'd'
    'myenv'     =&gt; 'environment',   # or 'e'
    'myservice' =&gt; 'services',      # or 's'
    'myalias'   =&gt; 'aliases',       # or 'a'
    'mybuiltin' =&gt; 'builtins'       # or 'b'
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains subroutines which can be used as callbacks with Getopt::Complete, and which implement all of the standard completions supported by the bash &quot;compgen&quot; builtin.</p>
<p>Running &quot;compgen -o files abc&quot; will produce the completion list as though the user typed &quot;abc&lt;TAB&gt;&quot;, with the presumption the user is attempting to complete file names.</p>
<p>This module provides a subroutine names &quot;files&quot;, with an alias named &quot;f&quot;, which returns the same list.</p>
<p>The subroutine is suitable for use in a callback in a Getopt::Complete competion specification.</p>
<p>It does the equivalent for directories, executable commands, users, groups, environment variables, services, aliases and shell builtins.</p>
<p>These are the same:</p>

<pre> @matches = Getopt::Complete::Compgen::files(&quot;whatevercommand&quot;,&quot;abc&quot;,&quot;whateverparam&quot;,$whatever_other_args);
 
 @same = `bash -c &quot;compgen -f sometext&quot;`;
 chomp @same;
</pre>
<p>These are equivalent in any spec:</p>

<pre>   \&amp;Getopt::Complete::Compgen::files
   \&amp;Getopt;:Complete::Compgen::f
  'Getopt::Complete::Compgen::files'
  'Getopt;:Complete::Compgen::f'
  'files'
  'f'
</pre> <h2>SEE ALSO</h2>
<p>Getopt::Complete</p>
<p>The manual page for bash details the bash built-in command &quot;compgen&quot;, which this wraps.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Scott Smith and Washington University School of Medicine</p> <h2>AUTHORS</h2>
<p>Scott Smith (sakoht at cpan .org)</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
