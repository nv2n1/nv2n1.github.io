---
title: "mh_installpom(1)"
name: "mh_installpom"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_installpom/"
description: "Maven – Installs a POM file into /usr/share/maven-repo."
---

<p>Maven – Installs a POM file into /usr/share/maven-repo.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_installpom [option]... [pom]</code></pre><h2>DESCRIPTION</h2>
<p>Installs the POM file in <i>/usr/share/maven-repo</i>, at the correct location for Maven. Before installing the POM, it prepares it with mh_cleanpom.</p>
<p>debian/maven.rules is used to alter the version properties for the library and its dependencies.</p>
<p>Prefer to use mh_installpoms as it reuses the information in debian/$package.poms and avoids repetition.</p>
<p>Where</p>
<dl> 
 
<dd>[pom] is the location of the POM file to install.</dd> 
 
<dd>GroupId, artifactId and version will be extracted from this file.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the Debian package which</p>
<dl> 
 
<dd>will contain this POM file</dd>
</dl>
<p><b>-h</b> <b>--has-package-version</b>: flag that indicates that this POM has the</p>
<dl> 
 
<dd>same version as the package, this helps packagers of depending packages</dd>
</dl>
<p><b>-o</b> <b>--no-parent</b>: don't inherit from a parent POM</p>
<p><b>-k</b> <b>--keep-pom-version</b>: keep the original version of the POM but</p>
<dl> 
 
<dd>convert all other versions in dependencies and plugins. If there is a parent POM, keeps its version except when the parent is already registered in the Maven repository</dd>
</dl>
<p><b>-e</b>&lt;version&gt;, <b>--set-version=</b>&lt;version&gt;: set the version for the POM,</p>
<dl> 
 
<dd>do not use the version declared in the POM file.</dd>
</dl>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules to apply when cleaning the POM. Optional, the default location is debian/maven.rules</dd>
</dl>
<p><b>-u</b>&lt;rules&gt; <b>--published-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>extra rules to publish in the property debian.mavenRules in the cleaned POM. Optional, the default location is debian/maven.publishedRules</dd>
</dl>
<p><b>-i</b>&lt;rules&gt; <b>--ignore-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules used to remove certain dependencies from the cleaned POM Optional, the default location is debian/maven.ignoreRules</dd>
</dl>
<p><b>-c</b>&lt;rules&gt; <b>--clean-ignore-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules use to remove certain dependencies from the cleaned POM, in addition to the ignore rules specified previously. This is useful in situations such as when the Maven clean target requires more dependencies or plugins to ignore than the build target. All rules defined in clean-ignore-rules will be added to the existing rules in ignore-rules. Optional, the default location is debian/maven.cleanIgnoreRules</dd>
</dl>
<p><b>-s</b> <b>--no-rules</b>: don't apply any rules for converting versions,</p>
<dl> 
 
<dd>do not even convert versions to the default 'debian' version</dd>
</dl>
<p><b>--no-publish-used-rule</b>: don't publish the rule used to transform</p>
<dl> 
 
<dd>a POM's own attributes in debian.mavenRules</dd>
</dl>
<p><b>--keep-elements=</b>&lt;elem1,elem2&gt;: keep the elements listed here</p>
<dl> 
 
<dd>even if they are normally removed by the clean operation. Such elements are build,reports,reporting,prerequisites,profiles.</dd>
</dl>
<p><b>--relocate=</b>&lt;groupId&gt;:&lt;artifactId&gt;:&lt;version&gt;: relocate the specified</p>
<dl> 
 
<dd>artifact toward the one being installed.</dd>
</dl>
<p><b>-m</b>&lt;repo root&gt;--maven-repo=&lt;repo root&gt;: location of the Maven repository,</p>
<dl> 
 
<dd>used to force the versions of the Maven plugins used in the current POM file with the versions found in the repository</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p><b>-ignore-pom</b>: read the POM but don't install it</p>
<p>See also: mh_installpoms(1), mh_cleanpom(1)</p>
