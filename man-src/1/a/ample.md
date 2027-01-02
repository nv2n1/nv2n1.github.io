---
title: "ample(1)"
name: "ample"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ample/"
description: "ample – Ample MP3 server"
---

<p>ample – Ample MP3 server</p> <h2>SYNOPSIS</h2>
<pre><code>ample [OPTION] [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ample</b> Ample is an MP3 server that allows you to listen to your music that can be stored locally or remotely. It does not intend to support mixing, radio shows etc. It's just an easy way to listen to your MP3's everywhere using the &quot;open location&quot; features already present in XMMS, WinAmp and Media Player. After installing, configuring and starting ample, try connecting to <b>http://server:1234/</b> with the &quot;open location&quot; feature of your favourite MP3 player or <b>http://server:1234/index.html</b> with your favourite web browser.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p </b><i>NUM </i><b>--port=</b><i>NUM</i></dt> 
<dd>Listen to TCP port <i>NUM</i>, default is 1234.</dd> 
<dt><b>-o --order</b></dt> 
<dd>When a list of files is requested, play them in alphabetical order.</dd> 
<dt><b>-c </b><i>NUM </i><b>--clients=</b><i>NUM</i></dt> 
<dd>Allow a maximum of <i>NUM</i> clients to be connected at the same time.</dd> 
<dt><b>-n --norecursive</b></dt> 
<dd>Don't automatically index files in subdirs of the directories being indexed</dd> 
<dt><b>-f </b><i>FILE </i><b>--conffile=</b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as config file instead of the default <i>/etc/ample.conf</i>. See <i>ample.conf</i>(5) for details.</dd> 
<dt><b>-m </b><i>FILE </i><b>--htmlfile=</b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as HTML template instead of the default <i>/etc/ample.html</i>. See <i>ample.html</i>(5) for details.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-d [</b><i>NUM</i><b>] --debug[=</b><i>NUM</i><b>]</b></dt> 
<dd>Print debug messages, a higher value of <i>NUM</i> means more detail.</dd> 
<dt><b>-t --trace</b></dt> 
<dd>Disables forking and backgrounding, useful for debugging.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-i --pidfile [PIDFILE]</b></dt> 
<dd>Write a PIDFILE to handle ample as a daemon</dd> 
<dt><b>[</b><i>PATH</i><b>...]</b></dt> 
<dd>These are path(s) to files or directories that Ample can use to populate it's list of MP3's. If <i>PATH</i> is a directory, all files (possibly recursively, see the <b>-n</b> option above) will be added. If <i>PATH</i> is a regular file ending with .mp3 it will be added and if it is a regular file ending with .m3u (MP3 playlist) the files listed in it will be added.  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/ample.conf</i></p>
<p>The default config file (another file may be used, see the <b>-f</b> option above). See <b>ample.conf</b>(5) for further details.</p>
<p><i>/etc/ample.html</i></p>
<p>The default HTML template file (another file may be used, see the <b>-m</b> option above). See <b>ample.html</b>(5) for further details.</p> <h2>BUGS</h2>
<p>Of course totally bugfree or your money back :-)</p>
 <h2>AUTHOR</h2>
<p>David Härdeman &lt;david@2gen.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>ample.conf</b>(5), <b>ample.html</b>(5)</p>
