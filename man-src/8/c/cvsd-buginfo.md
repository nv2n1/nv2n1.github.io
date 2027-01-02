---
title: "cvsd-buginfo(8)"
name: "cvsd-buginfo"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvsd-buginfo/"
description: "cvsd-buginfo – print out cvsd configuration information for bug reports"
---

<p>cvsd-buginfo – print out cvsd configuration information for bug reports</p> <h2>SYNOPSIS</h2>
<pre><code>cvsd-buginfo [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>cvsd-buginfo</b> writes out configuration information, including cvsd.conf, chroot jail layout and repository configuration to standard output.</p> <h2>OPTIONS</h2>
<p><b>cvsd-buginfo</b> accepts the following options:</p>
<dl> 
<dt><b>-f, --config=FILE</b></dt> 
<dd>Use FILE as configfile (default is /etc/cvsd/cvsd.conf).</dd> 
<dt><b>-a, --quiet, --silent</b></dt> 
<dd>Hide warnings that indicate possible problems.</dd> 
<dt><b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cvsd</b>(8), <b>cvsd.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
