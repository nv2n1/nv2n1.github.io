---

title: "axfer-list(1)"
name: "axfer-list"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axfer-list/"
description: "axfer-list – dump lists of available sound devices and nodes to transfer audio data frame."
---

<p>axfer-list – dump lists of available sound devices and nodes to transfer audio data frame.</p>
 <h2>SYNOPSIS</h2>
<p>axfer list direction target</p><p>direction = capture | playback</p><p>target = device | pcm</p><h2>DESCRIPTION</h2>
<p>The <b>list</b> subcommand of <b>axfer</b> dumps lists of available nodes to transfer audio data frame. At present, the subcommand is helpful just for libasound backend of <b>transfer</b> subcommand.</p>
 <h2>OPTIONS</h2> <h3>Direction</h3>
<dl> 
<dt><b>capture</b></dt> 
<dd>Operates for capture transmission.  </dd> 
<dt><b>playback</b></dt> 
<dd>Operates for playback transmission.  </dd>
</dl> <h3>Target</h3>
<dl> 
<dt><b>device</b></dt> 
<dd>Dumps a list of all soundcards and digital audio devices available in <i>libasound</i> backend for <i>tranfer</i> subcommand.  </dd> 
<dt><b>pcm</b></dt> 
<dd>Dumps a list of all PCM nodes available in alsa-lib configuration space in <i>libasound</i> backend for <i>transfer</i> subcommand.  </dd>
</dl> <h2>COMPATIBILITY TO APLAY</h2>
<p>Options of <i>-l</i> , <i>--list-devices</i> are handled as <i>device</i> operation. Options of <i>-L</i> , <i>--list-pcms</i> are handled as <i>pcm</i> operation.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-axfer/">axfer</a>(1),</b> <b><a href="/docs/linux/man/1-axfer-transfer/">axfer-transfer</a>(1),</b> <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1),</b> <b><a href="/docs/linux/man/1-amixer/">amixer</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>Takashi Sakamoto &lt;o-takashi@sakamocchi.jp&gt;</p>
