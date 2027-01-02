---
title: "Digest::JHash(3)"
name: "digest-jhash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-jhash/"
description: "Digest::JHash – Perl extension for 32 bit Jenkins Hashing Algorithm"
---

<p>Digest::JHash – Perl extension for 32 bit Jenkins Hashing Algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    use Digest::JHash qw(jhash);
    $digest = jhash($data);
    # note that calling jhash() directly like this is the fastest way:
    $digest = Digest::JHash::jhash($data);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Digest::JHash&quot; module allows you to use the fast JHash hashing algorithm developed by Bob Jenkins from within Perl programs. The algorithm takes as input a message of arbitrary length and produces as output a 32-bit &quot;message digest&quot; of the input in the form of an unsigned long integer.</p>
<p>Call it a low calorie version of MD5 if you like.</p>
<p>See http://burtleburtle.net/bob/hash/doobs.html for more information.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>jhash($data)</dt> 
<dd>This function will calculate the JHash digest of the &quot;message&quot; in $data and return a 32 bit integer result (an unsigned long in the C)</dd>
</dl> <h2>EXPORTS</h2>
<p>None by default but you can have the <b>jhash()</b> function if you ask nicely. See below for reasons not to use Exporter (it is slower than a direct call)</p> <h2>SPEED NOTE</h2>
<p>If speed is a major issue it is roughly twice as fast to do call the <b>jhash()</b> function like Digest::JHash::jhash('message') than it is to import the <b>jhash()</b> method using Exporter so you can call it as simply jhash('message'). There is a short script that demonstrates the speed of different calling methods (direct, OO and Imported) in examples/oo_vs_func.pl</p> <h2>AUTHORS</h2>
<p>The JHash implementation was written by Bob Jenkins &lt;bob_jenkins [at] burtleburtle [dot] net&gt;.</p>
<p>This perl extension was written by Andrew Towers &lt;mariofrog [at] bigpond [dot] com&gt;.</p>
<p>A few mods were added by James Freeman &lt;airmedical [at] gmail [dot] com&gt;).</p> <h2>SEE ALSO</h2>
<p>http://burtleburtle.net/bob/hash/doobs.html</p> <h2>LICENSE</h2>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the terms of the Artistic License 2.0. A copy is include in this distribution.</p>
