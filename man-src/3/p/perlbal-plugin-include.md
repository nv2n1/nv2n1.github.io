---
title: "Perlbal::Plugin::Include(3)"
name: "perlbal-plugin-include"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-include/"
description: "Perlbal::Plugin::Include – Allows multiple, nesting configuration files"
---

<p>Perlbal::Plugin::Include – Allows multiple, nesting configuration files</p> <h2>DESCRIPTION</h2>
<p>This module adds an INCLUDE command to the Perlbal management console and allows the globbed inclusion of configuration files.</p> <h2>SYNOPSIS</h2>
<p>This module provides a Perlbal plugin which can be loaded and used as follows:</p><pre><code>    LOAD include
    INCLUDE = /etc/perlbal/my.conf</code></pre><p>You may also specify multiple configuration files a la File::Glob:</p><pre><code>    INCLUDE = /foo/bar.conf /foo/quux/*.conf</code></pre><h2>BUGS AND LIMITATIONS</h2>
<p>This module relies entirely on Perlbal::load_config for loading, so if you have trouble with INCLUDE, be sure you can load the same configuration without error using &quot;perlbal -c&quot; first.</p>
<p>Also note that Perlbal::load_config versions 1.60 and below do not use a local filehandle while reading the configuration file, so this module overrides that routine on load to allow nested calls.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008 Eamon Daly &lt;eamon@eamondaly.com&gt;</p>
<p>This module is part of the Perlbal distribution, and as such can be distributed under the same licence terms as the rest of Perlbal.</p>
