---
title: "Tirex::Source::Test(3)"
name: "tirex-source-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-source-test/"
description: "Tirex::Source::Test – Dummy source for testing"
---

<p>Tirex::Source::Test -- Dummy source for testing</p> <h2>SYNOPSIS</h2>
<pre><code> my $source = Tirex::Source::Test-&gt;new('x');
 $source-&gt;notify();</code></pre><h2>DESCRIPTION</h2>
<p>Dummy source for testing notifies.</p> <h2>METHODS</h2> <h3>Tirex::Source::Test-&gt;new($x)</h3>
<p>Create new object. The parameter will be returned on notify calls.</p> <h3>$source-&gt;<b>notify()</b></h3>
<p>Returns the parameter that was given when the class was created.</p>
