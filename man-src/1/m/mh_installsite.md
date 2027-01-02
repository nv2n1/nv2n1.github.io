---
title: "mh_installsite(1)"
name: "mh_installsite"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_installsite/"
description: "Maven – Installs site.xml into /usr/share/maven-repo."
---

<p>Maven – Installs site.xml into /usr/share/maven-repo.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_installsite [option]... [pom] [site-file]</code></pre><h2>DESCRIPTION</h2>
<p>Installs the site.xml file in <i>/usr/share/maven-repo</i>, at the correct location for Maven.</p>
<p>Where</p>
<dl> 
 
<dd>[pom] is the location of the POM associated with the site.xml file to install.</dd> 
 
<dd>GroupId, artifactId and version will be extracted from this file.</dd> 
 
<dd>[site-file] is the location of the site.xml to install.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the Debian package which</p>
<dl> 
 
<dd>will contain the site file</dd>
</dl>
<p><b>-e</b>&lt;version&gt;, <b>--set-version=</b>&lt;version&gt;: set the version for the artifact,</p>
<dl> 
 
<dd>do not use the version declared in the POM file.</dd>
</dl>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules to apply when cleaning the POM. Optional, the default location is debian/maven.rules Maven rules are used here to extract the groupId, artifactId and version from the POM file.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p><b>--skip-clean-pom</b>: don't clean the pom, assume that a previous action ran</p>
<dl> 
 
<dd>mh_cleanpom with the correct options. mh_cleanpom is run only to extract the groupId, artifactId and version of the jar</dd>
</dl>
<p>See also: mh_installpom(1), mh_installjar(1)</p>
