---
title: "crispy-heretic(6)"
name: "crispy-heretic"
section: "6"
letter: "c"
url: "/docs/linux/man/6-crispy-heretic/"
description: "crispy-heretic – historically compatible Heretic engine"
---

<p>crispy-heretic – historically compatible Heretic engine</p> <h2>SYNOPSIS</h2>
<pre><code>crispy-heretic [options]</code></pre><h2>DESCRIPTION</h2>
<p>Crispy Heretic is a port of Raven Software's 1994 game <i>Heretic</i> that aims to behave as similar to the original DOS version of Heretic as possible.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-config </b><i>file</i></dt> 
<dd>Load main configuration from the specified file, instead of the default.</dd> 
<dt><b>-extraconfig </b><i>file</i></dt> 
<dd>Load additional configuration from the specified file, instead of the default.</dd> 
<dt><b>-file </b><i>file </i>...</dt> 
<dd>Load the specified PWAD files. Each succeeding argument is treated as a PWAD file name until one starts with a dash or the argument list is exhausted.</dd> 
<dt><b>-iwad </b><i>file</i></dt> 
<dd>Specify an IWAD file to use.</dd> 
<dt><b>-nomusic</b></dt> 
<dd>Disable music.</dd> 
<dt><b>-nomusicpacks</b></dt> 
<dd>Disable substitution music packs.</dd> 
<dt><b>-nosfx</b></dt> 
<dd>Disable sound effects.</dd> 
<dt><b>-nosound</b></dt> 
<dd>Disable all sound output.</dd> 
<dt><b>-ravpic</b></dt> 
<dd>Take screenshots when F1 is pressed.</dd> 
<dt><b>-response </b><i>file</i></dt> 
<dd>Load extra command-line arguments from the given response file. Arguments read from the file are inserted into the command line, replacing this argument. A response file can also be loaded using the abbreviated syntax '@file.rsp'.</dd> 
<dt><b>-savedir </b><i>directory</i></dt> 
<dd>Specify a path from which to load and save games. If the directory does not exist then it will automatically be created.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program version and exit.</dd>
</dl> <h2>GAME START OPTIONS</h2>
<dl> 
<dt><b>-autohealth</b></dt> 
<dd>Automatic use of Quartz flasks and Mystic urns.</dd> 
<dt><b>-coop_spawns</b></dt> 
<dd>Start single player game with items spawns as in cooperative netgame.</dd> 
<dt><b>-episode </b><i>n</i></dt> 
<dd>Start playing episode n (1-4).</dd> 
<dt><b>-fast</b></dt> 
<dd>Fast monsters. This option is not allowed when recording a demo, playing back a demo or when starting a network game.</dd> 
<dt><b>-keysloc</b></dt> 
<dd>Show the location of keys on the automap.</dd> 
<dt><b>-loadgame </b><i>s</i></dt> 
<dd>Load the game in savegame slot s.</dd> 
<dt><b>-moreammo</b></dt> 
<dd>Ammo pickups give 50% more ammo. This option is not allowed when recording a demo, playing back a demo or when starting a network game.</dd> 
<dt><b>-nomonsters</b></dt> 
<dd>Disable monsters.</dd> 
<dt><b>-respawn</b></dt> 
<dd>Monsters respawn after being killed.</dd> 
<dt><b>-skill </b><i>skill</i></dt> 
<dd>Set the game skill, 1-5 (1: easiest, 5: hardest). A skill of 0 disables all monsters.</dd> 
<dt><b>-wandstart</b></dt> 
<dd>Automatic wand start when advancing from one level to the next. At the beginning of each level, the player's health is reset to 100, their armor to 0 and their inventory is reduced to the following: wand, staff and 50 ammo for the wand. This option is not allowed when recording a demo, playing back a demo or when starting a network game.</dd> 
<dt><b>-warp </b><i>x y</i></dt> 
<dd>Start a game immediately, warping to level ExMy.</dd>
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
<dt><b>-autojoin</b></dt> 
<dd>Automatically search the local LAN for a multiplayer server and join it.</dd> 
<dt><b>-connect </b><i>address</i></dt> 
<dd>Connect to a multiplayer server running on the given address.</dd> 
<dt><b>-deathmatch</b></dt> 
<dd>Start a deathmatch game.</dd> 
<dt><b>-dup </b><i>n</i></dt> 
<dd>Reduce the resolution of the game by a factor of n, reducing the amount of network bandwidth needed.</dd> 
<dt><b>-extratics </b><i>n</i></dt> 
<dd>Send n extra tics in every packet as insurance against dropped packets.</dd> 
<dt><b>-nodes </b><i>n</i></dt> 
<dd>Autostart the netgame when n nodes (clients) have joined the server.</dd> 
<dt><b>-oldsync</b></dt> 
<dd>Use original network client sync code rather than the improved sync code.</dd> 
<dt><b>-port </b><i>n</i></dt> 
<dd>Use the specified UDP port for communications, instead of the default (2342).</dd> 
<dt><b>-privateserver</b></dt> 
<dd>When running a server, don't register with the global master server. Implies -server.</dd> 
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
<dt><b>-hhever </b><i>version</i></dt> 
<dd>Select the Heretic version number that was used to generate the HHE patch to be loaded. Patches for each of the Vanilla Heretic versions (1.0, 1.2, 1.3) can be loaded, but the correct version number must be specified.</dd> 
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
<dt><b>-longtics</b></dt> 
<dd>Record or playback a demo with high resolution turning.</dd> 
<dt><b>-maxdemo </b><i>size</i></dt> 
<dd>Specify the demo buffer size (KiB)</dd> 
<dt><b>-nodemoextend</b></dt> 
<dd>Record or playback a demo, automatically quitting after either level exit or player respawn.</dd> 
<dt><b>-noshortticfix</b></dt> 
<dd>Don't smooth out low resolution turning when recording a demo.</dd> 
<dt><b>-playdemo </b><i>demo</i></dt> 
<dd>Play back the demo named demo.lmp.</dd> 
<dt><b>-record </b><i>x</i></dt> 
<dd>Record a demo named x.lmp.</dd> 
<dt><b>-recordfrom </b><i>save-num demo-name</i></dt> 
<dd>Load a game from the given savegame slot and record a demo from it. Equivalent to -loadgame &lt;save-num&gt; -record &lt;demo-name&gt;.</dd> 
<dt><b>-strictdemos</b></dt> 
<dd>When recording or playing back demos, disable any extensions of the vanilla demo format - record demos as vanilla would do, and play back demos as vanilla would do.</dd> 
<dt><b>-timedemo </b><i>demo</i></dt> 
<dd>Play back the demo named demo.lmp, determining the framerate of the screen.</dd>
</dl> <h2>COMPATIBILITY</h2>
<dl> 
<dt><b>-setmem </b><i>version</i></dt> 
<dd>Specify DOS version to emulate for NULL pointer dereference emulation. Supported versions are: dos622, dos71, dosbox. The default is to emulate DOS 7.1 (Windows 98).</dd>
</dl> <h2>OBSCURE AND LESS-USED OPTIONS</h2>
<dl> 
<dt><b>-cdrom</b></dt> 
<dd>[windows only] Save configuration data and savegames in c:\heretic.cd, allowing play from CD.</dd> 
<dt><b>-dumpsubstconfig </b><i>file</i></dt> 
<dd>Read all MIDI files from loaded WAD files, dump an example substitution music config file to the specified file, and quit.</dd> 
<dt><b>-mb </b><i>mb</i></dt> 
<dd>Specify the heap size, in MiB.</dd> 
<dt><b>-mmap</b></dt> 
<dd>Use the OS's virtual memory subsystem to map WAD files directly into memory.</dd> 
<dt><b>-noartiskip</b></dt> 
<dd>Allow artifacts to be used when the run key is held down.</dd> 
<dt><b>-nogui</b></dt> 
<dd>If specified, don't show a GUI window for error messages when the game exits with an error.</dd>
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
<p>This section describes environment variables that control Crispy Heretic's behavior.</p>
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
<dt><i>$HOME/.local/share/crispy-doom/heretic.cfg</i></dt> 
<dd>The main configuration file for Crispy Heretic. See <b>heretic.cfg</b>(5).</dd> 
<dt><i>$HOME/.local/share/crispy-doom/crispy-heretic.cfg</i></dt> 
<dd>Extra configuration values that are specific to Crispy Heretic and not present in Vanilla Heretic. See <b>crispy-heretic.cfg</b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crispy-doom</b>(6), <b>crispy-hexen</b>(6), <b>crispy-server</b>(6), <b>crispy-setup</b>(6)</p> <h2>AUTHOR</h2>
<p>Chocolate Heretic is part of the Chocolate Doom project, written and maintained by Simon Howard. It is based on the Heretic source code, released by Raven Software.</p> <h2>COPYRIGHT</h2>
<p>Copyright © id Software Inc. Copyright © Raven Software Inc. Copyright © 2005-2013 Simon Howard.</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
