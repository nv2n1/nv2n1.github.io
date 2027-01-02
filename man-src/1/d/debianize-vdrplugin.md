---
title: "debianize-vdrplugin(1)"
name: "debianize-vdrplugin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debianize-vdrplugin/"
description: "debianize-vdrplugin – debianize a VDR plugin source archive"
---

<p>debianize-vdrplugin – debianize a VDR plugin source archive</p> <h2>DESCRIPTION</h2>
<p><b>debianize-vdrplugin</b> can be used to add a working debian-directory to the source-directory of a vdr-plugin.</p>
<p><b>debianize-vdrplugin</b> should be called directly from a plugin-source-directory.</p>
<p>After <b>debianize-vdrplugin</b> was run, you should check the files inside the debian-directory if they fit your needs, and modify them accordingly.</p>
<p>The next step to get a debian-package for the vdr-plugin is to call <b>dpkg-buildpackage</b> (You need the package <b>dpkg-dev</b> for this tool.)</p>
 <h2>AUTHOR</h2>
<p>This man-page has been written by Thomas Schmidt &lt;thomas@thsnet.de&gt;</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
