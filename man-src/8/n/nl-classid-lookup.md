---
title: "nl-classid-lookup(8)"
name: "nl-classid-lookup"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nl-classid-lookup/"
description: "nl-classid-lookup – Lookup classid definitions"
---

<p>nl-classid-lookup – Lookup classid definitions</p> <h2>SYNOPSIS</h2>
<pre><code>nl-classid-lookup [-hv] [-r] [--raw] name</code></pre><h2>DESCRIPTION</h2>
<p>nl-classid-lookup searches the classid database for a matching entry. It is used to resolve qdisc/class names to classid values and vice versa.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Print versioning information to console and exit.</dd> 
<dt><b>-r</b> or <b>--reverse</b></dt> 
<dd>Do a reverse lookup. Lookup a classid and print its name.</dd> 
<dt><b>--raw</b></dt> 
<dd>Print the raw classid in hexadecimal format, do not pretty print it.  </dd>
</dl> <h2>USAGE</h2>
<p>Resolve the qdisc/class name &quot;interactive&quot;:</p>

<p># nl-classid-lookup interactive</p>
<p>Lookup the name of classid 1:2:</p>

<p># nl-classid-lookup -r 1:2</p>
 <h2>FILES</h2>
<p>/etc/libnl/classid</p>
 <h2>AUTHOR</h2>
<p>Thomas Graf is the original author and current maintainer of libnl and libnl tools. Many people have contributed to it since.</p>
