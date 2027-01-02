---
title: "bundle-clean(1)"
name: "bundle-clean"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-clean/"
description: "bundle-clean – Cleans up unused gems in your bundler directory"
---

<p><b>bundle-clean</b> - Cleans up unused gems in your bundler directory</p> <h2>SYNOPSIS</h2>
<pre><code>bundle clean [--dry-run] [--force]</code></pre><h2>DESCRIPTION</h2>
<p>This command will remove all unused gems in your bundler directory. This is useful when you have made many changes to your gem dependencies.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>Print the changes, but do not clean the unused gems.</dd> 
<dt><b>--force</b></dt> 
<dd>Forces cleaning up unused gems even if Bundler is configured to use globally installed gems. As a consequence, removes all system gems except for the ones in the current application.  </dd>
</dl>
