---
title: "bali-phy-pkg(1)"
name: "bali-phy-pkg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bali-phy-pkg/"
description: "bali-phy-pkg – Manage BAli-Phy packages"
---

<p><b>bali-phy-pkg</b> - Manage BAli-Phy packages</p> <h2>SYNOPSIS</h2>
<pre><code>bali-phy-pkg [command] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Install and remove BAli-Phy packages.</p>
<p>Packages are installed in ~/.local/share/bali-phy/packages.</p>
<p>Package information is kept in ~/.local/share/bali-phy/info/.</p> <h2>ALL OPTIONS:</h2>
<dl> 
<dt><b>help</b>, <b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message.</dd> 
<dt><b>available</b></dt> 
<dd>List packages available on the web.</dd> 
<dt><b>install</b> <i>PACKAGE</i></dt> 
<dd>Install package <i>PACKAGE</i> from the web.</dd> 
<dt><b>install-archive</b> <i>ARCHIVE</i></dt> 
<dd>Install package in local file <i>ARCHIVE</i>.</dd> 
<dt><b>uninstall</b> <i>PACKAGE</i></dt> 
<dd>Uninstall package <i>PACKAGE</i></dd> 
<dt><b>packages</b></dt> 
<dd>List installed packages and their version numbers.</dd> 
<dt><b>info</b> <i>PACKAGE</i></dt> 
<dd>Show information about the installed version of package <i>PACKAGE</i>.</dd> 
<dt><b>files</b> <i>PACKAGE</i></dt> 
<dd>List files for installed package <i>PACKAGE</i>.</dd> 
<dt><b>installed</b></dt> 
<dd>List files for all installed packages</dd> 
<dt><b>untracked</b></dt> 
<dd>List files in the package directory that aren’t from any installed package.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
