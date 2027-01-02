---
title: "dh_vdrplugin_enable(1)"
name: "dh_vdrplugin_enable"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_vdrplugin_enable/"
description: "dh_vdrplugin_enable – enables plugin loading in /etc/vdr/conf.d"
---

<p>dh_vdrplugin_enable – enables plugin loading in /etc/vdr/conf.d</p> <h2>SYNOPSIS</h2>
<pre><code>dh_vdrplugin_enable [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_vdrplugin_enable is a debhelper program that is responsible for generating the symlinks in /etc/vdr/conf.d which vdr parses to load its plugins.</p>
<p>By default all config files a package provides in /etc/vdr/conf.avail will be linked to /etc/vdr/conf.d/50-&lt;plugin&gt;.conf. For all plugins in /usr/lib/vdr/plugins which do not have an explicit config, a default config file will be created with the appropriate symlink in /etc/vdr/conf.d/.</p>
<p>If a debian/&lt;package&gt;.vdrargs file is specified only the config files listed there will be installed/symlinked.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.vdrargs</dt> 
<dd>Lists config files to be installed to /etc/vdr/conf.avail/ and linked to /etc/vdr/conf.d/. By default symlinks will be created as 50-&lt;config.conf&gt;. You can change the default priority of 50 by adding it after the config file separated by whitespace. <p>If the priority is set to DISABLED, the config file will be installed to /etc/vdr/conf.avail/ but not linked to /etc/conf.d/.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>dh_vdrplugin is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh --with vdrplugin $@
</pre>
<p>It can also be called directly, prior to calling dh_gencontrol.</p> <h2>CONFORMS TO</h2>
<p>Debian policy, version 3.8.1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is not a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Tobias Grimm &lt;tobias.grimm@e-tobi.net&gt;</p>
