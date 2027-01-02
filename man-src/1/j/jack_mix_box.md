---
title: "jack_mix_box(1)"
name: "jack_mix_box"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_mix_box/"
description: "jack_mix_box – A minimal JACK audio mixer with MIDI volume control"
---

<p>jack_mix_box - A minimal JACK audio mixer with MIDI volume control</p> <h2>SYNOPSIS</h2>
<pre><code>jack_mix_box [-n &lt;name&gt;] [-p] [-s] [-v &lt;dB&gt;] MIDI_CC...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>jack_mix_box</b> command.</p>
<p><b>jack_mix_box</b> is a minimal, GUI-less version of <b>jack_mixer</b>. It creates a JACK client with stereo output ports and a fixed number of mono or stereo input ports. The number of input ports and the MIDI Control Change message controlling the volume level of each is set via the command line. The signal of each input channel is mixed into the stereo outputs.</p> <h2>OPTIONS</h2>
<p>Positional arguments:</p> <p>MIDI_CC... add input channel controlled by MIDI_CC</p><p>Optional arguments:</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>print this help message</dd> 
<dt><b>-n<b>,</b><b> --name</b></b></dt> 
<dd>set JACK client name</dd> 
<dt><b>-p<b>,</b><b> --pickup</b></b></dt> 
<dd>enable MIDI pickup mode (default: jump-to-value)</dd> 
<dt><b>-s<b>,</b><b> --stereo</b></b></dt> 
<dd>make all input channels stereo with left+right input</dd> 
<dt><b>-v<b>,</b><b> --volume</b></b></dt> 
<dd>initial volume gain in dBFS (default 0.0, i.e. unity gain)</dd>
</dl>
<h2>USAGE</h2>
<p>Each positional argument is interpreted as a MIDI Control Change number and adds a mixer channel with one (mono) or left+right (stereo) inputs, whose volume can be controlled via the given MIDI Control Change.</p>
<p>Use <b>jack_connect</b> or any other JACK conmection manager to connect other JACK clients or system ports to the input and output port.</p>
<p>Send a <b>SIGUSR1</b> signal to the <b>jack_mix_box</b> process to have the current volumes per input channel reported to the standard output.</p> <h3>JACK AUDIO AND MIDI PORTS</h3> <ul> <li>For each input channel, <b>jack_mix_box</b> will create one (if it is a mono channel) or two (stereo) JACK audio input ports. The input port(s) will be named &quot;Channel &lt;n&gt;&quot;, where &quot;&lt;n&gt;&quot; is the channel number, and have an &quot; L&quot; resp. &quot; R&quot; suffix, it the channel is stereo.</li> <li>It will create two JACK audio output ports named &quot;MAIN L&quot; and &quot;MAIN R&quot;.</li> <li>It will also create one JACK MIDI input (&quot;midi in&quot;) and one MIDI output (&quot;midi out&quot;) port.</li>
</ul><h2>ENVIRONMENT</h2> <dl> 
<dt><b><b>LANGUAGE</b>, <b>LC_ALL</b>, <b>LC_MESSAGES</b>, and <b>LANG</b></b></dt> 
<dd>The first of these environment variables set to a non-empty value is used to determine the language(s) for loading gettext translation files. The value should be a colon separated list of language codes.</dd> 
<dt><b><b>LC_NUMERIC</b></b></dt> 
<dd>The language set via this environment determines the floating point number format used to parse volume levels given on the command line and to format them in the output. If <b>LC_NUMERIC</b> is not set, its value is inherited from one of the language environment variables described above.</dd> 
<dt><b><b>LOCALEDIR</b></b></dt> 
<dd>With this environment variable, the base directory for the gettext translation files can be changed from the default set at compile time, which is usually <b>&lt;prefix&gt;/share/locale</b>.</dd>
</dl><h2>SIGNALS</h2> <dl> 
<dt><b><b>SIGUSR1</b></b></dt> 
<dd>Send <b>SIGUSR1</b> to the <b>jack_mix_box</b> process to have the current volumes reported per input channel.</dd>
</dl><h2>SEE ALSO</h2> <ul> <li>Project homepage (&lt;https://rdio.space/jackmixer/&gt;)</li> <li>Source code repository on GitHub (&lt;https://github.com/jack-mixer/jack_mixer&gt;)</li> <li>JACK Audio Connection Kit (&lt;https://jackaudio.org/&gt;)</li>
</ul><h2>Author</h2>
<p>Nedko Arnaudov &lt;nedko@arnaudov.name&gt; (original author), Frédéric Peters &lt;fpeters@0d.be&gt; (current maintainer).</p> <h2>Copyright</h2>
<p>GNU General Public License Version 2</p>
