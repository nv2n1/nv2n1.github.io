---
title: "parsl-globus-auth(1)"
name: "parsl-globus-auth"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsl-globus-auth/"
description: "parsl-globus-auth – authenticate parsl user to globus"
---

<p>parsl-globus-auth – authenticate parsl user to globus</p> <h2>SYNOPSIS</h2>
<pre><code>parsl-globus-auth</code></pre><h2>DESCRIPTION</h2>
<p>In order to transfer files with Globus, the user must first authenticate. The first time that Globus is used with Parsl on a computer, the program will prompt the user to follow an authentication and authorization procedure involving a web browser. Users can authorize out of band by running the parsl-globus-auth utility. This is useful, for example, when running a Parsl program in a batch system where it will be unattended.</p>
<p>This command takes no arguments nor options.</p> <h2>EXAMPLES</h2>
<p>Here is an example establishement of authorization to a Globus infrastructure:</p>

<pre>$ parsl-globus-auth
Parsl Globus command-line authorizer
If authorization to Globus is necessary, the library will prompt you now.
Otherwise it will do nothing
Authorization complete
</pre><h2>AUTHORS</h2>
<p><b>parsl-globus-auth</b> is written by the Parsl Team.</p>
<p>The present manual page is written by Étienne Mollier &lt;emollier@debian.org&gt; for the Debian project, but can be reused for other purposes.</p> <h2>SEE ALSO</h2>
<p><b>parsl-perf</b>(1), <b>parsl-visualize</b>(1),</p>
