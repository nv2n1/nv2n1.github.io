---
title: "Minion::Util(3)"
name: "minion-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-util/"
description: "Minion::Util – Minion utility functions"
---

<p>Minion::Util – Minion utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Minion::Util qw(desired_tasks);</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Util provides utility functions for Minion.</p> <h2>FUNCTIONS</h2>
<p>Minion::Util implements the following functions, which can be imported individually.</p> <h3>desired_tasks</h3>
<pre>  my $desired_tasks = desired_trasks $limits, $available_tasks, $active_tasks;
</pre>
<p>Enforce limits and generate list of currently desired tasks.</p>

<pre>  # ['bar']
  desired_trasks {foo =&gt; 2}, ['foo', 'bar'], ['foo', 'foo'];
</pre> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
