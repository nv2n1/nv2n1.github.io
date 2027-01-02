---
title: "dpt-ci-failures(1)"
name: "dpt-ci-failures"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-ci-failures/"
description: "dpt-ci-failures – query ci.debian.net for autopkgtest failures"
---

<p>dpt-ci-failures – query ci.debian.net for autopkgtest failures</p> <h2>SYNOPSIS</h2>
<pre><code>dpt ci-failures [-d &lt;distribution&gt;] [-A &lt;architecture&gt;] [-anbhmI]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d &lt;distribution&gt;</b></dt> 
<dd>Defaults to <i>unstable</i>.</dd> 
<dt><b>-A &lt;architecture&gt;</b></dt> 
<dd>Defaults to <i>amd64</i>.</dd> 
<dt><b>-a</b></dt> 
<dd>Show more (&quot;all&quot;) results (slow). By default only packages matching /perl/ and the latest versions are shown.</dd> 
<dt><b>-b</b></dt> 
<dd>Additionally show RC bugs for the found packages.</dd> 
<dt><b>-I</b></dt> 
<dd>Additionally show the run id for the last run (suitable for retrying a test via the ci.debian.net API.)</dd> 
<dt><b>-h</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-m</b></dt> 
<dd>Show full manpage.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>None.</p> <h2>FILES</h2>
<p>A file called <i>ci.debian.net-packages-$dist-$arch.json</i> is stored in <i>$XDG_CACHE_HOME</i><i>/pkg-perl-tools</i> or <i></i><i>$HOME</i><i>/.cache/pkg-perl-tools</i>.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>    Copyright 2017-2018, Niko Tyni &lt;ntyni@debian.org&gt;
              2017-2024, gregor herrmann &lt;gregoa@debian.org&gt;
    This program is free software. You may distribute it under the same
    terms as Perl.
</pre>
