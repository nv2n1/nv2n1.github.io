---
title: "Rex::Commands::MD5(3)"
name: "rex-commands-md5"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-md5/"
description: "Rex::Commands::MD5 – Calculate MD5 sum of files"
---

<p>Rex::Commands::MD5 – Calculate MD5 sum of files</p> <h2>DESCRIPTION</h2>
<p>With this module you calculate the md5 sum of a file.</p>
<p>This is just a helper function and will not be reported.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::MD5;
 my $md5 = md5($file);</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>md5($file)</h3>
<p>This function will return the MD5 checksum (hexadecimal) for the given file.</p>

<pre> task &quot;checksum&quot;, &quot;server01&quot;, sub {
   say md5(&quot;/etc/passwd&quot;);
 };
</pre>
