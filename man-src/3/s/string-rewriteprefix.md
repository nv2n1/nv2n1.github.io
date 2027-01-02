---
title: "String::RewritePrefix(3)"
name: "string-rewriteprefix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-rewriteprefix/"
description: "String::RewritePrefix – rewrite strings based on a set of known prefixes"
---

<p>String::RewritePrefix – rewrite strings based on a set of known prefixes</p> <h2>VERSION</h2>
<p>version 0.009</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::RewritePrefix;
  my @to_load = String::RewritePrefix-&gt;rewrite(
    { '' =&gt; 'MyApp::', '+' =&gt; '' },
    qw(Plugin Mixin Addon +Corporate::Thinger),
  );
  # now you have:
  qw(MyApp::Plugin MyApp::Mixin MyApp::Addon Corporate::Thinger)</code></pre><p>You can also import a rewrite routine:</p><pre><code>  use String::RewritePrefix rewrite =&gt; {
    -as =&gt; 'rewrite_dt_prefix',
    prefixes =&gt; { '' =&gt; 'MyApp::', '+' =&gt; '' },
  };
  my @to_load = rewrite_dt_prefix( qw(Plugin Mixin Addon +Corporate::Thinger));
  # now you have:
  qw(MyApp::Plugin MyApp::Mixin MyApp::Addon Corporate::Thinger)</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>rewrite</h3>
<pre>  String::RewritePrefix-&gt;rewrite(\%prefix, @strings);
</pre>
<p>This rewrites all the given strings using the rules in %prefix. Its keys are known prefixes for which its values will be substituted. This is performed in longest-first order, and only one prefix will be rewritten.</p>
<p>If the prefix value is a coderef, it will be executed with the remaining string as its only argument. The return value will be used as the prefix.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
