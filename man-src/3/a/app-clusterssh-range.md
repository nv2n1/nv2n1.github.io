---
title: "App::ClusterSSH::Range(3)"
name: "app-clusterssh-range"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-range/"
description: "ClusterSSH::Range – Object representing expandable ranges"
---

<p>ClusterSSH::Range – Object representing expandable ranges</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::ClusterSSH::Range;
    my $range=App::ClusterSSH::Range-&gt;new();
    my @list = $range-&gt;expand('range{0..5}');</code></pre><h2>DESCRIPTION</h2>
<p>Perform string expansion looking for ranges before then finishing off using &quot;File::Glob::bsd_glob&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>$range = App::ClusterSSH::Range-&gt;<b>new()</b>;</dt> 
<dd>Create a new object to perform range processing</dd> 
<dt>@expanded = $range-&gt;expand(@strings);</dt> 
<dd>Expand the given strings. Ranges are checked for and processed. The resulting string is then put through File::Glob::bsd_glob before being returned. <p>Ranges are of the form:</p>  <pre> base{start..stop}
 a{0..3} =&gt; a0 a1 a2 a3 
 b{4..6,9,12..14} =&gt; b4 b5 b6 b9 b12 b13 b14
    </pre> </dd>
</dl>
