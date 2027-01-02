---
title: "jh_setupenvironment(1)"
name: "jh_setupenvironment"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_setupenvironment/"
description: "jh_setupenvironment – Prepares a build environment to compile an eclipse feature."
---

<p>jh_setupenvironment – Prepares a build environment to compile an eclipse feature.</p> <h2>SYNOPSIS</h2>
<pre><code>jh_setupenvironment [debhelper options] [--pde-build-dir=dir] [copy [...]]</code></pre><h2>DESCRIPTION</h2>
<p>jh_setupenvironment is a javahelper program that handles creating an environment for building an eclipse feature. It does not setup an orbit dir (use jh_generateorbitdir for that). It will copy files specified in debian/eclipse.environment as well as those given on command line into the environment dir. If no files are given per command line and the environment file is not present (or is empty), it will default to &quot;org.eclipse.*&quot;</p> <h2>FILES</h2>
<dl> 
<dt>debian/eclipse.environment</dt> 
<dd>List of file- and directory glob patterns to copy into the build environment.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--pde-build-dir=</b><i>dir</i></dt> 
<dd>Specifies where the environment should be or is placed.</dd> 
<dt><b>--clean</b></dt> 
<dd>If passed, jh_setupenvironment will clean up the build environment. When cleaning jh_setupenvironment will not record itself in the debhelper log to avoid confusing dh, when it has to use the log to trace where it was.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  jh_setupenvironment org.eclipse.* debian/*.properties
</pre>
<p>Will clone all files and folders starting with &quot;org.eclipse.&quot; and all property files in the debian-folder and put them into the environment.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This tool is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
