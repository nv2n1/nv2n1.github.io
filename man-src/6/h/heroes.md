---
title: "heroes(6)"
name: "heroes"
section: "6"
letter: "h"
url: "/docs/linux/man/6-heroes/"
description: "Heroes – a game like Nibbles or Tron, just better"
---

<p>Heroes – a game like Nibbles or Tron, just better</p> <h2>SYNOPSIS</h2>
<pre><code>heroes [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Heroes is a game similar to the &quot;Tron&quot; and &quot;Nibbles&quot; games of yore but includes many graphical improvements and new game features.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>General options:</h3>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't print warning messages</dd> 
<dt><b>-Q</b>, <b>--really-quiet</b></dt> 
<dd>don't even print error messages</dd> 
<dt><b>-v</b>, <b>--verbose</b>=<i>CHANNELS</i></dt> 
<dd>enable or disable debugging channels (see <b>--list</b>=<i>debug</i> for available channels)</dd> 
<dt><b>-l</b>, <b>--list</b>=<i>WORD</i></dt> 
<dd>show some internal information; WORD can be 'debug', 'resources', 'sound-drivers' or 'sound-tracks'</dd>
</dl> <h3>Sound options:</h3>
<dl> 
<dt><b>-d</b>, <b>--driver</b>=<i>N[</i>,OPTIONS]</dt> 
<dd>use Nth driver for sound output (0:autodetect) (see <b>--list</b>=<i>sound-drivers</i> for available Ns)</dd> 
<dt><b>-S</b>, <b>--no-sound</b></dt> 
<dd>disable sound</dd> 
<dt><b>-X</b>, <b>--no-sfx</b></dt> 
<dd>disable sound-effects</dd> 
<dt><b>-m</b>, <b>--mono</b></dt> 
<dd>non-stereo output</dd> 
<dt><b>-8</b>, <b>--8bits</b></dt> 
<dd>8bits sound output</dd> 
<dt><b>-i</b>, <b>--high-quality</b></dt> 
<dd>high quality mixer</dd>
</dl> <h3>Display options:</h3>
<dl> 
<dt><b>-G</b>, <b>--gfx-options</b>=<i>OPTIONS</i></dt> 
<dd>pass OPTIONS to the display driver</dd> 
<dt><b>-F</b>, <b>--full-screen</b></dt> 
<dd>full screen mode</dd> 
<dt><b>-2</b>, <b>--double</b></dt> 
<dd>stretch the display twofold</dd> 
<dt><b>-3</b>, <b>--triple</b></dt> 
<dd>stretch the display threefold</dd> 
<dt><b>-4</b>, <b>--quadruple</b></dt> 
<dd>stretch the display fourfold</dd> 
<dt><b>-e</b>, <b>--even-lines</b></dt> 
<dd>display only even-lines</dd>
</dl> <h3>Miscellaneous options:</h3>
<dl> 
<dt><b>--cpu-off</b></dt> 
<dd>disable computer opponents</dd> 
<dt><b>--default-scores</b></dt> 
<dd>restore default scores file</dd> 
<dt><b>--default-options</b></dt> 
<dd>restore default options file</dd> 
<dt><b>--default-saves</b></dt> 
<dd>restore default saves file</dd> 
<dt><b>-s</b>, <b>--swap-sides</b></dt> 
<dd>swap sides in two player mode</dd> 
<dt><b>--no-double-fx</b></dt> 
<dd>disable combination of rotozoom and waves</dd> 
<dt><b>-g</b>, <b>--go</b></dt> 
<dd>skip the introduction</dd> 
<dt><b>-J</b>, <b>--no-joystick</b></dt> 
<dd>disable joystick handling</dd>
</dl>
<p>These options can be set in your file ~/.heroes/heroesrc (which is read before parsing other command line options) using a line like the following:</p>
<dl> 
 
<dd>Options: <b>-gs</b> <b>-d3</b>,buffer=11,count=4</dd>
</dl>
<p>Visit http://heroes.sourceforge.net/ for news, documentation, and updates.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;heroes-bugs@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Alexandre Duret-Lutz, Romuald Genevois, Alexandre Liverneaux and Philippe Meisburger. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Heroes</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Heroes</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Heroes</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
