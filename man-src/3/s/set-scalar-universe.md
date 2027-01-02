---
title: "Set::Scalar::Universe(3)"
name: "set-scalar-universe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-scalar-universe/"
description: "Set::Scalar::Universe – universes for set members"
---

<p>Set::Scalar::Universe – universes for set members</p> <h2>SYNOPSIS</h2>
<pre><code>Do not use directly.</code></pre><h2>DESCRIPTION</h2>
<p>There are only two guaranteed interfaces, both sort of indirect.</p>
<p>The first one is accessing the universe of a set:</p>

<pre>    $set-&gt;universe
</pre>
<p>This contains the members of the universe</p>

<pre>    $set-&gt;universe-&gt;members
</pre>
<p>of the $set.</p>
<p>The second supported interface is displaying set universes.</p>

<pre>    print $set-&gt;universe, &quot;\n&quot;;
</pre>
<p>This will display the members of the set inside square brackets: [], as opposed to sets, which have their members shown inside parentheses: ().</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p>
