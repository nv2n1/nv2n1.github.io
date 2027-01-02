---
title: "ssr-binaural.nox(1)"
name: "ssr-binaural-nox"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssr-binaural-nox/"
description: "SSR – manual page for the binaural renderer"
---

<p>SSR – manual page for the binaural renderer</p> <h2>SYNOPSIS</h2>
<pre><code>ssr-binaural [OPTIONS] &lt;scene-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The SoundScape Renderer (SSR) is a tool for real-time spatial audio reproduction providing a variety of rendering algorithms.</p> <h2>OPTIONS</h2> <h3>Renderer-specific options:</h3>
<dl> 
<dt><b>--hrirs</b>=<i>FILE</i></dt> 
<dd>Load HRIRs for binaural renderer from FILE</dd> 
<dt><b>--hrir-size</b>=<i>N</i></dt> 
<dd>Truncate HRIRs to length N</dd> 
<dt><b>--prefilter</b>=<i>FILE</i></dt> 
<dd>Load WFS prefilter from FILE</dd> 
<dt><b>-o</b>, <b>--ambisonics-order</b>=<i>VALUE</i></dt> 
<dd>Ambisonics order to use for AAP (default: maximum)</dd> 
<dt><b>--in-phase-rendering</b></dt> 
<dd>Use in-phase rendering for AAP renderer</dd>
</dl> <h3>JACK options:</h3>
<dl> 
<dt><b>-n</b>, <b>--name</b>=<i>NAME</i></dt> 
<dd>Set JACK client name to NAME</dd> 
<dt><b>--input-prefix</b>=<i>PREFIX</i></dt> 
<dd>Input port prefix (default: &quot;system:capture_&quot;)</dd> 
<dt><b>--output-prefix</b>=<i>PREFIX</i></dt> 
<dd>Output port prefix (default: &quot;system:playback_&quot;)</dd> 
<dt><b>-f</b>, <b>--freewheel</b></dt> 
<dd>Use JACK in freewheeling mode</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Read configuration from FILE</dd> 
<dt><b>-s</b>, <b>--setup</b>=<i>FILE</i></dt> 
<dd>Load reproduction setup from FILE</dd> 
<dt><b>--threads</b>=<i>N</i></dt> 
<dd>Number of audio threads (default: auto)</dd> 
<dt><b>-r</b>, <b>--record</b>=<i>FILE</i></dt> 
<dd>Record the audio output of the renderer to FILE</dd> 
<dt><b>--decay-exponent</b>=<i>VALUE</i></dt> 
<dd>Exponent that determines the amplitude decay (default: 1) (disabled at compile time!)</dd> 
<dt><b>--loop</b></dt> 
<dd>Loop all audio files</dd> 
<dt><b>--master-volume-correction</b>=<i>VALUE</i></dt> 
<dd>Correction of the master volume in dB (default: 0 dB)</dd> 
<dt><b>--auto-rotation</b> Auto-rotate sound sources' orientation toward the</dt> 
<dd>reference</dd> 
<dt><b>--no-auto-rotation</b></dt> 
<dd>Don't auto-rotate sound sources' orientation toward the reference</dd> 
<dt><b>-i</b>, <b>--ip-server</b></dt> 
<dd>Start IP server (not enabled at compile time!)</dd> 
<dt><b>-I</b>, <b>--no-ip-server</b></dt> 
<dd>Don't start IP server (default)</dd> 
<dt><b>--websocket-server</b></dt> 
<dd>Start WebSocket server (not enabled at compile time!)</dd> 
<dt><b>--no-websocket-server</b></dt> 
<dd>Don't start WebSocket server (default)</dd> 
<dt><b>--fudi-server</b></dt> 
<dd>Start FUDI server (not enabled at compile time!)</dd> 
<dt><b>--no-fudi-server</b></dt> 
<dd>Don't start FUDI server (default)</dd> 
<dt><b>--follow</b></dt> 
<dd>Wait for another SSR instance to connect</dd> 
<dt><b>--no-follow</b></dt> 
<dd>Don't follow another SSR instance (default)</dd> 
<dt><b>-g</b>, <b>--gui</b></dt> 
<dd>Start GUI (not enabled at compile time!)</dd> 
<dt><b>-G</b>, <b>--no-gui</b></dt> 
<dd>Don't start GUI (default)</dd> 
<dt><b>-t</b>, <b>--tracker</b>=<i>TYPE</i></dt> 
<dd>Select head tracker, possible value(s): fastrak patriot razor</dd> 
<dt><b>--tracker-port</b>=<i>PORT</i></dt> 
<dd>Port name/number of head tracker, e.g. <i>/dev/ttyS1</i></dd> 
<dt><b>-T</b>, <b>--no-tracker</b></dt> 
<dd>Don't use a head tracker (default)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity level (up to <b>-vvv</b>)</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information and exit</dd>
</dl> <h2>AUTHOR</h2> <h3>Written by:</h3>
<dl> 
 
<dd>Matthias Geier, Jens Ahrens</dd>
</dl> <h3>Scientific supervision:</h3>
<dl> 
 
<dd>Sascha Spors</dd>
</dl> <h3>Contributions by:</h3>
<dl> 
 
<dd>Peter Bartz, Florian Hinterleitner, Torben Hohn, Christoph Hohnerlein, Christoph Hold, Lukas Kaser, André Möhl, Till Rettberg, David Runge, Fiete Winter, IOhannes m zmölnig</dd>
</dl> <h3>GUI design:</h3>
<dl> 
 
<dd>Katharina Bredies, Jonas Loh, Jens Ahrens</dd>
</dl> <h3>Logo design:</h3>
<dl> 
 
<dd>Fabian Hemmert</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;ssr@spatialaudio.net&gt; <br/> SSR home page: &lt;http://spatialaudio.net/ssr/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Division of Applied Acoustics, Chalmers University of Technology <br/> Copyright © 2014 Institut für Nachrichtentechnik, Universität Rostock <br/> Copyright © 2012 Quality &amp; Usability Lab, Telekom Innovation Laboratories, TU Berlin</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
