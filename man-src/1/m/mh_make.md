---
title: "mh_make(1)"
name: "mh_make"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_make/"
description: "Maven – manual page for Maven Repo Helper version 1.7.1"
---

<p>Maven – manual page for Maven Repo Helper version 1.7.1</p> <h2>SYNOPSIS</h2>
<pre><code>mh_make [option]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate the Debian packaging by reading the information from the Maven POM.</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-s</b>&lt;svn url&gt; <b>--from-svn=</b>&lt;svn url&gt;: download the source code from</p>
<dl> 
 
<dd>the SVN repository before building the Debian packaging. Use a tagged branch of the source code, for example http://svn.apache.org/repos/asf/felix/releases/org.osgi.core-1.2.0/</dd>
</dl>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the source package</p>
<p><b>-b</b>&lt;package&gt; <b>--bin-package=</b>&lt;package&gt;: name of the binary package</p>
<p><b>-t</b>&lt;true|false&gt; <b>--run-tests=</b>&lt;true|false&gt;: include or not the tests</p>
<p><b>-d</b>&lt;true|false&gt; <b>--javadoc=</b>&lt;true|false&gt;: include or not the javadoc</p>
<dl> 
 
<dd>during the build</dd>
</dl>
<p><b>-n</b> <b>--non-interactive</b>: non interactive mode, don't ask questions</p>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p>To have mh_make working properly, you need first to install on your system as many dependencies for your project as possible. Those dependencies should also contain the required Maven metadata (POM files and jars in the <i>/usr/share/maven-repo</i> repository)</p> <h3>Environment variables:</h3>
<dl> 
 
<dd>DEBFULLNAME - your full name, e.g. John Doe DEBEMAIL - your packager email address DEBLICENSE - the license for the files under the debian/ directory</dd> 
 
<dd>must be one of GPL2, GPL3, LGPL2.1, Apache-2.0, BSD or any license short name defined in http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/</dd>
</dl>
