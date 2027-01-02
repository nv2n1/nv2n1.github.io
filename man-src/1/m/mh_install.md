---
title: "mh_install(1)"
name: "mh_install"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_install/"
description: "Maven – Installs the POM files and the artifacts into /usr/share/maven-repo."
---

<p>Maven – Installs the POM files and the artifacts into /usr/share/maven-repo.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_install [option]...</code></pre><h2>DESCRIPTION</h2>
<p>Reads the file debian/$package.poms and installs each POM file listed in the .poms file, as well as the associated jars - assuming that at least the <b>--artifact</b> option is given in the .poms file for all jars to install.</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the Debian package which</p>
<dl> 
 
<dd>will contain all the files to install</dd>
</dl>
<p><b>-e</b>&lt;version&gt;, <b>--set-version=</b>&lt;version&gt;: set the version for all artifacts,</p>
<dl> 
 
<dd>do not use the version declared in the POM files.</dd>
</dl>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules to apply when cleaning the POM files. Optional, the default location is debian/maven.rules</dd>
</dl>
<p><b>-u</b>&lt;rules&gt; <b>--published-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>extra rules to publish in the property debian.mavenRules in the cleaned POM. Optional, the default location is debian/maven.publishedRules</dd>
</dl>
<p><b>-i</b>&lt;rules&gt; <b>--ignore-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules used to remove certain dependencies from the cleaned POM Optional, the default location is debian/maven.ignoreRules</dd>
</dl>
<p><b>--no-publish-used-rule</b>: don't publish the rule used to transform</p>
<dl> 
 
<dd>a POM's own attributes in debian.mavenRules</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p>The $package.poms file must contain enough information to locate the jar files to install, and to associate them with their POM file. For each POM file associated with a jar, we need to supply at least the <b>--artifact</b> parameter.</p>
<p>See also: mh_installpoms(1), mh_installjar(1)</p>
