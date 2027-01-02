---
title: "mount.fuse-ext2(8)"
name: "mount-fuse-ext2"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-fuse-ext2/"
description: "fuse-ext2 – fuse2fs compatibility wrapper"
---

<p><code>fuse-ext2</code> – fuse2fs compatibility wrapper</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fuse-ext2</code></td> <td>[<code>-hv</code>] [<code>-o</code> <code>ro</code>|<code>force</code>|<code>allow_others</code>[,…]]… <var>device</var>|<var>image</var> <var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This wrapper provides the <code>fuse-ext2</code> interface via fuse2fs(1), which you should migrate to instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show usage string.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Ignored.</dd> 
<dt><code>-o</code>, <code>--options</code> <var>option</var>[,…]</dt> 
<dd><a href="/docs/linux/man/8-mount-fuse3/">mount.fuse3</a>(8) options, of which these are handled specially: <dl> 
<dt><code>ro</code></dt> 
<dd>Mount read-only.</dd> 
<dt><code>rw</code></dt> 
<dd>Mount read-write <i>if</i> <code>force</code> also given. This is the default.</dd> 
<dt><code>rw+</code></dt> 
<dd>Same as <code>-o</code> <code>rw</code>,<code>force</code></dd> 
<dt><code>silent</code></dt> 
<dd>Ignored.</dd> 
<dt><code>force</code></dt> 
<dd>If <code>rw</code>, mount read-write.</dd> </dl> all other <var>option</var>s are forwarded to <code>fuse2fs</code> directly. <p>If <code>rw</code> but not <code>force</code>, the mount is read-only and a warning is issued.</p> </dd>
</dl>
