---
title: "Config::Model::Approx(3)"
name: "config-model-approx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-approx/"
description: "Config::Model::Approx – Approx configuration file editor"
---

<p>Config::Model::Approx – Approx configuration file editor</p> <h2>VERSION</h2>
<p>version 1.012</p> <h2>SYNOPSIS</h2>
<pre><code> # Check approx content
 cme check approx
 # full blown editor
 sudo cme edit approx
 # command line use
 sudo cme modify approx 'distributions:multimedia=http://www.debian-multimedia.org'
 # Perl API
 use Config::Model ;
 my $model = Config::Model -&gt; new ( ) ;
 my $inst = $model-&gt;instance (root_class_name   =&gt; 'Approx');
 my $root = $inst -&gt; config_root ;
 $root-&gt;load("distributions:multimedia=http://www.debian-multimedia.org") ;
 $inst-&gt;write_back() ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a configuration editor for Approx. Running cme as root will update &quot;/etc/approx/approx.conf&quot;.</p>
<p>Once this module is installed, you can run:</p>

<pre> # cme edit approx
</pre>
<p>This module and Config::Model can also be used from Perl programs to modify safely the content of <i>/etc/approx/approx.conf</i>.</p>
<p>The Perl API is documented in Config::Model and mostly in Config::Model::Node.</p> <h2>BUGS</h2>
<p>The configuration file is reformatted when written.</p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Using cme wiki page &lt;https://github.com/dod38fr/config-model/wiki/Using-cme&gt;</li>
</ul> <h2>SEE ALSO</h2>
<p>cme, Config::Model,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015-2021 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
