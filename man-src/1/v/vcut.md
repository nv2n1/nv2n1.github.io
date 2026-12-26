---

title: "vcut(1)"
name: "vcut"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcut/"
description: "vcut – cuts Ogg Vorbis files"
---

<p>vcut – cuts Ogg Vorbis files</p>
 <h2>SYNOPSIS</h2>
<pre><code>vcut infile.ogg outfile1.ogg
    outfile2.ogg [ cutpoint | +cutpoint]</code></pre><h2>DESCRIPTION</h2>
<p><b>vcut</b> reads an Ogg Vorbis audio file and splits it at the given cutpoint, which is a sample number. If the cutpoint is prefixed with '+', the cutpoint is an integer number of seconds.</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Program Author:</dt> 
<dd>Michael Smith &lt;msmith@xiph.org&gt;  </dd> 
<dt>Manpage Author:</dt> 
<dd>Christoper L Cheney &lt;ccheney@debian.org&gt;</dd>
</dl>
