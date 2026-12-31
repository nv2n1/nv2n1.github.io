---

title: "spellintian(1)"
name: "spellintian"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spellintian/"
description: "spellintian – simple spellchecker based on Lintian's data files"
---

<p>spellintian – simple spellchecker based on Lintian's data files</p> <h2>SYNOPSIS</h2>
<pre><code>spellintian [--picky] [text-file...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>spellintian</b> command parses one or more text files for spelling mistakes. It uses the same spellcheck algorithm and data set as <b>lintian</b>.</p>
<p>If no file is specified on the command line, this command expects its input on stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--picky</b></dt> 
<dd>Also use the &quot;picky&quot; data set on top of the regular spelling data set. The &quot;picky&quot; data set also includes a lot of capitalization related rules (like spelling &quot;Debian&quot; with an uppercase &quot;D&quot;). <p>Note however that these checks can have false positives. As an example, consider the following those uses of Python &quot;the python binary&quot; (e.g. /usr/bin/python) and &quot;the Python language&quot;. The <b>--picky</b> option will unconditionally flag the use of &quot;python&quot; in the first case as bad despite being correct.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print a version banner and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt; (wrote the manpage)</p>
<p>Jakub Wilk &lt;jwilk@jwilk.net&gt; (wrote the program)</p>
