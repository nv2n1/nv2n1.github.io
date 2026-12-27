---
title: "deb3(1)"
name: "deb3"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb3/"
description: "deb3 – convert debian source package to new 3.0 (quilt) format"
---

<p>deb3 – convert debian source package to new 3.0 (quilt) format</p>
 <h2>SYNOPSIS</h2>
<pre><code>deb3 [quilt|0|1|2]</code></pre><h2>DESCRIPTION</h2>
<p>deb3 converts debian source packages which use series of patches from 1.0 format to new 3.0 (quilt) format while adjusting contents in debian/patches. This is run from the package top level directory. If run without argument, deb3 guesses source structure. Following formats are auto detected.</p>

<dl> 
<dt>o</dt> 
<dd>dh_quilt_patch/dh_quilt_unpatch</dd> 
<dt>o</dt> 
<dd>cdbs (simple-patchsys.mk)</dd> 
<dt>o</dt> 
<dd>dbs (dbs-build.mk)  </dd>
</dl> <h2>ARGUMENT</h2>
<p>You can force particular conversion using argument.</p>

<dl> 
<dt>quilt</dt> 
<dd>conversion for dh_quilt_patch/dh_quilt_unpatch</dd> 
<dt>0</dt> 
<dd>conversion for dbs and cdbs made with -p 0 patches (default)</dd> 
<dt>1</dt> 
<dd>conversion for dbs and cdbs made with -p 1 patches</dd> 
<dt>2</dt> 
<dd>conversion for dbs and cdbs made with -p 2 patches  </dd>
</dl> <h2>TERMINATING THE CONVERSION</h2>
<p>This deb3 program only provides a starting point. After its execution, further modifications are needed to your package. Typical changes are:</p>

<dl> 
<dt>o</dt> 
<dd><b>Build-Depends</b>: you should remove <i>cdbs</i> and <i>quilt</i>. Instead, you should add <i>debhelper (&gt;= 7.0.50~)</i></dd> 
<dt>o</dt> 
<dd>Add <b>override_dh_*</b> targets to debian/rules to address special cases.</dd> 
<dt>o</dt> 
<dd>Remove <b>--with quilt</b> from the debian/rules, if it uses the <b>dh $@</b> syntax.  </dd>
</dl>
<p>You can find tutorial for packaging using this new <b>dh $@</b> style and new 3.0 (quilt) source format in the maint-guide package. It is also available at:</p>
<p> <br/> http://www.debian.org/doc/manuals/maint-guide/index.en.html</p>
 <h2>COPYRIGHT</h2>
<p>(c) Osamu Aoki, 2010, GPL2+ <br/> (c) gregor herrmann, 2007-2008, GPL2+ <br/> (c) Damyan Ivanov, 2007-2008, GPL2+ <br/> (c) Martin Quinson, 2008, GPL2+</p>
