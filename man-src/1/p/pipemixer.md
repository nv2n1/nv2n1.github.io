---
title: "pipemixer(1)"
name: "pipemixer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pipemixer/"
description: "pipemixer – audio mixer for pipewire"
---

<p>pipemixer – audio mixer for pipewire</p>
 <h2>SYNOPSIS</h2>
<pre><code>pipemixer [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>pipemixer is a terminal-based audio mixer for the pipewire audio system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config</b></dt> 
<dd>Path to configuration file, see <b>pipemixer.ini</b>(5) for details.</dd> 
<dt><b>-l, --loglevel</b></dt> 
<dd>Set log level. Accepted values: DEBUG, INFO, WARN, ERROR, QUIET.</dd> 
<dt><b>-L, --log-fd</b></dt> 
<dd>Write log output to the specified file descriptor (must be open for writing).</dd> 
<dt><b>-C, --color</b></dt> 
<dd>Force colored log output.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help message and exit.  </dd>
</dl> <h2>CONTROLS</h2>
<p>By default, pipemixer uses the following keybinds:</p>
<dl> 
<dt><b>j, Down arrow</b></dt> 
<dd>Move focus to the next item.</dd> 
<dt><b>k, Up arrow</b></dt> 
<dd>Move focus to the previous item.</dd> 
<dt><b>g, G</b></dt> 
<dd>Move to the first or to the last item, respectively.</dd> 
<dt><b>l, Right arrow</b></dt> 
<dd>Increase volume.</dd> 
<dt><b>h, Left arrow</b></dt> 
<dd>Decrease volume.</dd> 
<dt><b>t, Tab</b></dt> 
<dd>Switch to the next tab.</dd> 
<dt><b>T, Shift+Tab</b></dt> 
<dd>Switch to the previous tab.</dd> 
<dt><b>1, 2, 3, 4, 5</b></dt> 
<dd>Switch to the 1st, 2nd, 3rd, 4th, or 5th tab.</dd> 
<dt><b>m</b></dt> 
<dd>Toggle mute status.</dd> 
<dt><b>Space</b></dt> 
<dd>Toggle channel lock (affects whether volume changes apply to all channels).</dd> 
<dt><b>p</b></dt> 
<dd>Show route selection menu.</dd> 
<dt><b>P</b></dt> 
<dd>Show profile selection menu.</dd> 
<dt><b>D</b></dt> 
<dd>Set focused source or sink as default.</dd> 
<dt><b>Enter</b></dt> 
<dd>Confirm selection.</dd> 
<dt><b>Escape</b></dt> 
<dd>Cancel selection or quit pipemixer if not in menu.</dd> 
<dt><b>q</b></dt> 
<dd>Quit the application.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to https://github.com/heather7283/pipemixer/issues</p>
<p>When reporting bugs:</p>
<ul> <li>Provide backtrace with symbols if you experience a crash.</li> <li>Describe steps necessary to reproduce the issue.</li> <li>Attach output of pw-dump (note that it might contain sensitive information).  </li>
</ul> <h2>SEE ALSO</h2>
<p>pulsemixer: https://github.com/GeorgeFilipkin/pulsemixer <br/> pwvucontrol: https://github.com/saivert/pwvucontrol</p>
<p><b>pipemixer.ini</b>(5), <b>wpctl</b>(1)</p>
