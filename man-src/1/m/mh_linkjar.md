---
title: "mh_linkjar(1)"
name: "mh_linkjar"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_linkjar/"
description: "Maven – Creates a link in /usr/share/maven-repo for an existing jar."
---

<p>Maven – Creates a link in /usr/share/maven-repo for an existing jar.</p> <h2>SYNOPSIS</h2>
<pre><code>mh_linkjar [option]... [pom] [dest_jar] [link]...</code></pre><h2>DESCRIPTION</h2>
<p>Create symlinks for a jar installed by other means. The symlinks created include links to the jar in <i>/usr/share/maven-repo</i>, at the correct location for Maven. It can also create additional links to the jar, usually located in <i>/usr/share/java</i>.</p>
<p>Where</p>
<dl> 
 
<dd>[pom] is the location of the POM associated with the jar to install.</dd> 
 
<dd>GroupId, artifactId and version will be extracted from this file.</dd> 
 
<dd>[dest_jar] is the path of the installed jar, usually located in the</dd> 
 
<dd>usr/share/java folder.</dd> 
 
<dd>[link] is an additional link to the jar to install, usually there should</dd> 
 
<dd>be a link to usr/share/java/$jar.jar and usr/share/java/$jar-$version.jar to comply with the Java packaging guidelines. Note that there is no need to specify those particular links if the <b>--java-lib</b> option is used.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the Debian package which</p>
<dl> 
 
<dd>will contain this jar file</dd>
</dl>
<p><b>-e</b>&lt;version&gt;, <b>--set-version=</b>&lt;version&gt;: set the version for the jar,</p>
<dl> 
 
<dd>do not use the version declared in the POM file.</dd>
</dl>
<p><b>-r</b>&lt;rules&gt; <b>--rules=</b>&lt;rules&gt;: path to the file containing the</p>
<dl> 
 
<dd>rules to apply when cleaning the POM. Optional, the default location is debian/maven.rules Maven rules are used here to extract the groupId, artifactId and version from the POM file.</dd>
</dl>
<p><b>-l</b> <b>--java-lib</b>: Optional, if given it will install the jar into</p>
<dl> 
 
<dd><i>/usr/share/java</i> to comply with the Debian Java specification. The jar will be installed as /usr/share/java/$name-$version.jar and a versionless link /usr/share/java/$name.jar will point to it, as well as the links installed in <i>/usr/share/maven-repo</i></dd>
</dl>
<p><b>-n</b>&lt;name&gt; <b>--usj-name=</b>&lt;name&gt;: Optional, the name to use when installing the</p>
<dl> 
 
<dd>library in <i>/usr/share/java</i> when <b>--java-lib</b> is used. Defaults to the artifact id found in the POM.</dd>
</dl>
<p><b>-j</b>&lt;version&gt; <b>--usj-version=</b>&lt;version&gt;: Optional, the version to use when</p>
<dl> 
 
<dd>installing the library in <i>/usr/share/java</i> when <b>--java-lib</b> is used. Defaults to the version found in the POM.</dd>
</dl>
<p><b>-s</b> <b>--no-usj-versionless</b>: Optional, don't install the versionless link</p>
<dl> 
 
<dd>in <i>/usr/share/java</i>. This flag is used only when the <b>-l</b> or <b>--java-lib</b> option is given.</dd>
</dl>
<p><b>-c</b>&lt;classifier&gt; <b>--classifier=</b>&lt;classifier&gt;: Optional, the classifier for</p>
<dl> 
 
<dd>the jar. Empty by default.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p><b>--skip-clean-pom</b>: don't clean the pom, assume that a previous action ran</p>
<dl> 
 
<dd>mh_cleanpom with the correct options. mh_cleanpom is run only to extract the groupId, artifactId and version of the jar</dd>
</dl>
