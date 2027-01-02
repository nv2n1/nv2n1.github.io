---
title: "mh_linkrepojar(1)"
name: "mh_linkrepojar"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_linkrepojar/"
description: "Maven – Creates a link from a jar already installed in /usr/share/maven-repo."
---

<p>Maven – Creates a link from a jar already installed in /usr/share/maven-repo.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_linkrepojar [option]... [pom] [link]...</code></pre><h2>DESCRIPTION</h2>
<p>Create symlinks from the jar in the Maven repository to any location, usually to a file located in <i>/usr/share/java</i>.</p>
<p>Where</p>
<dl> 
 
<dd>[pom] is the location of the POM associated with the jar to install.</dd> 
 
<dd>GroupId, artifactId and version will be extracted from this file.</dd> 
 
<dd>[link] is a link to the jar to install, usually there should</dd> 
 
<dd>be a link to usr/share/java/$jar.jar and usr/share/java/$jar-$version.jar to comply with the Java packaging guidelines. Note that there is no need to specify those particular links if the <b>--java-lib</b> option is used.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: package to act on</p>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: gives the location of the rules file for</p>
<dl> 
 
<dd>special properties. Optional, the default location is debian/maven.rules</dd>
</dl>
<p><b>-c</b>&lt;classifier&gt; <b>--classifier=</b>&lt;classifier&gt;: Optional, the classifier for</p>
<dl> 
 
<dd>the jar in the Maven repository. Empty by default.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
