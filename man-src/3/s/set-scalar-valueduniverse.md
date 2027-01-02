---
title: "Set::Scalar::ValuedUniverse(3)"
name: "set-scalar-valueduniverse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-scalar-valueduniverse/"
description: "Set::Scalar::ValuedUniverse – universes for valued set members"
---

<p>Set::Scalar::ValuedUniverse – universes for valued set members</p> <h2>SYNOPSIS</h2>
<pre><code>Do not use directly.</code></pre><h2>DESCRIPTION</h2>
<p>There are only two guaranteed interfaces, both sort of indirect.</p>
<p>The first one is accessing the universe of a valued set:</p>

<pre>    $valued_set-&gt;universe
</pre>
<p>This contains the members of the universe</p>

<pre>    $valued_set-&gt;universe-&gt;members
</pre>
<p>of the $valued_set.</p>
<p>The second supported interface is displaying universes of valued sets.</p>

<pre>    print $valued_set-&gt;universe, &quot;\n&quot;;
</pre>
<p>This will display the members of the valued set inside square brackets: [], as opposed to valued sets, which have their members shown inside parentheses: ().</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p>
