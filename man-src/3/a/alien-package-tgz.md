---
title: "Alien::Package::Tgz(3)"
name: "alien-package-tgz"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-tgz/"
description: "Alien::Package::Tgz – an object that represents a tgz package"
---

<p>Alien::Package::Tgz – an object that represents a tgz package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a tgz package, as used in Slackware. It also allows conversion of raw tar files. It is derived from Alien::Package.</p> <h2>CLASS DATA</h2>
<dl> 
<dt>scripttrans</dt> 
<dd>Translation table between canoical script names and the names used in tgz's.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>checkfile</dt> 
<dd>Detect tgz files by their extension.</dd> 
<dt>install</dt> 
<dd>Install a tgz with installpkg. Pass in the filename of the tgz to install. <p>installpkg (a slackware program) is used because I'm not sanguine about just untarring a tgz file. It might trash a system.</p> </dd> 
<dt>scan</dt> 
<dd>Scan a tgz file for fields. Has to scan the filename for most of the information, since there is little useful metadata in the file itself.</dd> 
<dt>unpack</dt> 
<dd>Unpack tgz.</dd> 
<dt>prep</dt> 
<dd>Adds a populated install directory to the build tree.</dd> 
<dt>build</dt> 
<dd>Build a tgz.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
