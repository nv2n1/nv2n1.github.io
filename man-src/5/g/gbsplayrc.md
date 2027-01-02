---
title: "gbsplayrc(5)"
name: "gbsplayrc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gbsplayrc/"
description: "gbsplayrc – Gameboy sound player configuration file"
---

<p>gbsplayrc – Gameboy sound player configuration file</p> <h2>DESCRIPTION</h2>
<p>This manpage describes the configuration file format of <b>gbsplay</b>(1).</p> <h2>SYNTAX</h2>
<p>A configuration file is a text file that may contain options for <b>gbsplay</b>(1) as well as comments.</p>
<p>Comments are introduced by a hash mark (&quot;<b>#</b>&quot;). A comment continues to the end of the line.</p>
<p>Whitespace, including empty lines, is ignored.</p>
<p>An option is set by giving the option name, followed by an equal sign (&quot;<b>=</b>&quot;) and the option value.</p> <h3>Option value types</h3>
<p>Option values can be of these types:</p>
<dl> 
<dt><b>Boolean</b></dt> 
<dd>An integer number in decimal. <b>0</b> is considered <i>false</i>, everything else is <i>true</i>.</dd> 
<dt><b>Endian</b></dt> 
<dd>A string to select the endianness:</dd>
</dl> <dl> 
<dt><b>native</b></dt> 
<dd>native endian</dd> 
<dt><b>little</b></dt> 
<dd>little endian</dd> 
<dt><b>big</b></dt> 
<dd>big endian</dd>
</dl> 
<p>For backwards compatibility you can also use just the first character of each option (&quot;<b>n</b>&quot;, &quot;<b>l</b>&quot; or &quot;<b>b</b>&quot;).</p>
<dl> 
<dt><b>Filter type</b></dt> 
<dd>A string to select the output high-pass filter:</dd>
</dl> <dl> 
<dt><b>dmg</b></dt> 
<dd>Gameboy Classic</dd> 
<dt><b>cgb</b></dt> 
<dd>Gameboy Color</dd> 
<dt><b>off</b></dt> 
<dd>no filter</dd>
</dl> <dl> 
<dt><b>Integer</b></dt> 
<dd>An integer number in decimal.</dd> 
<dt><b>Loop mode</b></dt> 
<dd>A string to select the loop mode:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>no looping</dd> 
<dt><b>range</b></dt> 
<dd>loop over selected subsongs</dd> 
<dt><b>single</b></dt> 
<dd>loop a single subsong</dd>
</dl> 
<p>See <i>LOOP MODES</i> in <b>gbsplay</b>(1) for details.</p>
<dl> 
<dt><b>Play mode</b></dt> 
<dd>A string to select the play mode:</dd>
</dl> <dl> 
<dt><b>linear</b></dt> 
<dd>play subsongs in linear order</dd> 
<dt><b>random</b></dt> 
<dd>play subsongs in random order where every subsong can be played multiple times</dd> 
<dt><b>shuffle</b></dt> 
<dd>play subsongs in random order where every subsong is played only once</dd>
</dl> <dl> 
<dt><b>Plugin</b></dt> 
<dd>The name of an output plugin. Run `<i>gbsplay -o list</i>' to get a list of all available output plugins.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>endian</b> = <b><i>Endian</i></b></dt> 
<dd>Set the output endianness.</dd> 
<dt><b>fadeout</b> = <b><i>Integer</i></b></dt> 
<dd>Set the fadeout time in seconds. Instead of cutting the subsong off hard, do a soft fadeout.</dd> 
<dt><b>filter_type</b> = <b><i>Filter type</i></b></dt> 
<dd>Set the output high-pass filter.</dd> 
<dt><b>loop</b> = <b><i>Boolean</i></b></dt> 
<dd>Set the loop mode to &quot;<b>range</b>&quot; when enabled. Set the loop mode to &quot;<b>none</b>&quot; when disabled. Deprecated in favor of the <b>loop_mode</b> option.</dd> 
<dt><b>loop_mode</b> = <b><i>Loop mode</i></b></dt> 
<dd>Set the desired loop mode.</dd> 
<dt><b>output_plugin</b> = <b><i>Plugin</i></b></dt> 
<dd>Set the sound output plugin.</dd> 
<dt><b>play_mode</b> = <b><i>Play mode</i></b></dt> 
<dd>Set the desired play mode.</dd> 
<dt><b>rate</b> = <b><i>Integer</i></b></dt> 
<dd>Set the samplerate in Hz.</dd> 
<dt><b>refresh_delay</b> = <b><i>Integer</i></b></dt> 
<dd>Set the refresh delay in milliseconds. Larger values will lower CPU usage, but things as subsong changes, fadeouts, reactions to keypresses and the on-screen display will be delayed.</dd> 
<dt><b>silence_timeout</b> = <b><i>Integer</i></b></dt> 
<dd>Set the silence timeout in seconds. When a subsong contains silence for the given time, the player will skip to the next subsong.</dd> 
<dt><b>subsong_gap</b> = <b><i>Integer</i></b></dt> 
<dd>Set the subsong gap in seconds. Before playing the next subsong after the subsong timeout, <i>subsong_gap</i> seconds of silence will be played.</dd> 
<dt><b>subsong_timeout</b> = <b><i>Integer</i></b></dt> 
<dd>Set the subsong timeout in seconds. When a subsong has been played for the given time, the player will skip to the next subsong. A timeout of 0 seconds disables automatic subsong changes.</dd> 
<dt><b>verbosity</b> = <b><i>Integer</i></b></dt> 
<dd>Set the verbosity level (default: 3). A value of 0 means no messages on stdout.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/gbsplayrc</i></dt> 
<dd>Default location of the global configuration file.</dd> 
<dt><i>~/.gbsplayrc</i></dt> 
<dd>User configuration file.</dd>
</dl> <h2>BUGS</h2>
<p>If you encounter bugs, please report them via <i>https://github.com/mmitch/gbsplay/issues</i></p> <h2>EXAMPLE</h2>
<p>A simple configuration file might look like this:</p>
 <pre># select NAS output plugin and play subsongs for at most 5 minutes
output_plugin = nas
subsong_timeout = 300</pre>  <h2>AUTHORS</h2>
<p><b>gbsplay</b> was written by Tobias Diedrich &lt;<i>ranma+gbsplay@tdiedrich.de</i>&gt; (with contributions from others, see README.md).</p> <h2>COPYRIGHT</h2>
<p><b>gbsplay</b> is licensed under GNU GPL v1 or, at your option, any later version.</p> <h2>SEE ALSO</h2>
<p><b>gbsplay</b>(1), <b>gbsinfo</b>(1)</p>
