---
title: "kw-codestyle(1)"
name: "kw-codestyle"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-codestyle/"
description: "kw-codestyle – Checkpatch wrapper -"
---

<p>kw-codestyle - Checkpatch wrapper -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (c | codestyle)
kw (c | codestyle) [&lt;directory&gt; | &lt;file&gt; | &lt;patch&gt;]
kw (c | codestyle) [--verbose] [&lt;directory&gt; | &lt;file&gt; | &lt;patch&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>checkpatch</b> tool is one of the most fabulous scripts provided by the Linux Kernel to help developers follow the code style adopted by the project. This command is a wrapper for <b>checkpatch</b>, with the goal of simplifying the use of this tool; notice that you can specify a single file, an entire directory, or a single patch.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>&lt;directory&gt;, &lt;file&gt;, &lt;patch&gt;:</b></dt> 
<dd>Define which files to run checkpatch on. Defaults to current working directory if it is a kernel tree.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Display commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>For checking the code style:</p> 
<pre>cd &lt;kernel-path&gt;
kw c drivers/iio/dummy/
kw c drivers/iio/dummy/iio_simple_dummy.c
</pre>
