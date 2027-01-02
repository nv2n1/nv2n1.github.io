---
title: "mh_lspoms(1)"
name: "mh_lspoms"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh_lspoms/"
description: "Maven – manual page for Maven Repo Helper version 1.7.1"
---

<p>Maven – manual page for Maven Repo Helper version 1.7.1</p> <h2>SYNOPSIS</h2>
<pre><code>mh_lspoms [option]... &lt;package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Looks for all POM files defined in the source of the project.</p>
<p>Where</p>
<dl> 
 
<dd>&lt;package&gt; is the name of the binary package,</dd> 
 
<dd>e.g. libcommons-lang-java. Default to the first binary found in the debian/control file</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: show the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: package to act on</p>
<p><b>-f</b> <b>--force</b>: force run even if the .poms files exist.</p>
<dl> 
 
<dd>Only maven.rules will be created, assuming that it did not exist before.</dd>
</dl>
<p><b>-n</b> <b>--non-interactive</b>: non interactive session, don't ask questions.</p>
<p><b>-o</b> <b>--offline</b>: don't ever connect to the internet, for Debian build</p>
<dl> 
 
<dd>compatibility.</dd>
</dl>
<p>You need to execute it on the unpacked origial source tree, merged with the debian/ folder. It will create the file debian/&lt;binary package&gt;.poms which contains all the POMs to deploy to the Maven repository and is used by mh_installpoms.</p> <h3>The contents of debian/&lt;binary package&gt;.poms should be:</h3>
<dl> 
 
<dd>* one POM file location per line, * optionally, the location is followed by the option <b>--no-parent</b></dd> 
 
<dd>to indicate that if this POM inherits from a parent, the parent element will be removed.</dd>
</dl>
