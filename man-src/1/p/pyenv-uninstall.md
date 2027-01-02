---
title: "pyenv-uninstall(1)"
name: "pyenv-uninstall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyenv-uninstall/"
description: "pyenv-uninstall – Uninstall Python versions"
---

<p><b>pyenv-uninstall</b> - Uninstall Python versions</p>
 <h2>SYNOPSIS</h2>
<pre><code>pyenv uninstall [-f | --force] &lt;version&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pyenv uninstall</b> command removes one or more specified Python versions installed by pyenv. The command attempts to uninstall the given version of Python, and if the <b>-f</b> or <b>--force</b> option is provided, it removes the version without asking for confirmation. If the version doesn't exist, it doesn't display an error message.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Uninstall the specified version without prompting for confirmation. <p>If the version doesn't exist, no error is displayed.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To uninstall a specific version of Python:</p>

<pre><b>$ pyenv uninstall 3.8.5</b>
</pre>
<p>To uninstall multiple versions of Python:</p>

<pre><b>$ pyenv uninstall 3.7.9 3.8.5</b>
</pre>
<p>To force the uninstallation of a version without a prompt:</p>

<pre><b>$ pyenv uninstall --force 3.7.9</b>
</pre>
  <h2>AUTHORS</h2>
<p>Written by Yamashita, Yuu &lt;peek824545201@gmail.com&gt;, Sam Stephenson &lt;sam@sls.name&gt;.</p>
<p>This manual page was written by Josenison F. da Silva &lt;nilsonfsilva@hotmail.com&gt; for the Debian project (but may be used by others).</p>
