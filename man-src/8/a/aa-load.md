---
title: "aa-load(8)"
name: "aa-load"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-load/"
description: "aa-load – load precompiled AppArmor policy from cache location(s)"
---

<p>aa-load – load precompiled AppArmor policy from cache location(s)</p> <h2>SYNOPSIS</h2>
<pre><code>aa-load [options] (cache file|cache dir|cache base dir)+</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-load</b> loads precompiled AppArmor policy from the specified locations.</p> <h2>OPTIONS</h2>
<p><b>aa-load</b> accepts the following arguments:</p>
<dl> 
<dt>-f, --force</dt> 
<dd>Force <b>aa-load</b> to load a policy even if its abi does not match the kernel abi.</dd> 
<dt>-d, --debug</dt> 
<dd>Display debug messages.</dd> 
<dt>-v, --verbose</dt> 
<dd>Display progress and error messages.</dd> 
<dt>-n, --dry-run</dt> 
<dd>Do not actually load the specified policy/policies into the kernel.</dd> 
<dt>-h, --help</dt> 
<dd>Display a brief usage guide.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Upon exiting, <b>aa-load</b> returns 0 upon success and 1 upon an error loading the precompiled policy.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), and &lt;https://wiki.apparmor.net&gt;.</p>
