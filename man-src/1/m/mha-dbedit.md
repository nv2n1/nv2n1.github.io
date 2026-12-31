---

title: "mha-dbedit(1)"
name: "mha-dbedit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mha-dbedit/"
description: "mha-dbedit – make database edits to a MHonArc archive"
---

<p>mha-dbedit – make database edits to a MHonArc archive</p> <h2>SYNOPSIS</h2>
<pre><code>mha-dbedit [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mha-dbedit</b> is a utility program that is part of the <b>MHonArc</b> software package. The program allows archive database edits to be made without causing HTML pages to be touched.</p>
<p>The documentation for <b>MHonArc</b> is distributed in HTML format. Due to its size and organization, it is not suited for manpage format. Consult your system administrator for where the documentation has been installed, or see &quot;AVAILABILITY&quot; on where you can access the documentation on the web.</p> <h2>EXAMPLE</h2>
<p>Typical usage:</p>

<pre>  shell&gt; mha-dbedit -rcfile res.mrc -outdir /path/to/archive
</pre> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://www.mhonarc.org/</i>&gt;</p> <h2>AUTHOR</h2>
<p>Earl Hood, mhonarc@mhonarc.org</p>
<p>MHonArc comes with ABSOLUTELY NO WARRANTY and MHonArc may be copied only under the terms of the GNU General Public License, which may be found in the MHonArc distribution.</p>
