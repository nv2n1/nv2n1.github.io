---

title: "lmms(1)"
name: "lmms"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lmms/"
description: "lmms – software for easy music production"
---

<p>lmms – software for easy music production</p> <h2>SYNOPSIS</h2>
<pre><code>lmms [global options...] [action [action parameters...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>LMMS</b> is a free cross-platform alternative to commercial programs like FL Studio®, which allow you to produce music with your computer. This includes the creation of melodies and beats, the synthesis and mixing of sounds, and arranging of samples. You can have fun with your MIDI-keyboard and much more; all in a user-friendly and modern interface.</p>
<p>LMMS features components such as a Song Editor, a Beat+Bassline Editor, a Piano Roll, an FX Mixer as well as many powerful instruments and effects.</p>
 <h2>ACTIONS</h2>
<dl> 
<dt>&lt;no action&gt; [<i>options</i>...] [<i>project</i>]</dt> 
<dd>Start LMMS in normal GUI mode.</dd> 
<dt><b>dump</b> <i>in</i></dt> 
<dd>Dump XML of compressed (MMPZ) file <i>in</i>.</dd> 
<dt><b>render</b> <i>project</i> [<i>options</i>...]</dt> 
<dd>Render given project file.</dd> 
<dt><b>rendertracks</b> <i>project</i> [<i>options</i>...]</dt> 
<dd>Render each track to a different file.</dd> 
<dt><b>upgrade</b> <i>in</i> [<i>out</i>]</dt> 
<dd>Upgrade file <i>in</i> and save as <i>out</i>. Standard out is used if no output file is specified.  </dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>  --allowroot</b></dt> 
<dd>Bypass root user startup check (use with caution).</dd> 
<dt><b>-c, --config</b> <i>configfile</i></dt> 
<dd>Get the configuration from <i>configfile</i> instead of ~/.lmmsrc.xml (default).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.  </dd>
</dl> <h2>OPTIONS IF NO ACTION IS GIVEN</h2>
<dl> 
<dt><b>  --geometry</b> <i>geometry</i></dt> 
<dd>Specify the preferred size and position of the main window. <br/> <i>geometry</i> syntax is <i>xsize</i>x<i>ysize</i>+<i>xoffset</i>+<i>yoffset</i>. <br/> Default: full screen.</dd> 
<dt><b>  --import</b> <i>in</i> <b>-e</b></dt> 
<dd>Import MIDI or Hydrogen file <i>in</i>.  </dd>
</dl> <h2>OPTIONS FOR RENDER AND RENDERTRACKS</h2>
<dl> 
<dt><b>-a, --float</b></dt> 
<dd>Use 32bit float bit depth.</dd> 
<dt><b>-b, --bitrate</b> <i>bitrate</i></dt> 
<dd>Specify output bitrate in KBit/s (for OGG encoding only), default is 160.</dd> 
<dt><b>-f, --format</b> <i>format</i></dt> 
<dd>Specify format of render-output where <i>format</i> is either 'wav', 'ogg' or 'mp3'.</dd> 
<dt><b>-i, --interpolation</b> <i>method</i></dt> 
<dd>Specify interpolation method - possible values are <i>linear</i>, <i>sincfastest</i> (default), <i>sincmedium</i>, <i>sincbest</i>. <p>If -e is specified lmms exits after importing the file.</p> </dd> 
<dt><b>-l, --loop</b></dt> 
<dd>Render the given file as a loop, i.e. stop rendering at exactly the end of the song. Additional silence or reverb tails at the end of the song are not rendered.</dd> 
<dt><b>-m, --mode</b> <i>stereomode</i></dt> 
<dd>Set the stereo mode used for the MP3 export. <i>stereomode</i> can be either 's' (stereo mode), 'j' (joint stereo) or 'm' (mono). If no mode is given 'j' is used as the default.</dd> 
<dt><b>-o, --output</b> <i>path</i></dt> 
<dd>Render into <i>path</i>. <br/> For --render, this is interpreted as a file path. <br/> For --render-tracks, this is interpreted as a path to an existing directory.</dd> 
<dt><b>-p, --profile</b> <i>out</i></dt> 
<dd>Dump profiling information to file <i>out</i>.</dd> 
<dt><b>-s, --samplerate</b> <i>samplerate</i></dt> 
<dd>Specify output samplerate in Hz - range is 44100 (default) to 192000.</dd> 
<dt><b>-x, --oversampling</b> <i>value</i></dt> 
<dd>Specify oversampling, possible values: 1, 2 (default), 4, 8.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>https://lmms.io/</b> <b>https://lmms.io/documentation/</b> <b>https://github.com/LMMS/lmms</b></p> <h2>AUTHORS</h2>
<p>Tobias Doerffel &lt;tobydox/at/users.sourceforge.net&gt;, Paul Giblock and others. See AUTHORS for details.</p>
