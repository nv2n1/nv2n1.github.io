---
title: "kswitch.heimdal(1)"
name: "kswitch-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kswitch-heimdal/"
description: "kswitch – switch between default credential caches"
---

<p><code>kswitch</code> – switch between default credential caches</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kswitch</code></td> <td>[<code>-t</code> <var>type</var> | <code>--type=</code><var>type</var>] [<code>-c</code> <var>cache</var> | <code>--cache=</code><var>cache</var>] [<code>-p</code> <var>principal</var> | <code>--principal=</code><var>principal</var>] [<code>-i</code> | <code>--interactive</code>] [<code>--version</code>] [<code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Supported options:</p>
<dl> 
<dt><code>-t</code> <var>type</var>, <code>--type=</code><var>type</var></dt> 
<dd>type of credential cache</dd> 
<dt><code>-c</code> <var>cache</var>, <code>--cache=</code><var>cache</var></dt> 
<dd>name of credential cache to switch to</dd> 
<dt><code>-p</code> <var>principal</var>, <code>--principal=</code><var>principal</var></dt> 
<dd>name of principal to switch to</dd> 
<dt><code>-i</code>, <code>--interactive</code></dt> 
<dd>interactive switching between credentials.</dd> 
<dt><code>--version</code></dt> 
<dd>print version</dd> 
<dt><code>--help</code></dt> <dd style="width: auto;"> </dd>
</dl>
