---
title: "dnsjit.core.loader(3)"
name: "dnsjit-core-loader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-loader/"
description: "dnsjit.core.loader – Dynamic library loader"
---

<p>dnsjit.core.loader – Dynamic library loader</p> <h2>SYNOPSIS</h2>
<pre><code>local loader = require("dnsjit.core.loader")
loader.load("example-input-zero/zero")</code></pre><h2>DESCRIPTION</h2>
<p>Module for loading dynamic libraries (.so) in more ways then LuaJIT can. This is mainly used in external modules.</p> <h3>Functions</h3>
<dl> 
<dt><b>Loader.load</b>(name, global)</dt> 
<dd>Search <b>package.cpath</b> for the given name and load the first found. If <b>global</b> is true (default true if not given) then the loaded symbols will also be available globally. Returns the loaded C library as per <b>ffi.load()</b>. <br/> The <b>?</b> in each path of <b>package.cpath</b> will be replace by the given name, so usually the &quot;.so&quot; part of the library does not need to be given. See <i>package.cpath</i> and <i>package.loaders</i> in Lua 5.1 for more information.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
