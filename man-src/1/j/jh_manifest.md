---
title: "jh_manifest(1)"
name: "jh_manifest"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_manifest/"
description: "jh_manifest – Adds or/and modifies manifests for jars"
---

<p>jh_manifest – Adds or/and modifies manifests for jars</p> <h2>SYNOPSIS</h2>
<p>jh_manifest [debhelper options] [options] jar1 ... jarN</p><p>jh_manifest [debhelper options] [options]</p><h2>DESCRIPTION</h2>
<p>Javahelper tool to add or update manifests in a jar file. It can be used in two modes. If passed jar files, it will only process these jar files. Otherwise it will update all jar files in the packages it acts on.</p>
<p>When processing a package, the <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) exclude option will make <b>jh_manifest</b> ignore matching jar files.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.manifest (or debian/manifest)</dt> 
<dd>This file consist of a list of jar files and values to add to their manifests. Values in this file will take precedence over values in the original manifest (and command line arguments over values in this file). <p>It is allowed to list a link in this file instead of an actual jar file, provided that the link can be resolved when <b>jh_manifest</b> processes it.</p> <p>If a jar file is listed here cannot be found, <b>jh_manifest</b> will print a warning, unless the jar file has been excluded.</p> <p>As of javahelper &gt;= 0.32, you may add comments in this file. If the line starts with a &quot;#&quot; it is completely ignored.</p> <p>This file is ignored if <b>jh_manifest</b> is passed jar files via command line.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>classpath</i>, <b>--classpath=</b><i>classpath</i></dt> 
<dd>Sets the Class-Path attribute of all processed jar files to <i>classpath</i>. <p>If not passed, then the CLASSPATH environment variable will be used in the given jar file do not have a Class-Path attribute.</p> </dd> 
<dt><b>-m</b> <i>class</i>, <b>--main=</b><i>class</i></dt> 
<dd>Sets the Main-Class attribute to <i>class</i> in all processed jar files.</dd> 
<dt><b>--javaopts=</b><i>options</i></dt> 
<dd>Sets the Debian-Java-Parameters to <i>options</i> in all processed jar files. This attribute is used by jarwrapper to start java with extra options (e.g. to make more memory available).</dd> 
<dt><b>-j</b> <i>/path/to/java/home</i>, <b>--java-home=</b><i>/path/to/java/home</i></dt> 
<dd>Sets the Debian-Java-Home attribute to <i>/path/to/java/home</i> in all processed jars. This attribute is used by jarwrapper to determine which JVM to use.</dd>
</dl> <h2>EXAMPLES</h2>
<p>An example debian/manifest file:</p>

<pre> # use the symlink so we do not have to update with the next upstream release.
 usr/share/java/my.jar:
  Class-Path: dep1.jar dep2.jar
  Main-Class: some.awesome.Class
 usr/share/java/dep2.jar:
  Class-Path: dep1.jar
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This tool is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
