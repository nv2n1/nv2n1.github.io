---
title: "lib::core::only(3)"
name: "lib-core-only"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lib-core-only/"
description: "lib::core::only – Remove all non-core paths from @INC to avoid site/vendor dirs"
---

<p>lib::core::only – Remove all non-core paths from @INC to avoid site/vendor dirs</p> <h2>SYNOPSIS</h2>
<pre><code>  use lib::core::only; # now @INC contains only the two core directories</code></pre><p>To get only the core directories plus the ones for the local::lib in scope:</p><pre><code>  $ perl -mlocal::lib -Mlib::core::only -Mlocal::lib=~/perl5 myscript.pl</code></pre><p>To attempt to do a self-contained build (but note this will not reliably propagate into subprocesses, see the CAVEATS below):</p><pre><code>  $ PERL5OPT='-mlocal::lib -Mlib::core::only -Mlocal::lib=~/perl5' cpan</code></pre><p>Please note that it is necessary to use "local::lib" twice for this to work. First so that "lib::core::only" doesn't prevent "local::lib" from loading (it's not currently in core) and then again after "lib::core::only" so that the local paths are not removed.</p><h2>DESCRIPTION</h2>
<p>lib::core::only is simply a shortcut to say &quot;please reduce my @INC to only the core lib and archlib (architecture-specific lib) directories of this perl&quot;.</p>
<p>You might want to do this to ensure a local::lib contains only the code you need, or to test an App::FatPacker tree, or to avoid known bad vendor packages.</p>
<p>You might want to use this to try and install a self-contained tree of perl modules. Be warned that that probably won't work (see &quot;CAVEATS&quot;).</p>
<p>This module was extracted from local::lib's --self-contained feature, and contains the only part that ever worked. I apologise to anybody who thought anything else did.</p> <h2>CAVEATS</h2>
<p>This does <b>not</b> propagate properly across perl invocations like local::lib's stuff does. It can't. It's only a module import, so it <b>only affects the</b> <b>specific perl VM instance in which you load and </b><b>import()</b><b> it</b>.</p>
<p>If you want to cascade it across invocations, you can set the PERL5OPT environment variable to '-Mlib::core::only' and it'll sort of work. But be aware that taint mode ignores this, so some modules' build and test code probably will as well.</p>
<p>You also need to be aware that perl's command line options are not processed in order - -I options take effect before -M options, so</p>

<pre>  perl -Mlib::core::only -Ilib
</pre>
<p>is unlike to do what you want - it's exactly equivalent to:</p>

<pre>  perl -Mlib::core::only
</pre>
<p>If you want to combine a core-only @INC with additional paths, you need to add the additional paths using -M options and the lib module:</p>

<pre>  perl -Mlib::core::only -Mlib=lib
  # or if you're trying to test compiled code:
  perl -Mlib::core::only -Mblib
</pre>
<p>For more information on the impossibility of sanely propagating this across module builds without help from the build program, see &lt;http://www.shadowcat.co.uk/blog/matt-s-trout/tainted-love&gt; - and for ways to achieve the old --self-contained feature's results, look at App::FatPacker's tree function, and at App::cpanminus's --local-lib-contained feature.</p> <h2>AUTHOR</h2>
<p>Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</p> <h2>LICENSE</h2>
<p>This library is free software under the same terms as perl itself.</p> <h2>COPYRIGHT</h2>
<p>(c) 2010 the lib::core::only &quot;AUTHOR&quot; as specified above.</p>
