---

title: "rrdrestore(1)"
name: "rrdrestore"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrdrestore/"
description: "rrdrestore – Restore the contents of an RRD from its XML dump format"
---

<p>rrdrestore – Restore the contents of an RRD from its XML dump format</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool restore filename.xml filename.rrd [--range-check|-r] [--force-overwrite|-f]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>restore</b> function reads the XML representation of an RRD and converts it to the native <b>RRD</b> format.</p>
<dl> 
<dt><i>filename.xml</i></dt> 
<dd>The name of the <b>XML</b> file you want to restore. The special filename &quot;-&quot; (a single dash) is interpreted as standard input. <p>In order to support the restore command in pipe mode (especially when using <b>RRDtool</b> over a network connection), when using &quot;-&quot; as a filename the end of the file can be signaled either by closing the data channel after the file has transferred (as would be the case when using input redirection within a suitable shell) or by sending a crtl-Z / newline combination. This allows one to send more commands to the <b>RRDtool</b> server after a restore.</p> </dd> 
<dt><i>filename.rrd</i></dt> 
<dd>The name of the <b>RRD</b> to restore.</dd> 
<dt><b>--range-check</b>|<b>-r</b></dt> 
<dd>Make sure the values in the RRAs do not exceed the limits defined for the various data sources.</dd> 
<dt><b>--force-overwrite</b>|<b>-f</b></dt> 
<dd>Allows <b>RRDtool</b> to overwrite the destination <b>RRD</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
