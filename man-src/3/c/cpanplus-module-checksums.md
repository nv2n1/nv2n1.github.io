---
title: "CPANPLUS::Module::Checksums(3)"
name: "cpanplus-module-checksums"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-module-checksums/"
description: "CPANPLUS::Module::Checksums – checking the checksum of a distribution"
---

<p>CPANPLUS::Module::Checksums – checking the checksum of a distribution</p> <h2>SYNOPSIS</h2>
<pre><code>    $file   = $modobj-&gt;checksums;
    $bool   = $mobobj-&gt;_validate_checksum;</code></pre><h2>DESCRIPTION</h2>
<p>This is a class that provides functions for checking the checksum of a distribution. Should not be loaded directly, but used via the interface provided via &quot;CPANPLUS::Module&quot;.</p> <h2>METHODS</h2> <h3>$mod-&gt;checksums</h3>
<p>Fetches the checksums file for this module object. For the options it can take, see CPANPLUS::Module::fetch().</p>
<p>Returns the location of the checksums file on success and false on error.</p>
<p>The location of the checksums file is also stored as</p>

<pre>    $mod-&gt;status-&gt;checksums
</pre>
