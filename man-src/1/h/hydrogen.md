---
title: "hydrogen(1)"
name: "hydrogen"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrogen/"
description: "Hydrogen – an advanced drum machine and step sequencer."
---

<p>Hydrogen – an advanced drum machine and step sequencer.</p> <h2>SYNOPSIS</h2>
<pre><code>hydrogen [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Hydrogen</b> is both a drum sequencer for pattern-based programming and a drum synth. Its simple yet feature-rich design makes it a versatile companion, be it for quick practice at home, professional usage as fully-fledged drum machine in your studio, or drum looper on steroids for your live performance.</p>
<p>Features: <br/> - First-class <b>MIDI</b> support <br/> - Highly customizable <br/> - Stable and performant <br/> - Loads of drumkits to choose from <br/> - In-depth control of instrument, sample, and note properties <br/> - High quality time-stretching and pitch shifting <br/> - Automate it using <b>MIDI</b> or <b>OSC</b> API</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--driver</b>=[<i>AUDIO_DRIVER</i>]</dt> 
<dd>Use the selected audio driver. The description of this option in the --help output contains all audio drivers available on your system.</dd> 
<dt><b>-s</b>, <b>--song</b>=<i>FILE</i></dt> 
<dd>Load a song (<i>*.h2song</i>) at startup. Alternatively, you can just pass the filename without this option.</dd> 
<dt><b>-p</b>, <b>--playlist</b>=<i>FILE</i></dt> 
<dd>Load a playlist (<i>*.h2playlist</i>) at startup.</dd> 
<dt><b>-k</b>, <b>--kit</b>=<i>DRUMKIT_NAME</i></dt> 
<dd>Load a drumkit at startup.</dd> 
<dt><b>-i</b>, <b>--install</b>=<i>FILE</i></dt> 
<dd>Install a drumkit (<i>*.h2drumkit</i>).</dd> 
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
<dt><b>--layout</b>=AYOUT</dt> 
<dd>UI layout. Either <i>tabbed</i> or <i>single</i> (default).</dd> 
<dt><b>-n</b>, <b>--nosplash</b></dt> 
<dd>Hide splash screen.</dd> 
<dt><b>-V</b>, <b>--verbose</b>=[<i>LEVEL</i>]</dt> 
<dd>Print a lot of debugging info</dd>
<dd>Level, if present, may be <i>None</i>, <i>Error</i>, <i>Warning</i>, <i>Info</i>, or <i>Debug</i>.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--log-file</b>=<i>FILE</i></dt> 
<dd>Use custom log file.</dd> 
<dt><b>-T</b>, <b>--log-timestamps</b></dt> 
<dd>Add timestamps to all log messages.</dd> 
<dt><b>--log-colors</b></dt> 
<dd>Use ANSI colors in log messages (default).</dd> 
<dt><b>--no-log-colors</b></dt> 
<dd>Suppress ANSI colors in log messages.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version info.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$HOME</b>/.hydrogen/data/drumkits</dt> 
<dd>User-level drumkit folder. All drumkits you download via the online import as well as those you created manually will end up here. A portable version of a drumkit - the <i>.h2drumkit</i> tar archive file - can included into this folder using the --install option. Only those kits residing either in this folder or in the system drumkit folder (for those kits you received via your package manager) will show up in the Sound Library.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/patterns</dt> 
<dd>If you save a pattern, it will be exported as <i>.h2pattern</i> XML file into this folder. Only the patterns residing in here will show up in the Sound Library.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/playlists</dt> 
<dd>This folder may have been original designed for holding <i>.h2playlist</i> XML files. But it does not serve any special purpose anymore and you can put them where ever you want.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/plugins</dt> 
<dd>In here you can put <b>LADSPA</b> plugins to be used by Hydrogen, which are not within <b>LADSPA_PATH</b>.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/scripts</dt> 
<dd>Playlists in Hydrogen can be configured to run a <b>BASH</b> script before loading a particular song. This folder may have been original designed for holding those script but you can put them where ever you want.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/songs</dt> 
<dd>If you want a <i>.h2song</i> XML file to show up in the Sound Library, you have to store it in here.</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>$HOME</b>/.hydrogen/hydrogen.conf</dt> 
<dd>XML file containing all configurations for Hydrogen.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/emptySong.h2song</dt> 
<dd>Whenever you create a new song, it will be derived from this template.</dd> 
<dt><b>$HOME</b>/.hydrogen/data/themes/</dt> 
<dd>You can change colors, fonts, and many more in Hydrogen. These custom settings can be stored as <i>.h2theme</i> XML files in here by exporting the current theme in the Preferences dialog.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>LADSPA_PATH</b></p>
<p>Path to <b>LADSPA</b> plugins.</p> <h2>BUGS &amp; FEATURES REQUEST</h2>
<p>If you find any bug or if you would like to propose a new feature, please report it to https://github.com/hydrogen-music/hydrogen/issues</p> <h2>AUTHORS</h2>
<p>The hydrogen development team. See complete list at Hydrogen's &quot;About&quot; Dialog. You can contact them at &lt;hydrogen-devel@lists.sourceforge.net&gt;.</p>
<dl> 
<dt>Subscription to the mailing list can be done here :</dt> 
<dd>http://lists.sourceforge.net/lists/listinfo/hydrogen-devel .</dd>
</dl> <h2>SEE ALSO</h2>
<p>A CLI tool for exporting songs and batch processing drumkits</p>
<p><b>h2cli</b>(1)</p>
<p>A player Hydrogen-based songs on the command line</p>
<p><b>h2player</b>(1)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 2002-2008 Alessandro Cominu <br/> <b>Copyright (C)</b> 2008-2025 The hydrogen development team</p>
<p><b>Hydrogen</b> is free software; you can redistribute it and/or modify it under the terms of the GPL version 2 or later.</p>
