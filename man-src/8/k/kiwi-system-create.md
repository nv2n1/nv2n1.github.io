---
title: "kiwi::system::create(8)"
name: "kiwi-system-create"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-system-create/"
description: "kiwi::system::create – Create image from prepared root system"
---

<p>kiwi::system::create – Create image from prepared root system</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng system create -h | --help
kiwi-ng system create --root=&lt;directory&gt; --target-dir=&lt;directory&gt;
    [--signing-key=&lt;key-file&gt;...]
kiwi-ng system create help</code></pre><h2>DESCRIPTION</h2>
<p>Create an image from the previously prepared image root directory. The <b>kiwi</b> <b>create</b> command is normally issued after the <b>kiwi prepare</b> command, and it builds the requested image type in the specified target directory.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--root<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The path to the image root directory. This directory is normally created by the <b>kiwi prepare</b> command. Keep in mind that if the specified directory is not created using the <b>kiwi prepare</b> command, KIWI NG stores image build metadata in the <b>image/</b> directory. This directory must exist for the <b>kiwi create</b> command to work correctly.</dd> 
<dt><b>--target-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The path to store the build results.</dd> 
<dt><b>--signing-key<b>=</b></b><i><b>&lt;key-file&gt;</b></i></dt> 
<dd>A trusted key file to be imported into the package manager's database before performing any operation. This is useful if an image build validates repository and package signatures during build time. In the create step, this option only affects the boot image. This option can be specified multiple times.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
