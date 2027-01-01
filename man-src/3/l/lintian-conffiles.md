---
title: "Lintian::Conffiles(3)"
name: "lintian-conffiles"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-conffiles/"
description: "Lintian::Conffiles – access to collected control data for conffiles"
---

<p>Lintian::Conffiles – access to collected control data for conffiles</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Processable;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Conffiles provides an interface to control data for conffiles.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>by_file</dt> 
 
<dt>parse</dt> 
 
<dt>all_entries</dt> 
<dd>Returns a list of absolute filenames found for conffiles.</dd> 
<dt>is_known (FILE)</dt> 
<dd>Returns a truth value if FILE is listed in the conffiles control file. If the control file is not present or FILE is not listed in it, it returns &quot;undef&quot;. <p>Note that FILE should be the filename relative to the package root (even though the control file uses absolute paths). If the control file does relative paths, they are assumed to be relative to the package root as well (and used without warning).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
