---

title: "aaxine(1)"
name: "aaxine"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aaxine/"
description: "aaxine – an ASCII art video player"
---

<p>aaxine – an ASCII art video player</p>
 <h2>SYNOPSIS</h2>
<pre><code>aaxine [aalib-options] [-A&lt;audio-driver&gt;] [-a&lt;audio-channel&gt;] [-R&lt;rec-by&gt;] [MRL...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>aaxine</b> program. Aaxine, is an aalib based frontend for libxine, a versatile video/multimedia player.</p>
<p><b>aaxine</b> is for those who don't have a high end video card, but just want to watch DVDs on their good old vt100 ;-)</p>
<p>Like xine, <b>aaxine</b> plays MPEG system (audio and video) streams, mpeg elementary streams (e.g. .mp3 or .mpv files), avi files (using win32 codecs or ffmpeg), (S)VCDs, DVDs and many more. In short, anything that's supported by xine-lib.</p>
 <h2>OPTIONS</h2>
<p>The program follows usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below. For a complete description, see <i>README</i> and <i>FAQ</i> in <i>/usr/share/doc/xine-ui</i> or on the xine home page.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and available output drivers (plugins).</dd>
</dl>
<p>A big bunch of these options is provided by aalib. Please refer to your aalib documentation for those!</p>
<p>The remaining options, labelled <b>AAXINE options:</b> when listed with &quot;<i>aaxine --help</i>&quot;, are explained here.</p>
<dl> 
<dt><b>-A, --audio-driver </b><i>&lt;drv&gt;</i></dt> 
<dd>Use given audio driver. Available drivers can be listed with &quot;aaxine --help&quot;</dd> 
<dt><b>-a, --audio-channel </b><i>&lt;num&gt;</i></dt> 
<dd>Use given audio channel. Channels are sequentially numbered from 0 for first audio track.</dd> 
<dt><b>-R, --recognize-by </b><i>[option]</i></dt> 
<dd>Determine the method used to recognize stream type. Possible options are: <br/> `<b>default</b>': by content, then by extension, <br/> `<b>revert</b>': by extension, then by content, <br/> `<b>content</b>': only by content, <br/> `<b>extension</b>': only by extension. <br/> If <b>-R</b> is given without an additional option, `<b>revert</b>' is selected.  </dd>
</dl> <h2>MRLs</h2>
<p>MRLs are similar to URLs in your web browser. They describe the media to read from. valid MRLs may be plain file names or one of the following: <br/> <b>file:</b><i>&lt;path&gt;</i> <br/> <b>fifo:</b><i>&lt;path&gt;</i> <br/> <b>stdin:/</b> <br/> <b>dvd:/</b><i>&lt;title&gt;</i><b>.</b><i>&lt;part&gt;</i> <br/> <b>vcd:/</b><i>&lt;tracknumber&gt;</i> <br/> <b>tcp://</b><i>&lt;host&gt;</i><b>:</b><i>&lt;port&gt;</i> <br/> <b>rtp://</b><i>&lt;host&gt;</i><b>:</b><i>&lt;port&gt;</i> <br/> <b>udp://</b><i>&lt;host&gt;</i><b>:</b><i>&lt;port&gt;</i> <br/> <b>mms://</b><i>&lt;host&gt;...</i> <br/> <b>http://</b><i>&lt;host&gt;...</i> <br/> <b>cdda://</b><i>&lt;tracknumber&gt;</i></p>
<p>Several MRLs may be specified in order to play a number of consecutive streams. Additional input plugins will provide additional MRL types. The ones listed above are available with stock libxine... <br/> After a delimiting <b>#</b> you can add several stream parameters:</p>
<dl> 
<dt><b>novideo</b></dt> 
<dd>video will be ignored</dd> 
<dt><b>noaudio</b></dt> 
<dd>audio will be ignored</dd> 
<dt><b>nospu</b></dt> 
<dd>subpictures will be ignored</dd> 
<dt><b>demux:</b><i>&lt;demux name&gt;</i></dt> 
<dd>specify the demux plugin to use</dd> 
<dt><b>volume:</b><i>&lt;level&gt;</i></dt> 
<dd>set audio volume</dd> 
<dt><b>compression:</b><i>&lt;level&gt;</i></dt> 
<dd>set audio dynamic range compression</dd> 
<dt><i>&lt;config entry&gt;</i><b>:</b><i>&lt;config value&gt;</i></dt> 
<dd>assign a new value to any config entry  </dd>
</dl> <h2>CONTROL KEYS</h2>
<p>Many features can be controlled by pressing control keys. The Key bindings are:</p>
<dl> 
<dt><b>&lt;RETURN&gt;</b> / <b>R</b></dt> 
<dd>Play</dd> 
<dt><b>&lt;SPACE&gt;</b> / <b>P</b></dt> 
<dd>Pause</dd> 
<dt><b>0</b></dt> 
<dd>Jump to start of current stream</dd> 
<dt><b>1</b> .. <b>9</b></dt> 
<dd>Jump to 10%..90% of current stream</dd> 
<dt><b>&lt;PgUp&gt;</b></dt> 
<dd>Jump to previous stream in playlist</dd> 
<dt><b>&lt;PgDown&gt;</b></dt> 
<dd>Jump to next stream in playlist</dd> 
<dt><b>+</b></dt> 
<dd>Select next audio channel (may take up to a few seconds to take effect)</dd> 
<dt><b>-</b></dt> 
<dd>Select prev audio channel</dd> 
<dt><b>Q</b></dt> 
<dd>Exit.  </dd>
</dl> <h2>BUGS</h2>
<p>none, of course ;-) Well, there are surely a few of those. You can probably best ask for support (and report bugs) on our mailing list at &lt;xine-user@lists.sf.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xine/">xine</a></b>(1), <a href="http://www.xine-project.org/"><b>http://www.xine-project.org/,</b></a> <a href="http://aa-project.sourceforge.net/aalib/"><b>http://aa-project.sf.net/aalib,</b></a> <b>xine-lib</b>(3)</p>
 <h2>AUTHOR</h2>
<p>Siggi Langauf for the xine project.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001 The xine project</p>
