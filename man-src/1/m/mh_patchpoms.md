---
title: "mh_patchpoms(1)"
name: "mh_patchpoms"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_patchpoms/"
description: "Maven – Patches the POM files using the Maven dependency rules."
---

<p>Maven – Patches the POM files using the Maven dependency rules.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_patchpoms [option]...</code></pre><h2>DESCRIPTION</h2>
<p>Reads the file debian/$package.poms and transforms each POM file listed in the .poms file into a POM file using the Debian versions of the libraries. Also keeps a backup of each POM file which can be restored with mh_unpatchpoms</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: package to act on</p>
<p><b>-k</b> <b>--keep-pom-version</b>: keep the original version of the POMs but,</p>
<dl> 
 
<dd>convert all other versions in dependencies and plugins If there is a parent POM, keeps its version except when the parent is already registered in the Maven repository</dd>
</dl>
<p><b>-e</b>&lt;version&gt;, <b>--set-version=</b>&lt;version&gt;: set the version for the POM,</p>
<dl> 
 
<dd>do not use the version declared in the POM file.</dd>
</dl>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules to apply when cleaning the POM. Optional, the default location is debian/maven.rules</dd>
</dl>
<p><b>-R</b>&lt;rule&gt;, <b>--extra-rule=</b>&lt;rule&gt;: extra rule to apply when cleaning the POM</p>
<dl> 
 
<dd>May occur multiple times, instead of or in addition to <b>-r</b></dd>
</dl>
<p><b>-u</b>&lt;rules&gt; <b>--published-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>extra rules to publish in the property debian.mavenRules in the cleaned POM. Optional, the default location is debian/maven.publishedRules</dd>
</dl>
<p><b>-U</b>&lt;rule&gt;, <b>--extra-published-rule=</b>&lt;rule&gt;: extra rule to publish</p>
<dl> 
 
<dd>May occur multiple times, instead of or in addition to <b>-u</b></dd>
</dl>
<p><b>-i</b>&lt;rules&gt; <b>--ignore-rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules used to remove certain dependencies from the cleaned POM Optional, the default location is debian/maven.ignoreRules</dd>
</dl>
<p><b>-I</b>&lt;rule&gt;, <b>--extra-ignore-rule=</b>&lt;rule&gt;: extra rule used to remove dependencies</p>
<dl> 
 
<dd>from the transformed POM May occur multiple times, instead of or in addition to <b>-i</b></dd>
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
<p><b>-d</b> <b>--debian-build</b>: transform during a Debian build, which means that</p>
<dl> 
 
<dd>some POM elements will be removed</dd>
</dl>
<p><b>-b</b> <b>--build-no-docs</b>: if the build doesn't need to build documentation, use this</p>
<dl> 
 
<dd>option to remove some POM elements (in particular plugins) which are useless here and may require extra dependencies and make the packaging harder.</dd>
</dl>
<p><b>-m</b>&lt;repo root&gt;--maven-repo=&lt;repo root&gt;: location of the Maven repository,</p>
<dl> 
 
<dd>used to force the versions of the Maven plugins used in the current POM file with the versions found in the repository</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p>See also: mh_installpoms(1), mh_patchpom(1)</p>
