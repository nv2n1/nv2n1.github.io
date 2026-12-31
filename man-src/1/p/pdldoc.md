---

title: "pdldoc(1)"
name: "pdldoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdldoc/"
description: "pdldoc – shell interface to PDL documentation"
---

<p>pdldoc – shell interface to PDL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>pdldoc &lt;text&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The aim of <b>pdldoc</b> is to provide the same functionality as the &quot;apropos&quot;, &quot;help&quot;, &quot;sig&quot;, &quot;badinfo&quot;, and &quot;usage&quot; commands available in the perldl shell. It searches for PDL::AutoLoader functions also.</p>
<p>Think of it as the PDL equivalent of &quot;perldoc -f&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> help</dt> 
<dd>print documentation about a PDL function or module or show a PDL manual. This is the default option.</dd> 
<dt><b>-a</b> apropos</dt> 
<dd>Regex search PDL documentation database.</dd> 
<dt><b>-b</b> badinfo</dt> 
<dd>Information on the support for bad values provided by the function.</dd> 
<dt><b>-s</b> sig</dt> 
<dd>prints signature of PDL function.</dd> 
<dt><b>-u</b> usage</dt> 
<dd>Prints usage information for a PDL function.</dd>
</dl> <h2>VERSION</h2>
<p>This is pdldoc version 0.3.</p> <h2>AUTHOR</h2>
<p>Doug Burke &lt;burke at ifa dot hawaii dot edu&gt;. Chris Marshall &lt;chm at cpan dot org&gt;.</p>
