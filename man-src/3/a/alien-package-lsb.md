---
title: "Alien::Package::Lsb(3)"
name: "alien-package-lsb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-lsb/"
description: "Alien::Package::Lsb – an object that represents a lsb package"
---

<p>Alien::Package::Lsb – an object that represents a lsb package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a lsb package. It is derived from Alien::Package::Rpm.</p> <h2>METHODS</h2>
<dl> 
<dt>checkfile</dt> 
<dd>Lsb files are rpm's with a lsb- prefix, that depend on a package called 'lsb' and nothing else.</dd> 
<dt>scan</dt> 
<dd>Uses the parent scan method to read the file. lsb is added to the depends.</dd> 
<dt>prep</dt> 
<dd>The parent's prep method is used to generate the spec file. First though, the package's name is munged to make it lsb compliant (sorta) and lsb is added to its dependencies.</dd> 
<dt>revert</dt> 
<dd>Undo the changes made by prep.</dd> 
<dt>build</dt> 
<dd>Uses the parent's build method. If a lsb-rpmbuild is available, uses it to build the package.</dd> 
<dt>incrementrelease</dt> 
<dd>LSB package versions are not changed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
