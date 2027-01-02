---
title: "String::Flogger(3)"
name: "string-flogger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-flogger/"
description: "String::Flogger – string munging for loggers"
---

<p>String::Flogger – string munging for loggers</p> <h2>VERSION</h2>
<p>version 1.101246</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::Flogger qw(flog);
  my @inputs = (
    'simple!',
    [ 'slightly %s complex', 'more' ],
    [ 'and inline some data: %s', { look =&gt; 'data!' } ],
    [ 'and we can defer evaluation of %s if we want', sub { 'stuff' } ],
    sub { 'while avoiding sprintfiness, if needed' },
  );
  say flog($_) for @inputs;</code></pre><p>The above will output:</p><pre><code>  simple!
  slightly more complex
  and inline some data: {{{ "look": "data!" }}}
  and we can defer evaluation of stuff if we want
  while avoiding sprintfiness, if needed</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>flog</h3>
<p>This method is described in the synopsis.</p> <h3>format_string</h3>
<pre>  $flogger-&gt;format_string($fmt, \@input);
</pre>
<p>This method is used to take the formatted arguments for a format string (when &quot;flog&quot; is passed an arrayref) and turn it into a string. By default, it just uses &quot;&quot;sprintf&quot; in perlfunc&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Randy Stauner &lt;randy@magnificent-tears.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
