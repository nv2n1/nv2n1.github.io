---

title: "statgrab-make-mrtg-config(1)"
name: "statgrab-make-mrtg-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statgrab-make-mrtg-config/"
description: "statgrab-make-mrtg-config – generates MRTG configuration"
---

<p>statgrab-make-mrtg-config – generates MRTG configuration</p> <h2>SYNOPSIS</h2>
<pre><code>statgrab-make-mrtg-config
[OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>statgrab-make-mrtg-config</b> generates MRTG configuration from statgrab output and writes it to stdout.</p> <h2>OPTIONS</h2>
<p>The following options are supported.</p>
<dl> 
<dt><b>--no-header</b></dt> 
<dd>Don't print MRTG global options; useful if you want to include the output of this script in another MRTG config file</dd> 
<dt><b>--workdir</b> <i>PATH</i></dt> 
<dd>Use PATH for MRTG's WorkDir option</dd> 
<dt><b>--statgrab</b> <i>PATH</i></dt> 
<dd>Specify location of statgrab binary (default &quot;statgrab&quot;)</dd> 
<dt><b>--help</b></dt> 
<dd>Display help and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-statgrab/">statgrab</a></b>(1) <b><a href="/docs/linux/man/1-statgrab-make-mrtg-index/">statgrab-make-mrtg-index</a></b>(1)</p> <h2>AUTHORS</h2>
<p>This man page was derived from the man page written by Bartosz Fenski for the Debian GNU/Linux distribution.</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
