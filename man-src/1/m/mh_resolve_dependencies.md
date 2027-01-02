---
title: "mh_resolve_dependencies(1)"
name: "mh_resolve_dependencies"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_resolve_dependencies/"
description: "Maven – manual page for Maven Repo Helper version 1.7.1"
---

<p>Maven – manual page for Maven Repo Helper version 1.7.1</p> <h2>SYNOPSIS</h2>
<pre><code>mh_resolve_dependencies [option]... &lt;package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Resolve the dependencies and generates the substvars file containing the list of dependent packages.</p>
<p>Where</p>
<dl> 
 
<dd>&lt;package&gt; is the name of the binary package,</dd> 
 
<dd>e.g. libcommons-lang-java. Default to the first binary found in the debian/control file</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: name of the package</p>
<p><b>-j</b> <b>--javadoc</b>: resolve the Javadoc dependencies</p>
<p><b>-n</b> <b>--non-interactive</b>: non interactive mode, don't ask questions</p>
<p><b>-o</b> <b>--offline</b>: don't ever connect to the internet, for Debian build</p>
<dl> 
 
<dd>compatibility.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-b</b> <b>--base-directory</b>: path to root directory of package</p>
<dl> 
 
<dd><b>--non-explore</b>: doesn't explore directories for pom.xml <b>--build</b>: build mode (don't write the .poms and rules files)</dd>
</dl>
<p>Description: This tool reads the POM files defined in debian/.poms and scans the Maven repository in <i>/usr/share/maven-repo</i>. It then extracts the dependencies required for the current package and store them in the file debian/.substvars where they can be read by debhelper. The variables defined are:</p>
<dl> 
 
<dd>maven:Depends - the list of runtime dependencies maven:OptionalDepends - the list of optional runtime dependencies maven:CompileDepends - the list of compile-time dependencies maven:TestDepends - the list of test dependencies</dd>
</dl>
