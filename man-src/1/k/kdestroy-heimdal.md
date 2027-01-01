---
title: "kdestroy.heimdal(1)"
name: "kdestroy-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdestroy-heimdal/"
description: "kdestroy – remove one credential or destroy the current ticket file"
---

<p><code>kdestroy</code> – remove one credential or destroy the current ticket file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kdestroy</code></td> <td>[<code>-c</code> <var>cachefile</var>] [<code>--credential=</code><var>principal</var>] [<code>--cache=</code><var>cachefile</var>] [<code>-A</code> | <code>--all</code>] [<code>--no-unlog</code>] [<code>--no-delete-v4</code>] [<code>--version</code>] [<code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kdestroy</code> removes one credential or the current set of tickets.</p>
<p>Supported options:</p>
<dl> 
<dt><code>-credential=</code><var>principal</var></dt> 
<dd>remove <var>principal</var> from the credential cache if it exists.</dd> 
<dt><code>-c</code> <var>cachefile</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-cache=</code><var>cachefile</var></dt> 
<dd>The cache file to remove.</dd> 
<dt><code>-A</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--all</code></dt> 
<dd>remove all credential caches.</dd> 
<dt><code>--no-unlog</code></dt> 
<dd>Do not remove AFS tokens.</dd> 
<dt><code>--no-delete-v4</code></dt> 
<dd>Do not remove v4 tickets.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kinit/">kinit</a>(1), <a href="/docs/linux/man/1-klist/">klist</a>(1)</p>
