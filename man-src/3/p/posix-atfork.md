---
title: "POSIX::AtFork(3)"
name: "posix-atfork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix-atfork/"
description: "POSIX::AtFork – Hook registrations at fork(2)"
---

<p>POSIX::AtFork – Hook registrations at <a href="/docs/linux/man/2-fork/">fork</a>(2)</p> <h2>SYNOPSIS</h2>
<pre><code>  # POSIX interface:
  use POSIX::AtFork qw(:all);
  
  pthread_atfork(\&amp;prepare, \&amp;parent, \&amp;child);
  # or per-hook interfaces:
  POSIX::AtFork-&gt;add_to_prepare(\&amp;prepare);
  POSIX::AtFork-&gt;add_to_parent(\&amp;parent);
  POSIX::AtFork-&gt;add_to_child(\&amp;child);
  # registered callbacks can be removed
  POSIX::AtFork-&gt;delete_from_prepare(\&amp;prepare);
  POSIX::AtFork-&gt;delete_from_parent( \&amp;parent);
  POSIX::AtFork-&gt;delete_from_child(  \&amp;child);</code></pre><h2>DESCRIPTION</h2>
<p>This module is an interface to <a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a>(3), which registeres handlers called before and after <a href="/docs/linux/man/2-fork/">fork</a>(2).</p> <h2>INTERFACE</h2> <h3>pthread_atfork(\&amp;prepare, \&amp;parent, \&amp;child)</h3>
<p>Registeres hooks called before fork() (<i>&amp;prepare</i>) and after (<i>&amp;parent</i> for the parent, <i>&amp;child</i> for the child).</p>
<p>All callbacks are called with the current opname, namely &quot;fork&quot;, &quot;system&quot;, &quot;backtick&quot;, and etc.</p>
<p>This exportable function is an interface to <a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a>(3).</p> <h3>POSIX::AtFork-&gt;add_to_prepare(\&amp;hook)</h3>
<p>The same as &quot;pthread_atfork(\&amp;hook, undef, undef)&quot;.</p> <h3>POSIX::AtFork-&gt;add_to_parent(\&amp;hook)</h3>
<p>The same as &quot;pthread_atfork(undef, \&amp;hook, undef)&quot;.</p> <h3>POSIX::Atfork-&gt;add_to_child(\&amp;hook)</h3>
<p>The same as &quot;pthread_atfork(undef, undef, \&amp;hook)&quot;.</p> <h3>POSIX::AtFork-&gt;delete_from_prepare(\&amp;hook)</h3>
<p>Deletes <i>&amp;hook</i> from the &quot;prepare&quot; hook list.</p> <h3>POSIX::AtFork-&gt;delete_from_parent(\&amp;hook)</h3>
<p>Deletes <i>&amp;hook</i> from the &quot;parent&quot; hook list.</p> <h3>POSIX::AtFork-&gt;delete_from_child(\&amp;hook)</h3>
<p>Deletes <i>&amp;hook</i> from the &quot;child&quot; hook list.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a></b>(3)</p>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)</p> <h2>AUTHORS</h2>
<p>Fuji, Goro (gfx)</p>
<p>Shulyakovskiy, Nikolay (nikolas)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Fuji, Goro gfx &lt;gfuji@cpan.org&gt;.</p>
<p>Copyright (C) 2020 by Shulyakovskiy, Nikolay nikolas &lt;nikolas@cpan.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself,</p>
