---
title: "cdde(1)"
name: "cdde"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdde/"
description: "cdde – Compact Disc Detect & Execute"
---

<p>cdde – Compact Disc Detect &amp; Execute</p> <h2>SYNOPSIS</h2>
<pre><code>cdde [-c filename] [-rbvVh]</code></pre><h2>DESCRIPTION</h2>
<p>cdde is a program that detects when a cdrom drive on your system has had a disc inserted.</p>
<p>When it finds a disc inserted in the drive it will attempt to determine the type of the disc, and execute a specified command.</p>
<p>This means you can put in a dvd and your favorite dvd software will start, or put in a data cd and it will be automatically mounted for you.</p>
<p>Right now cdde can detect the following types of discs: <br/> * audio cd <br/> * data cd <br/> * dvd <br/> * mixed audio/data cd <br/> * vcd <br/> * svcd <br/> * blank cdr/dvdr</p>
<p>For now the dvd checking is just a bit of magic that checks to see if there's a &quot;video_ts&quot; directory on the disc. Same goes for the vcd checking: it just looks for a &quot;vcd&quot; directory on the disc.</p>
<p>cdde reads its configuration from &quot;~/.cdde.xml&quot; unless otherwise specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --run</b></dt> 
<dd>Run commands on disc already in drive when is started.</dd> 
<dt><b>-b, --batch</b></dt> 
<dd>Batch mode: check all drives once then exit. (implies -r)</dd> 
<dt><b>-c, --config</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Use the config file &lt;<i>filename</i>&gt;. (Default is ~/.cdde.xml)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print out lots of information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print out version information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print Display this help and exit.</dd>
</dl> <h2>FILES</h2>
<p>~/.cdde.xml</p> <h2>SEE ALSO</h2>
<p>cdde.xml(5)</p> <h2>AUTHORS</h2>
<p>Eric Lathrop &lt;eric@ericlathrop.com&gt; <br/> Stanislav Maslovski &lt;stanislav.maslovski@gmail.com&gt;</p> <h2>WEBSITE</h2>
<p>For the latest release of cdde, see: <br/> http://cdde.sourceforge.net/</p>
