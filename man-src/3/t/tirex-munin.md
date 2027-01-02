---
title: "Tirex::Munin(3)"
name: "tirex-munin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-munin/"
description: "Tirex::Munin – Parent class for Munin scripts"
---

<p>Tirex::Munin – Parent class for Munin scripts</p> <h2>SYNOPSIS</h2>
<pre><code> my $m = Tirex::Munin::SomeSubclass-&gt;new(...)
 if ($ARGV[0] eq 'config') {
     print $m-&gt;config();
 } else {
     $m-&gt;init(...) or die;
     print $m-&gt;fetch();
 }</code></pre><h2>DESCRIPTION</h2>
<p>Parent class for Munin scripts. This class is never instantiated, create subclasses instead.</p> <h2>METHODS</h2> <h3>Tirex::Munin::SomeSubclass-&gt;new( map =&gt; [ 'map1', 'map2' ], z =&gt; [$zr1, $zr2] )</h3>
<p>Create new munin object.</p> <h3>$m-&gt;do(...)</h3>
<p>Do the right Munin action depending on command line.</p>
<p>All command line args are passed to <b>init_data()</b>.</p> <h3>$m-&gt;<b>init()</b></h3>
<p>Initialize config source.</p>
<p>This method is called from <b>new()</b>, in the Tirex::Munin class it does nothing, but can be overwritten in subclasses.</p> <h3>$m-&gt;<b>config()</b></h3>
<p>Return config in Munin format.</p>
<p>This method must be overwritten in subclasses.</p> <h3>$m-&gt;<b>init_data()</b></h3>
<p>Initialize data source.</p>
<p>This method must be called before <b>fetch()</b>, in the Tirex::Munin class it does nothing, but can be overwritten in subclasses.</p> <h3>$m-&gt;<b>fetch()</b></h3>
<p>Return data in Munin format.</p>
<p>This method must be overwritten in subclasses.</p> <h3>Tirex::Munin::make_id($name)</h3>
<p>Create Id from name by changing all characters except A-Z, a-z, and 0-9 to a _ (underscore).</p>
