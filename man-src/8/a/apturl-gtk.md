---
title: "apturl-gtk(8)"
name: "apturl-gtk"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apturl-gtk/"
description: "apturl – graphical apt-protocol interpreting package installer"
---

<p>apturl – graphical apt-protocol interpreting package installer</p>
 <h2>SYNOPSIS</h2>
<pre><code>apturl [options...] &lt;URL&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>apturl</b> is a simple graphical application that takes an URL (following the apt-protocol) as a command line option, parses it and carries out the operations that the URL describes (that is, it asks the user if he wants the indicated packages to be installed and if the answer is positive does so).</p>
 <h2>USAGE</h2>
<p><b>apturl</b> just needs an URL conforming with the apt-protocol in order to work. Additionally, it recognizes the following options:</p>
<dl> 
<dt><b>-p, --http-proxy</b></dt> 
<dd>Use the given HTTP proxy in order to download the packages.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>apturl apt:pidgin,pidgin-plugin-pack</dt> 
<dd>Installs Pidgin and Pidgin Plugin Pack (if the user confirms).</dd> 
<dt>apturl apt:freevial?section=universe</dt> 
<dd>Enables the &quot;universe&quot; component and installs package Freevial.</dd> 
<dt>apturl apt:adobe-flashplugin?channel=lucid-partner</dt> 
<dd>Enables the &quot;partner&quot; repository and installs package adobe-flashplugin. Available repositories are listed in /usr/share/app-install/channels/.</dd> 
<dt>apturl apt+http://launchpad.net/~mvo/ppa?package=2vcard</dt> 
<dd>Installs 2vcard from the indicated PPA (if the user confirms), and afterward asks if the PPA should be removed again or it should remain enabled. <br/> Warning: This is currently disabled because of security concerns.  </dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt>0</dt> 
<dd>All requested packages have been successfully installed or were already installed.</dd> 
<dt>1</dt> 
<dd>The user aborted the installation of one or more packages.</dd> 
<dt>2</dt> 
<dd>There was an error doing the requested operations, or the user aborted the installation while Synaptic (and not apturl itself) was working.</dd> 
<dt>3</dt> 
<dd>The arguments with which <b>apturl</b> was called were incorrect (e.g., it was called without any argument or the given URL was wrong).  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bug on https://bugs.launchpad.net/ubuntu/+source/apturl.</p>
 <h2>SEE ALSO</h2>
<p><b>synaptic</b></p>
 <h2>AUTHORS</h2>
<p><b>apturl</b> was written by Michael Vogt &lt;michael.vogt@ubuntu.com&gt; for Canonical, Ltd. and this manual page by Siegfried-A. Gevatter &lt;rainct@ubuntu.com&gt;.</p>
<p>It is released under the GNU General Public License, version 2 or any later version published by the Free Software Foundation.</p>
