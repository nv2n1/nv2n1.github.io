---
title: "h2cli(1)"
name: "h2cli"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h2cli/"
description: "h2cli – a CLI version of the advanced drum machine Hydrogen."
---

<p>h2cli – a CLI version of the advanced drum machine Hydrogen.</p> <h2>SYNOPSIS</h2>
<pre><code>h2cli options</code></pre><h2>DESCRIPTION</h2>
<p><b>h2cli</b> does not start up the GUI of <b>Hydrogen</b> but allows to do some batch processing using its core. It can be used in two different ways. Either for exporting a song into an audio file or for checking, extracting, installing, or upgrading an existing drumkit.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--driver</b>=[<i>AUDIO_DRIVER</i>]</dt> 
<dd>Use the selected audio driver. The description of this option in the --help output contains all audio drivers available on your system.</dd> 
<dt><b>-s</b>, <b>--song</b>=<i>FILE</i></dt> 
<dd>Load a song (<i>*.h2song</i>) at startup. Alternatively, you can just pass the filename without this option.</dd> 
<dt><b>-p</b>, <b>--playlist</b>=<i>FILE</i></dt> 
<dd>Load a playlist (<i>*.h2playlist</i>) at startup.</dd> 
<dt><b>-k</b>, <b>--kit</b>=<i>DRUMKIT_NAME</i></dt> 
<dd>Load a drumkit at startup.</dd> 
<dt><b>-o</b>, <b>--outfile</b>=<i>PATH</i></dt> 
<dd>Destination file (export).</dd> 
<dt><b>-r</b>, <b>--rate</b>=<i>INT</i></dt> 
<dd>Set bitrate while exporting a song.</dd> 
<dt><b>-b</b>, <b>--bits</b>=<i>INT</i></dt> 
<dd>Set bit depth while exporting a song.</dd> 
<dt><b>--compression-level</b>=<i>DOUBLE</i></dt> 
<dd>Trade-off between max. quality (<i>0.0</i>) and max. compression (<i>1.0</i>) while exporting a song.</dd> 
<dt><b>-I</b>, <b>--interpolation</b>=<i>INT</i></dt> 
<dd>Type of interpolation used during resampling (if required) while exporting a song. Available options are <i>0</i> (linear) [default], <i>1</i> (cosine), <i>2</i> (third), <i>3</i> (cubic), and <i>4</i> (hermite).</dd> 
<dt><b>-i</b>, <b>--install</b>=<i>FILE</i></dt> 
<dd>Install a drumkit (<i>*.h2drumkit</i>).</dd> 
<dt><b>-c</b>, <b>--check</b>=<i>FILE</i></dt> 
<dd>Validates a drumkit (<i>*.h2drumkit</i>) against the current drumkit format.</dd> 
<dt><b>-l</b>, <b>--legacy-check</b>=<i>FILE</i></dt> 
<dd>Validates a drumkit (<i>*.h2drumkit</i>) against the current as well as legacy drumkit formats.</dd> 
<dt><b>-u</b>, <b>--upgrade</b>=<i>FILE</i></dt> 
<dd>Upgrades a drumkit. The provided file can be either an absolute path to a folder containing a drumkit, an absolute path to a drumkit file (<i>drumkit.xml</i>) itself, or an absolute path to a compressed drumkit (<i>*.h2drumkit</i>). If no target folder was specified using the -t option, a backup of the drumkit is created and the original one is upgraded in place. If a compressed drumkit is provided as first argument, the upgraded drumkit will be compressed as well.</dd> 
<dt><b>-x</b>, <b>--extract</b>=<i>FILE</i></dt> 
<dd>Extracts the content of a drumkit (<i>*.h2drumkit</i>). If no target is specified using the -t option, this command behaves like --install.</dd> 
<dt><b>-t</b>, <b>--target</b>=<i>FOLDER</i></dt> 
<dd>Target folder the extracted (-x) or upgraded (-u) drumkit will be stored in. The folder is created if it does not exists yet.</dd> 
<dt><b>-O</b>, <b>--osc-port</b>=<i>PORT</i></dt> 
<dd>Use custom OSC port.</dd> 
<dt><b>-P</b>, <b>--data</b>=<i>PATH</i></dt> 
<dd>Use an alternate system data path.</dd> 
<dt><b>--user-data</b>=<i>PATH</i></dt> 
<dd>Use an alternate user data path.</dd>
<dd>The default one is <b>$HOME</b>/.hydrogen.</dd></dl>
<dl> 
<dt><b>--config</b>=<i>PATH</i></dt> 
<dd>Use an alternate config path.</dd>
<dd>The default one is <b>$HOME</b>/.hydrogen/hydrogen.conf.</dd></dl>
<dl> 
<dt><b>-V</b>, <b>--verbose</b>=[<i>LEVEL</i>]</dt> 
<dd>Print a lot of debugging info</dd>
<dd>Level, if present, may be <i>None</i>, <i>Error</i>, <i>Warning</i>, <i>Info</i>, or <i>Debug</i>.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--log-file</b>=<i>FILE</i></dt> 
<dd>Use custom log file.</dd> 
<dt><b>-T</b>, <b>--log-timestamps</b></dt> 
<dd>Add timestamps to all log messages.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version info.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message.</dd>
</dl> <h2>FILES</h2>
<p>For a comprehensive list of files, configuration, and environmental variables, please see the man page of <b>hydrogen</b> itself.</p> <h2>EXAMPLES</h2>
<p>Exporting a song into an audio file</p>
<dl> 
 
<dd>h2cli -s /usr/share/hydrogen/data/demo_songs/GM_kit_demo1.h2song -d GMRockKit -d auto -o ./example.wav</dd>
</dl>
<p>Check the format of a drumkit</p>
<dl> 
 
<dd>h2cli -c /usr/share/hydrogen/data/drumkits/GMRockKit</dd>
</dl> <h2>BUGS &amp; FEATURES REQUEST</h2>
<p>If you find any bug or if you would like to propose a new feature, please report it to https://github.com/hydrogen-music/hydrogen/issues</p> <h2>AUTHORS</h2>
<p>The hydrogen development team. See complete list at Hydrogen's &quot;About&quot; Dialog. You can contact them at &lt;hydrogen-devel@lists.sourceforge.net&gt;.</p>
<dl> 
<dt>Subscription to the mailing list can be done here :</dt> 
<dd>http://lists.sourceforge.net/lists/listinfo/hydrogen-devel .</dd>
</dl> <h2>SEE ALSO</h2>
<p>The main graphical application</p>
<p><b>hydrogen</b>(1)</p>
<p>A player Hydrogen-based songs on the command line</p>
<p><b>h2player</b>(1)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 2002-2008 Alessandro Cominu <br/> <b>Copyright (C)</b> 2008-2025 The hydrogen development team</p>
<p><b>Hydrogen</b> is free software; you can redistribute it and/or modify it under the terms of the GPL version 2 or later.</p>
