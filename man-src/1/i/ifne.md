---

title: "ifne(1)"
name: "ifne"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifne/"
description: "ifne – Run command if the standard input is not empty"
---

<p>ifne – Run command if the standard input is not empty</p> <h2>SYNOPSIS</h2>
<pre><code>ifne [-n] command</code></pre><h2>DESCRIPTION</h2>
<p><b>ifne</b> runs the following command if and only if the standard input is not empty.</p> <h2>OPTIONS</h2>
<p><b>-n</b></p>
<p>Reverse operation. Run the command if the standard input is empty.</p><p>Note that if the standard input is not empty, it is passed through ifne in this case.</p> <h2>EXAMPLE</h2>
<p><b>find . -name core | ifne mail -E 'set escape' -s &quot;Core files found&quot; root</b></p> <h2>AUTHOR</h2>
<p>Copyright 2008 by Javier Merino &lt;cibervicho@gmail.com&gt;</p>
<p>Licensed under the GNU GPL</p>
