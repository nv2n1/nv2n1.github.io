---

title: "kdenlive_render(1)"
name: "kdenlive_render"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdenlive_render/"
description: "kdenlive_render – Render program for Kdenlive."
---

<p>kdenlive_render – Render program for Kdenlive.</p> <h2>SYNOPSIS</h2>
<pre><code>kdenlive_render [-erase] [in=pos] [out=pos] [render] [profile] [rendermodule] [player] [src] [dest] [[arg1] [arg2] ...]</code></pre><h2>DESCRIPTION</h2>
<p>Render program for Kdenlive. Renders kdenlive project detached from Kdenlive, while providing feedback through kuiserver. This program is not meant to be called directly by users, but is called from Kdenlive, when a rendering process is started.</p> <h2>OPTIONS</h2> <h3>Options:</h3>
<dl> 
<dt><b>-erase</b></dt> 
<dd>If present, src file will be erased after rendering</dd> 
<dt><b>in=pos</b></dt> 
<dd>Start rendering at frame pos</dd> 
<dt><b>out=pos</b></dt> 
<dd>End rendering at frame pos</dd> 
<dt><b>render</b></dt> 
<dd>Path to MLT melt render program</dd> 
<dt><b>profile</b></dt> 
<dd>The MLT video profile</dd> 
<dt><b>rendermodule</b></dt> 
<dd>The MLT consumer used for rendering, usually it is avformat</dd> 
<dt><b>player</b></dt> 
<dd>Path to video player to play when rendering is over, use '-' to disable playing</dd> 
<dt><b>src</b></dt> 
<dd>Source file - usually MLT playlist</dd> 
<dt><b>dest</b></dt> 
<dd>Destination file</dd> 
<dt><b>args</b></dt> 
<dd>Space separated libavformat arguments</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>KDENLIVE_RENDER_LOG</b></dt> 
<dd>If $<b>KDENLIVE_RENDER_LOG</b> is set, a log will be written to /tmp/kdenlive_render.log.XXXXXXXX, that contains information about the result of calling melt, ffmpeg, etc. This can be used for debugging.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Please see the homepage at <b>http://www.kdenlive.org/</b></p> <h2>AUTHORS</h2>
<pre>Jean-Baptiste Mardelle &lt;jb@kdenlive.org&gt;
Marco Gittler &lt;g.marco@freenet.de&gt;
</pre>
