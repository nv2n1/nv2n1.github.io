---
title: "jh_makepkg(1)"
name: "jh_makepkg"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_makepkg/"
description: "Javahelper – Part of the Java Helper packaging tools Refer to the tutorials in /usr/share/doc/javahelper for more detail"
---

<p>Javahelper – Part of the Java Helper packaging tools Refer to the tutorials in /usr/share/doc/javahelper for more detail</p> <h2>SYNOPSIS</h2>
<pre><code>jh_makepkg [options]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;name&gt; <b>--package=</b>&lt;name&gt;: Set the name of the package (defaults to directory name without version)</p>
<p><b>-m</b>&lt;name&gt; <b>--maintainer=</b>&lt;name&gt;: Set the maintainer name (defaults to DEBFULLNAME, NAME, or the user's full name)</p>
<p><b>-e</b>&lt;email&gt; <b>--email=</b>&lt;email&gt;: Set the maintainer email (defaults to DEBEMAIL EMAIL or user@host)</p>
<p><b>-v</b>&lt;version&gt; <b>--upstream=</b>&lt;version&gt;: Set the upstream version (defaults to the directory name after a -)</p>
<p><b>-c</b> <b>--clean</b>: Tidy up common problems with Java source packages. Removes .class, .jar files and pre-built javadoc trees before creating the orig.tar.gz</p>
<dl> 
 
<dd>Pick One: <b>-l</b> <b>--library</b>: This is a library package <b>-a</b> <b>--app</b>: This is an application package Pick One: <b>-t</b> <b>--ant</b>: Build with ant <b>-k</b> <b>--makefiles</b>: Build with make <b>-n</b> <b>--none</b>: Create own buildsystem Pick One: <b>-d</b> <b>--default</b>: Build with default free compiler <b>-o</b> <b>--openjdk</b>: Build with OpenJDK 6 <b>-o7</b> <b>--openjdk7</b>: Build with OpenJDK 7 <b>-o8</b> <b>--openjdk8</b>: Build with OpenJDK 8 <b>-o9</b> <b>--openjdk9</b>: Build with OpenJDK 9 <b>-o10</b> <b>--openjdk10</b>: Build with OpenJDK 10 <b>-o11</b> <b>--openjdk11</b>: Build with OpenJDK 11</dd>
</dl> <h3>Environment Variables:</h3>
<dl> 
 
<dd>DEBEMAIL: Default maintainer email address EMAIL: Default maintainer email address DEBFULLNAME: Default maintainer name NAME: Default maintainer name</dd>
</dl>
