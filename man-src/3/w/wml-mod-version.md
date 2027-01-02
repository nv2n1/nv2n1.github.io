---
title: "wml::mod::version(3)"
name: "wml-mod-version"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-mod-version/"
description: "wml::mod::version – Checks WML version number"
---

<p>wml::mod::version – Checks WML version number</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::mod::version
 &lt;require 1.7.1 /&gt;</code></pre><h2>DESCRIPTION</h2>
<p>As WML evolves, some new features appear and some input files requires new version to be processed. This include file provides the &quot;&lt;require&gt;&quot; tag, which checks whether running WML program is new enough to process input file.</p> <h2>ATTRIBUTES</h2>
<p>The &quot;&lt;require&gt;&quot; tag takes an argument : the WML version number needed to process the file in which this tag appears. This number is a dot separated list of 3 numbers, from left to right : version, revision and patchlevel.</p>
<p>Comparison between numbers is numerical, so that 1.7.50 &gt; 1.7.6</p> <h2>AUTHOR</h2>
<pre> Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P2
 External: --
</pre>
