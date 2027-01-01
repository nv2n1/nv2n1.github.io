---
title: "Alien::Package::Pkg(3)"
name: "alien-package-pkg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-pkg/"
description: "Alien::Package::Pkg – an object that represents a Solaris pkg package"
---

<p>Alien::Package::Pkg – an object that represents a Solaris pkg package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a pkg package, as used in Solaris. It is derived from Alien::Package.</p> <h2>CLASS DATA</h2>
<dl> 
<dt>scripttrans</dt> 
<dd>Translation table between canoical script names and the names used in pkg's.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>init</dt> 
<dd>This class needs the Solaris pkginfo and kgtrans tools to work.</dd> 
<dt>converted_name</dt> 
<dd>Convert name from something debian-like to something that the Solaris constraints will handle (i.e. 9 chars max).</dd> 
<dt>checkfile</dt> 
<dd>Detect pkg files by their contents.</dd> 
<dt>install</dt> 
<dd>Install a pkg with pkgadd. Pass in the filename of the pkg to install.</dd> 
<dt>scan</dt> 
<dd>Scan a pkg file for fields.</dd> 
<dt>unpack</dt> 
<dd>Unpack pkg.</dd> 
<dt>prep</dt> 
<dd>Adds a populated install directory to the build tree.</dd> 
<dt>build</dt> 
<dd>Build a pkg.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Hershberger &lt;mah@everybody.org&gt;</p>
