---
title: "Carp::Always(3)"
name: "carp-always"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-always/"
description: "Carp::Always – Warns and dies noisily with stack backtraces"
---

<p>Carp::Always – Warns and dies noisily with stack backtraces</p> <h2>SYNOPSIS</h2>
<pre><code>  use Carp::Always;</code></pre><p>Often used on the command line:</p><pre><code>  perl -MCarp::Always script.pl</code></pre><h2>DESCRIPTION</h2>
<p>This module is meant as a debugging aid. It can be used to make a script complain loudly with stack backtraces when <b>warn()</b>ing or <b>die()</b>ing.</p>
<p>Here are how stack backtraces produced by this module looks:</p>

<pre>  # it works for explicit die's and warn's
  $ perl -MCarp::Always -e 'sub f { die &quot;arghh&quot; }; sub g { f }; g'
  arghh at -e line 1
          main::f() called at -e line 1
          main::g() called at -e line 1
  # it works for interpreter-thrown failures
  $ perl -MCarp::Always -w -e 'sub f { $a = shift; @a = @$a };' \
                           -e 'sub g { f(undef) }; g'
  Use of uninitialized value in array dereference at -e line 1
          main::f('undef') called at -e line 2
          main::g() called at -e line 2
</pre>
<p>In the implementation, the Carp module does the heavy work, through longmess(). The actual implementation sets the signal hooks $SIG{__WARN__} and $SIG{__DIE__} to emit the stack backtraces.</p>
<p>Also, all uses of &quot;carp&quot; and &quot;croak&quot; are made verbose, behaving like &quot;cluck&quot; and &quot;confess&quot;.</p> <h2>METHODS</h2>
<p>Carp::Always implements the following methods.</p> <h3>import</h3>
<pre>  Carp::Always-&gt;import()
</pre>
<p>Enables Carp::Always. Also triggered by statements like</p>

<pre>  use Carp::Always;
  use Carp::Always 0.14;
</pre>
<p>but not by</p>

<pre>  use Carp::Always ();    # does not invoke import()
</pre> <h3>unimport</h3>
<pre>  Carp::Always-&gt;unimport();
</pre>
<p>Disables Carp::Always. Also triggered with</p>

<pre>  no Carp::Always;
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>This module was born as a reaction to a release of Acme::JavaTrace by Sébastien Aperghis-Tramoni. Sébastien also has a newer module called Devel::SimpleTrace with the same code and fewer flame comments on docs. The pruning of the uselessly long docs of this module was prodded by Michael Schwern.</p>
<p>Schwern and others told me &quot;the module name stinked&quot; - it was called &quot;Carp::Indeed&quot;. After thinking long and getting nowhere, I went with nuffin's suggestion and now it is called &quot;Carp::Always&quot;.</p> <h2>SEE ALSO</h2>
<p>Carp</p>
<p>Acme::JavaTrace and Devel::SimpleTrace</p>
<p>Carp::Always::Color</p>
<p>Carp::Source::Always</p>
<p>Devel::Confess</p>
<p>Carp::Always::SyntaxHighlightSource and Carp::Always::DieOnly</p> <h2>BUGS</h2>
<ul> <li>This module does not play well with other modules which fusses around with &quot;warn&quot;, &quot;die&quot;, $SIG{__WARN__}, $SIG{__DIE__}.</li> <li>Test scripts are good. I should write more of these.</li>
</ul>
<p>Please report bugs via GitHub &lt;https://github.com/aferreira/cpan-Carp-Always/issues&gt;</p>
<p>Backlog in CPAN RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Carp-Always&gt;</p> <h2>AUTHOR</h2>
<p>Adriano Ferreira, &lt;ferreira@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2013, 2018 by Adriano Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
