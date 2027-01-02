---
title: "Minion::Iterator(3)"
name: "minion-iterator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-iterator/"
description: "Minion::Iterator – Minion iterator"
---

<p>Minion::Iterator – Minion iterator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Minion::Iterator;
  my $iter = Minion::Iterator-&gt;new(minion  =&gt; $minion, options =&gt; {states =&gt; ['inactive']});</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Iterator is an iterator for Minion listing methods.</p> <h2>ATTRIBUTES</h2>
<p>Minion::Iterator implements the following attributes.</p> <h3>fetch</h3>
<pre>  my $fetch = $iter-&gt;fetch;
  $iter     = $iter-&gt;fetch(2);
</pre>
<p>Number of results to cache, defaults to 10.</p> <h3>minion</h3>
<pre>  my $minion = $iter-&gt;minion;
  $iter      = $iter-&gt;minion(Minion-&gt;new);
</pre>
<p>Minion object this job belongs to.</p> <h3>options</h3>
<pre>  my $options = $iter-&gt;options;
  $iter       = $iter-&gt;options({states =&gt; ['inactive']});
</pre>
<p>Options to be passed to &quot;list_jobs&quot; in Minion::Backend or &quot;list_workers&quot; in Minion::Backend.</p> <h2>METHODS</h2>
<p>Minion::Iterator inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>each</h3>
<pre>  $iter-&gt;each(sub {...});
</pre>
<p>Evaluate callback for each element in collection. The element will be the first argument passed to the callback, and is also available as $_.</p> <h3>next</h3>
<pre>  my $value = $iter-&gt;next;
</pre>
<p>Get next value.</p> <h3>total</h3>
<pre>  my $num = $iter-&gt;total;
</pre>
<p>Total number of results. If results are removed in the backend while iterating, this number will become an estimate that gets updated every time new results are fetched.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
