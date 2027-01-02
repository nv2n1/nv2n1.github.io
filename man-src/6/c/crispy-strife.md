---
title: "crispy-strife(6)"
name: "crispy-strife"
section: "6"
letter: "c"
url: "/docs/linux/man/6-crispy-strife/"
description: "crispy-strife – historically compatible Strife engine"
---

<p>crispy-strife – historically compatible Strife engine</p> <h2>SYNOPSIS</h2>
<pre><code>crispy-strife [options]</code></pre><h2>DESCRIPTION</h2>
<p>Crispy Strife is an accurate and complete recreation of Rogue Entertainment's <i>Strife: Quest for the Sigil</i>. It was created through more than two years of reverse engineering effort with the blessings of the original programmers of the game; see section “HISTORY” below.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-config </b><i>file</i></dt> 
<dd>Load main configuration from the specified file, instead of the default.</dd> 
<dt><b>-devparm</b></dt> 
<dd>Developer mode. Implies -nograph.</dd> 
<dt><b>-extraconfig </b><i>file</i></dt> 
<dd>Load additional configuration from the specified file, instead of the default.</dd> 
<dt><b>-file </b><i>file </i>...</dt> 
<dd>Load the specified PWAD files. Each succeeding argument is treated as a PWAD file name until one starts with a dash or the argument list is exhausted.</dd> 
<dt><b>-iwad </b><i>file</i></dt> 
<dd>Specify an IWAD file to use.</dd> 
<dt><b>-nograph</b></dt> 
<dd>Disable graphical introduction sequence</dd> 
<dt><b>-nomusic</b></dt> 
<dd>Disable music.</dd> 
<dt><b>-nomusicpacks</b></dt> 
<dd>Disable substitution music packs.</dd> 
<dt><b>-nosfx</b></dt> 
<dd>Disable sound effects.</dd> 
<dt><b>-nosound</b></dt> 
<dd>Disable all sound output.</dd> 
<dt><b>-novoice</b></dt> 
<dd>Disable voice dialog and show dialog as text instead, even if voices.wad can be found.</dd> 
<dt><b>-response </b><i>file</i></dt> 
<dd>Load extra command-line arguments from the given response file. Arguments read from the file are inserted into the command line, replacing this argument. A response file can also be loaded using the abbreviated syntax '@file.rsp'.</dd> 
<dt><b>-savedir </b><i>directory</i></dt> 
<dd>Specify a path from which to load and save games. If the directory does not exist then it will automatically be created.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program version and exit.</dd>
</dl> <h2>GAME START OPTIONS</h2>
<dl> 
<dt><b>-doubleammo</b></dt> 
<dd>Double ammo pickup rate. This option is not allowed when recording a demo, playing back a demo or when starting a network game.</dd> 
<dt><b>-fast</b></dt> 
<dd>Monsters move faster.</dd> 
<dt><b>-loadgame </b><i>s</i></dt> 
<dd>Load the game in slot s.</dd> 
<dt><b>-nomonsters</b></dt> 
<dd>Disable monsters.</dd> 
<dt><b>-random</b></dt> 
<dd>Items respawn at random locations</dd> 
<dt><b>-respawn</b></dt> 
<dd>Respawn monsters after they are killed.</dd> 
<dt><b>-skill </b><i>skill</i></dt> 
<dd>Set the game skill, 1-5 (1: easiest, 5: hardest). A skill of 0 disables all monsters.</dd> 
<dt><b>-turbo </b><i>x</i></dt> 
<dd>Turbo mode. The player's speed is multiplied by x%. If unspecified, x defaults to 200. Values are rounded up to 10 and down to 400.</dd> 
<dt><b>-warp </b><i>x</i></dt> 
<dd>Start a game immediately, warping to level x.</dd>
</dl> <h2>DISPLAY OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Don't scale up the screen. Implies -window.</dd> 
<dt><b>-2</b></dt> 
<dd>Double up the screen to 2x its normal size. Implies -window.</dd> 
<dt><b>-3</b></dt> 
<dd>Double up the screen to 3x its normal size. Implies -window.</dd> 
<dt><b>-display </b><i>x</i></dt> 
<dd>Specify the display number on which to show the screen.</dd> 
<dt><b>-fullscreen</b></dt> 
<dd>Run in fullscreen mode.</dd> 
<dt><b>-geometry </b><i>W</i><b>x</b><i>H</i></dt> 
<dd>Specify the dimensions of the window. Implies -window.</dd> 
<dt><b>-height </b><i>H</i></dt> 
<dd>Specify the screen height, in pixels. Implies -window.</dd> 
<dt><b>-noblit</b></dt> 
<dd>Disable blitting the screen.</dd> 
<dt><b>-nodraw</b></dt> 
<dd>Disable rendering the screen entirely.</dd> 
<dt><b>-nograbmouse</b></dt> 
<dd>Don't grab the mouse when running in windowed mode.</dd> 
<dt><b>-nomouse</b></dt> 
<dd>Disable the mouse.</dd> 
<dt><b>-width </b><i>W</i></dt> 
<dd>Specify the screen width, in pixels. Implies -window.</dd> 
<dt><b>-window</b></dt> 
<dd>Run in a window.</dd>
</dl> <h2>NETWORKING OPTIONS</h2>
<dl> 
<dt><b>-altdeath</b></dt> 
<dd>Start a deathmatch game. Weapons do not stay in place and all items respawn after 30 seconds.</dd> 
<dt><b>-autojoin</b></dt> 
<dd>Automatically search the local LAN for a multiplayer server and join it.</dd> 
<dt><b>-avg</b></dt> 
<dd>Austin Virtual Gaming: end levels after 20 minutes.</dd> 
<dt><b>-connect </b><i>address</i></dt> 
<dd>Connect to a multiplayer server running on the given address.</dd> 
<dt><b>-dedicated</b></dt> 
<dd>Start a dedicated server, routing packets but not participating in the game itself.</dd> 
<dt><b>-dup </b><i>n</i></dt> 
<dd>Reduce the resolution of the game by a factor of n, reducing the amount of network bandwidth needed.</dd> 
<dt><b>-extratics </b><i>n</i></dt> 
<dd>Send n extra tics in every packet as insurance against dropped packets.</dd> 
<dt><b>-left</b></dt> 
<dd>Run as the left screen in three screen mode.</dd> 
<dt><b>-localsearch</b></dt> 
<dd>Search the local LAN for running servers.</dd> 
<dt><b>-nodes </b><i>n</i></dt> 
<dd>Autostart the netgame when n nodes (clients) have joined the server.</dd> 
<dt><b>-oldsync</b></dt> 
<dd>Use original network client sync code rather than the improved sync code.</dd> 
<dt><b>-port </b><i>n</i></dt> 
<dd>Use the specified UDP port for communications, instead of the default (2342).</dd> 
<dt><b>-privateserver</b></dt> 
<dd>When running a server, don't register with the global master server. Implies -server.</dd> 
<dt><b>-query </b><i>address</i></dt> 
<dd>Query the status of the server running on the given IP address.</dd> 
<dt><b>-right</b></dt> 
<dd>Run as the right screen in three screen mode.</dd> 
<dt><b>-search</b></dt> 
<dd>Query the Internet master server for a global list of active servers.</dd> 
<dt><b>-server</b></dt> 
<dd>Start a multiplayer server, listening for connections.</dd> 
<dt><b>-servername </b><i>name</i></dt> 
<dd>When starting a network server, specify a name for the server.</dd> 
<dt><b>-solo-net</b></dt> 
<dd>Start the game playing as though in a netgame with a single player. This can also be used to play back single player netgame demos.</dd> 
<dt><b>-timer </b><i>n</i></dt> 
<dd>For multiplayer games: exit each level after n minutes.</dd>
</dl> <h2>DEHACKED AND WAD MERGING</h2>
<dl> 
<dt><b>-aa </b><i>file </i>...</dt> 
<dd>Equivalent to &quot;-af &lt;files&gt; -as &lt;files&gt;&quot;.</dd> 
<dt><b>-af </b><i>file </i>...</dt> 
<dd>Simulates the behavior of NWT's -af option, merging flats into the main IWAD directory. Multiple files may be specified.</dd> 
<dt><b>-as </b><i>file </i>...</dt> 
<dd>Simulates the behavior of NWT's -as option, merging sprites into the main IWAD directory. Multiple files may be specified.</dd> 
<dt><b>-deh </b><i>file </i>...</dt> 
<dd>Load the given dehacked patch(es)</dd> 
<dt><b>-merge </b><i>file </i>...</dt> 
<dd>Simulates the behavior of deutex's -merge option, merging a PWAD into the main IWAD. Multiple files may be specified.</dd> 
<dt><b>-noautoload</b></dt> 
<dd>Disable auto-loading of .wad files.</dd> 
<dt><b>-nocheats</b></dt> 
<dd>Ignore cheats in dehacked files.</dd> 
<dt><b>-nwtmerge </b><i>file </i>...</dt> 
<dd>Simulates the behavior of NWT's -merge option. Multiple files may be specified.</dd>
</dl> <h2>DEMO OPTIONS</h2>
<dl> 
<dt><b>-maxdemo </b><i>size</i></dt> 
<dd>Specify the demo buffer size (KiB)</dd> 
<dt><b>-playdemo </b><i>demo</i></dt> 
<dd>Play back the demo named demo.lmp.</dd> 
<dt><b>-record </b><i>x</i></dt> 
<dd>Record a demo named x.lmp.</dd> 
<dt><b>-solo-net</b></dt> 
<dd>Play back a demo recorded in a netgame with a single player.</dd> 
<dt><b>-strictdemos</b></dt> 
<dd>When recording or playing back demos, disable any extensions of the vanilla demo format - record demos as vanilla would do, and play back demos as vanilla would do.</dd> 
<dt><b>-timedemo </b><i>demo</i></dt> 
<dd>Play back the demo named demo.lmp, determining the framerate of the screen.</dd>
</dl> <h2>COMPATIBILITY</h2>
<dl> 
<dt><b>-donut </b><i>x y</i></dt> 
<dd>Use the specified magic values when emulating behavior caused by memory overruns from improperly constructed donuts. In Vanilla Strife this can differ depending on the operating system. The default (if this option is not specified) is to emulate the behavior when running under Windows 98.</dd> 
<dt><b>-gameversion </b><i>version</i></dt> 
<dd>Emulate a specific version of Strife. Valid values are &quot;1.2&quot; and &quot;1.31&quot;.</dd> 
<dt><b>-setmem </b><i>version</i></dt> 
<dd>Specify DOS version to emulate for NULL pointer dereference emulation. Supported versions are: dos622, dos71, dosbox. The default is to emulate DOS 7.1 (Windows 98).</dd> 
<dt><b>-spechit </b><i>n</i></dt> 
<dd>Use the specified magic value when emulating spechit overruns.</dd>
</dl> <h2>OBSCURE AND LESS-USED OPTIONS</h2>
<dl> 
<dt><b>-cdrom</b></dt> 
<dd>[windows only] Save configuration data and savegames in c:\strife.cd, allowing play from CD.</dd> 
<dt><b>-dumpsubstconfig </b><i>file</i></dt> 
<dd>Read all MIDI files from loaded WAD files, dump an example substitution music config file to the specified file, and quit.</dd> 
<dt><b>-flip</b></dt> 
<dd>Flip player gun sprites.</dd> 
<dt><b>-mb </b><i>mb</i></dt> 
<dd>Specify the heap size, in MiB.</dd> 
<dt><b>-mmap</b></dt> 
<dd>Use the OS's virtual memory subsystem to map WAD files directly into memory.</dd> 
<dt><b>-nogui</b></dt> 
<dd>If specified, don't show a GUI window for error messages when the game exits with an error.</dd> 
<dt><b>-work</b></dt> 
<dd>Set Rogue playtesting mode (god mode; no cliping mode toggled by backspace).</dd>
</dl> <h2>IWAD SEARCH PATHS</h2>
<p>To play, an IWAD file is needed. This is a large file containing all of the levels, graphics, sound effects, music and other material that make up the game. IWAD files are named according to the game; the standard names are:</p>
<dl> 
<dt><i>doom.wad</i>, <i>doom1.wad</i>, <i>doom2.wad</i>, <i>tnt.wad</i>, <i>plutonia.wad</i></dt> 
<dd>Doom, Doom II, Final Doom</dd> 
<dt><i>heretic.wad</i>, <i>hexen.wad</i>, <i>strife.wad</i></dt> 
<dd>Heretic, Hexen and Strife (commercial Doom engine games).</dd> 
<dt><i>hacx.wad</i>, <i>chex.wad</i></dt> 
<dd>Hacx and Chex Quest - more obscure games based on the Doom engine.</dd> 
<dt><i>freedm.wad</i>, <i>freedoom1.wad</i>, <i>freedoom2.wad</i></dt> 
<dd>The Freedoom open content IWAD files.</dd>
</dl>
<p>The following directory paths are searched in order to find an IWAD:</p>
<dl> 
<dt>Current working directory</dt> 
<dd>Any IWAD files found in the current working directory will be used in preference to IWADs found in any other directories.</dd> 
<dt><i>DOOMWADDIR</i></dt> 
<dd>This environment variable can be set to contain a path to a single directory in which to look for IWAD files. This environment variable is supported by most Doom source ports.</dd> 
<dt><i>DOOMWADPATH</i></dt> 
<dd>This environment variable, if set, can contain a colon-separated list of directories in which to look for IWAD files, or alternatively full paths to specific IWAD files.</dd> 
<dt><i>$HOME/.local/share/games/doom</i></dt> 
<dd>Writeable directory in the user's home directory. The path can be overridden using the <i>XDG_DATA_HOME</i> environment variable (see the XDG Base Directory Specification).</dd> 
<dt><i>/usr/local/share/doom</i></dt> 
 
<dt><i>/usr/local/share/games/doom</i></dt> 
 
<dt><i>/usr/share/doom</i></dt> 
 
<dt><i>/usr/share/games/doom</i></dt> 
<dd>System-wide locations that can be accessed by all users. The path <i>/usr/share/games/doom</i> is a standard path that is supported by most Doom source ports. These paths can be overridden using the <i>XDG_DATA_DIRS</i> environment variable (see the XDG Base Directory Specification).</dd>
</dl>
<p>The above can be overridden on a one-time basis by using the <b>-iwad</b> command line parameter to provide the path to an IWAD file to use.This parameter can also be used to specify the name of a particular IWAD to use from one of the above paths. For example, “<b>-iwad doom.wad</b>” will search the above paths for the file <i>doom.wad</i> to use.</p> <h2>ENVIRONMENT</h2>
<p>This section describes environment variables that control Crispy Strife's behavior.</p>
<dl> 
<dt><i>DOOMWADDIR</i></dt> 
 
<dt><i>DOOMWADPATH</i></dt> 
<dd>See section “IWAD SEARCH PATHS” above.</dd> 
<dt><i>PCSOUND_DRIVER</i></dt> 
<dd>When running in PC speaker sound effect mode, this environment variable specifies a PC speaker driver to use for sound effect playback. Valid options are “<b>Linux</b>” for the Linux console mode driver, “<b>BSD</b>” for the NetBSD/OpenBSD PC speaker driver, and “<b>SDL</b>” for SDL-based emulated PC speaker playback (using the digital output).</dd> 
<dt><i>OPL_DRIVER</i></dt> 
<dd>When using OPL MIDI playback, this environment variable specifies an OPL backend driver to use. Valid options are “<b>SDL</b>” for an SDL-based software emulated OPL chip, “<b>Linux</b>” for the Linux hardware OPL driver, and “<b>OpenBSD</b>” for the OpenBSD/NetBSD hardware OPL driver.</dd>
<dd>Generally speaking, a real hardware OPL chip sounds better than software emulation; however, modern machines do not often include one. If present, it may still require extra work to set up and elevated security privileges to access.</dd></dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.local/share/crispy-doom/strife.cfg</i></dt> 
<dd>The main configuration file for Crispy Strife. See <b>strife.cfg</b>(5).</dd> 
<dt><i>$HOME/.local/share/crispy-doom/crispy-strife.cfg</i></dt> 
<dd>Extra configuration values that are specific to Crispy Strife and not present in Vanilla Strife. See <b>crispy-strife.cfg</b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crispy-doom</b>(6), <b>crispy-server</b>(6), <b>crispy-setup</b>(6)</p> <h2>HISTORY</h2>
<p>The source code for Strife was lost, which means, unlike the code for all the other commercial games using the Doom engine, it cannot be released. The only access we have to the code is the binary executable file. Reverse engineering tools were employed to disassemble and decompile the executables, which were cross-referenced against the Linux Doom and DOS Heretic sources and painstakingly combed over multiple times, instruction by instruction, to ensure that the resulting Chocolate-Doom-based executable is as close as possible to the original.</p> <h2>LEGALITY</h2>
<p>Reverse engineering is a protected activity so long as the original code is not used directly in the product. Due to the vast amount of information lost through the process of compilation, and the need to refactor large portions of code in order to eliminate non-portable idioms or to adapt them properly to Chocolate Doom's framework, the resulting code behaves the same, but is not the <i>same</i> code.</p>
<p>In addition, James Monroe and John Carmack have both stated that they have no objections to the project. Because they are the original authors of the code, and neither Rogue nor their publisher, Velocity, Inc., exist any longer as legal entities, this is effectively legal permission.</p> <h2>BUGS</h2>
<p>Crispy Strife is almost, but not entirely perfect, in recreating the behavior of Vanilla Strife. Help us by reporting any discrepancies you might notice between this executable and the vanilla DOS program.</p>
<p>However, do <i>not</i> report any glitch that you can replicate in the vanilla EXE as a bug. The point of Crispy Strife, like Chocolate Doom before it, is to be as bug-compatible with the original game as possible. Also be aware that some glitches are impossible to compatibly recreate, and wherever this is the case, Crispy Strife has erred on the side of not crashing the program, for example by initializing pointers to <i>NULL</i> rather than using them without setting a value first.</p> <h2>AUTHORS</h2>
<p>Chocolate Strife is part of the Chocolate Doom project. It was reverse engineered from the DOS versions of Strife by James Haley and Samuel Villarreal. Chocolate Doom was written and maintained by Simon Howard, and is based on the LinuxDoom source code released by Id Software.</p> <h2>COPYRIGHT</h2>
<p>Copyright © id Software Inc. Copyright © 2005-2013 Simon Howard, James Haley, Samuel Villarreal.</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
