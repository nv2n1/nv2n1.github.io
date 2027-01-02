---
title: "kiwi::system::update(8)"
name: "kiwi-system-update"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-system-update/"
description: "kiwi::system::update – Update/Upgrade image root system"
---

<p>kiwi::system::update – Update/Upgrade image root system</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng system update -h | --help
kiwi-ng system update --root=&lt;directory&gt;
    [--add-package=&lt;name&gt;...]
    [--delete-package=&lt;name&gt;...]
kiwi-ng system update help</code></pre><h2>DESCRIPTION</h2>
<p>Update a previously prepared image root tree. The update command refreshes the contents of the root directory according to the repository setup of the image XML description. The update command can also be used to add or remove packages from the image root tree.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--add-package<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specify a package to add (install). The option can be specified multiple times.</dd> 
<dt><b>--delete-package<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specify a package to delete. The option can be specified multiple times.</dd> 
<dt><b>--root<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>Path to the root directory of the image.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
