---
title: "jarwrapper(1)"
name: "jarwrapper"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jarwrapper/"
description: "jarwrapper – wrapper script to run jar files via binfmt."
---

<p>jarwrapper – wrapper script to run jar files via binfmt.</p> <h2>SYNOPSIS</h2>
<pre><code>jarwrapper &lt;Jar-file&gt; [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Wrapper script that handles running executable jar-files via binfmt. Normally you would not run this directly.</p>
<p>Executes the java program in <b>Jar-file</b> (determined by the Main-Class attribute in the MANIFEST) and passes <i>arguments</i> to the java program.</p>
<p>jarwrapper looks for a number of other attributes in the MANIFEST, please refer to javahelper's tutorials for more information.</p> <h2>SEE ALSO</h2>
<p><b>jardetector</b>(1)</p>
<p>The javahelper tutorials in /usr/share/doc/javahelper. These tutorials are available in the <i>javahelper</i> package.</p>
