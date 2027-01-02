---
title: "mh_cleanpom(1)"
name: "mh_cleanpom"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_cleanpom/"
description: "Maven – Cleans a POM file."
---

<p>Maven – Cleans a POM file.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_cleanpom [option]... [pom] [target] [pom-props]</code></pre><h2>DESCRIPTION</h2>
<p>Cleans the POM and prepare it for inclusion in the Maven repository. Also extracts some information from the POM.</p>
<p>debian/maven.rules is used to alter the version properties for the library and its dependencies.</p>
<p>Where</p>
<dl> 
 
<dd>[pom] is the location of the POM file to clean.</dd> 
 
<dd>Default to pom.xml or debian/pom.xml</dd> 
 
<dd>[target] is where the cleaned POM is written to.</dd> 
 
<dd>Default to debian/.debhelper/.mh/pom.xml</dd> 
 
<dd>[pom-props] is where the POM properties file will be written.</dd> 
 
<dd>Default to debian/.debhelper/.mh/pom.properties</dd>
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
<p><b>--keep-elements=</b>&lt;elem1,elem2&gt;: keep the elements listed here</p>
<dl> 
 
<dd>even if they are normally removed by the clean operation. Such elements are build,reports,reporting,prerequisites,profiles.</dd>
</dl>
<p><b>-m</b>&lt;repo root&gt;--maven-repo=&lt;repo root&gt;: location of the Maven repository,</p>
<dl> 
 
<dd>used to force the versions of the Maven plugins used in the current POM file with the versions found in the repository</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p> <h3>Description:</h3>
<dl> 
 
<dd>Cleans a Maven POM and prepare it for inclusion in the Debian repository for Maven.</dd> 
 
<dd>The POM will be normalised, and its parent tag removed if the option <b>--no-parent</b> is given. The version will be replaced by 'debian', unless a special rule applies (see below the discussion about rules). Build, profiles and other build time only sections of the POM will be stripped.</dd> 
 
<dd>If versions are given for a dependency, this version will be replaced by the 'debian' version, or a rule can be given to use a custom version</dd> 
 
<dd>You can modify those defaults with the help of the rules file. This file should contain the lines with the format: &lt;groupId&gt; [artifactId] [type] [version] [classifier] [scope] where groupId, artifactId, type, version, classifier and scope can be the explicit attribute to match, or can contain a wildcard (*) for generic matches.</dd> 
 
<dd>Each one of those elements can also be a replace rule, of the form s/&lt;regex&gt;/&lt;replace&gt;/ where regex is a regular expression, and replace is the replacement. Substitution groups $1 $2... can be used in the replacement if capture groups () have been used in the regex.</dd> 
 
<dd>The first element is mandatory (groupId), but you can ignore the elements on the right hand side. If the scope is missing, then any scope is matched and left unchanged. If the version is missing, then any version will be replaced with 'debian'. If type is missing, then any type is matched and left unchanged. If artifactId is missing, then any artifactId is matched and left unchanged.</dd> 
 
<dd>You can also have comments in this file, it should be a line starting with #</dd>
</dl>
<p>Example of a rules file:</p>
<dl> 
 
<dd>s/commons-(.*)/org.apache.commons.commons$1/ org.itext * * s/1\..*/1.x/ org.itext * * s/2\..*/2.x/ # use the alpha version of plexus-container-default org.codehaus.plexus plexus-container-default jar s/1\.0-alpha.*/1.0-alpha/</dd> 
 
<dd>This rules file does the following: - all groupIds starting with commons- will have - org.apache.commons. prefixed to them - any artifact in the org.itext group with a version number starting</dd> 
 
<dd>with 1. will use the 1.x version</dd> 
 
<dd>- any artifact in the org.itext group with a version number starting</dd> 
 
<dd>with 2. will use the 2.x version</dd> 
 
<dd>- the jar with groupId=org.codehaus.plexus and</dd> 
 
<dd>artifactId=plexus-container-default and a version starting with 1.0-alpha- will use the 1.0-alpha version</dd> 
 
<dd>The default rule (* * * s/.*/debian/ *) replaces any version number with the 'debian' version and always applies last if there was no other matches. Another default rule (* * maven-plugin * *) keep the version for all plugins as the plugin mechanism requires a version in Maven.</dd> 
 
<dd>Any rules given on the command line (using <b>-R</b>/--extra-rule, <b>-U</b>/--extra-published-rule or <b>-I</b>/--extra-ignore-rule) are applied in the order given, in between the rules given in the rules file (if any) and the default rules.</dd>
</dl>
<p>See also: mh_installpom(1), mh_installpoms(1)</p>
