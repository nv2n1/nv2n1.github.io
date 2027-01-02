---
title: "kmk_redirect(1)"
name: "kmk_redirect"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmk_redirect/"
description: "kmk – framework for writing simple makefiles for complex tasks"
---

<p><b>kmk</b> - framework for writing simple makefiles for complex tasks</p>
 <h2>SYNOPSIS</h2>
<pre><code>kmk [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>kmk and its helper tools are an extension to GNU make to ease writing portable Makefile.</p>
<p>The goals of the kBuild framework:</p>
<p> <br/> - Similar behavior cross all supported platforms. <br/> - Flexibility, don't create unnecessary restrictions preventing ad-hoc solutions. <br/> - Makefile can very simple to write and maintain.</p>
<p>There are four concepts being tried out in the current kBuild incaration:</p>
<p> <br/> - One configuration file for a subtree automatically included. <br/> - Target configuration templates as the primary mechanism for makefile simplification. <br/> - Tools and SDKs for helping out the templates with flexibility. <br/> - Non-recursive makefile method by using sub-makefiles.</p>
<p>kBuild does not provide any facilities for checking compiler/library/header configurations, that's not in its scope. If this is important for your project, check out the autoconf tool in the GNU build system. It is possible to use kBuild together with autoconf if you like, but you might just as well use the full GNU package.</p>
<p>On Debian systems, the kBuild binaries can be found in <i>/usr/bin</i> and its data files in <i>/usr/share/kBuild</i>.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-make/">make</a></i>(1)</p>
 <h2>HOMEPAGE</h2>
<p>More information about kBuild project can be found at &lt;<i>http://svn.netlabs.org/kbuild/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>kBuild was written by Knut St. Osmundsen &lt;<i>bird-kBuild-spam@anduin.net</i>&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;<i>daniel@debian.org</i>&gt;, for the Debian project (but may be used by others).</p>
