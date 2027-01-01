---
title: "asterisk-config-custom(1)"
name: "asterisk-config-custom"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asterisk-config-custom/"
description: "asterisk-config-custom – for helping you making your 'asterisk-config-custom' .deb package"
---

<p><b>asterisk-config-custom</b> – for helping you making your 'asterisk-config-custom' .deb package</p> <h2>SYNOPSIS</h2>
<pre><code>asterisk-config-custom { command }</code></pre><h2>DESCRIPTION</h2>
<p><b>asterisk-config-custom</b> prints a help text when no <i>command</i> is given. And another help text when command <i>help</i> is given.</p>
 <h2>WORKFLOW</h2>
<p>Recommented usage workflow is described in the actual script. Get the instructions with <b>asterisk-config-custom help</b></p>
 <h2>FILES</h2>
<p><b>my-asterisk-config/</b></p>
<p>Created during <i>asterisk-config-custom init</i></p>
<p><b>my-asterisk-config/etc_asterisk/</b></p>
<p>Location where you put asterisk configuration files you want to get in <i>/etc/asterisk/</i></p><p>You may use <i>asterisk-config-custom sync</i> to get it updated with current configuration.</p> <p><b>my-asterisk-config/debian/</b></p>
<p>Debian packaging files. You may leave it default. You may change it.</p><p>Example given of what to change: version number in <i>debian/changelog</i></p>  <h2>BUGS</h2>
<p>Maybe should script <i>asterisk-config-custom</i> have been named into something longer like <i>asterisk-config-custom-dh-make</i> Where suffix <i>dh-make</i> comes from debhelper make. The software tool that converts source archives into Debian package source</p>
 <h2>SEE ALSO</h2>
<p>debchange(1) for information on changing the version mumber.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Geert Stappers &lt;stappers@stappers.it&gt; Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
