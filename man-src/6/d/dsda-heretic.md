---
title: "dsda-heretic(6)"
name: "dsda-heretic"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dsda-heretic/"
description: "dsda-doom – DSDA-Doom, a version of Doom for Unix, Linux and Windows systems"
---

<p>dsda-doom – DSDA-Doom, a version of Doom for Unix, Linux and Windows systems</p> <h2>SYNOPSIS</h2>
<pre><code>dsda-doom [options] [values|files]</code></pre><h2>DESCRIPTION</h2>
<p><b>PrBoom</b> is a version of the first-person shooter game Doom, originally released by iD software in 1993. It is based on Boom, a version of Doom adapted by TeamTNT (http://www.teamtnt.com/) for Dos. PrBoom uses the SDL library, meaning it can run on a variety of different systems, including Windows and Unix/X11.</p>
<p><b>PrBoom+</b> is a Doom source port developed from the original PrBoom project. It adds uncapped framerate, variable gamespeed, re-record, walkcam, chasecam, full mouselook, FOV and other features without loss of compatibility with original Doom. <b>DSDA-Doom</b> is a fork of PrBoom+ with extra tooling for demo recording and playback, with a focus on speedrunning.</p> <h2>GAME OPTIONS</h2>
<dl> 
<dt><b>-complevel </b><i>lvl</i></dt> 
<dd>This sets the compatibility mode that DSDA-Doom runs in. If you need to change this, see <b>README.compat</b>.</dd> 
<dt><b>-loadgame</b> { <i>0,1,2,3,4,5,6,7</i> }</dt> 
<dd>Instructs DSDA-Doom to load the specified saved game immediately.</dd> 
<dt><b>-warp</b> { <i>map</i> | <i>epis</i> <i>level</i> }</dt> 
<dd>Tells DSDA-Doom to begin a new game immediately. For Doom 1 or The Ultimate Doom, you must specify the <i>epis</i>ode and <i>level</i> number to begin at (<i>epis</i> is <b>1</b> for Knee-Deep in the Dead, <b>2</b> for Shores of Hell, <b>3</b> for Inferno, <b>4</b> for Thy flesh Consumed; <i>level</i> is between <b>1</b> and <b>9</b>). For Doom 2 or Final Doom, you must specify the <i>map</i> to begin at, which is between <b>1</b> and <b>32</b> (<b>30</b> for German Doom 2).</dd> 
<dt><b>-skill </b><i>n</i></dt> 
<dd>Tells DSDA-Doom to begin the game at skill level <i>n</i> (<b>1</b> for I'm Too Young To Die; <b>2</b> for Hey, Not Too Rough; <b>3</b> for Hurt Me Plenty; <b>4</b> for Ultra-Violent; <b>5</b> for Nightmare!).</dd> 
<dt><b>-respawn</b></dt> 
<dd>Tells DSDA-Doom that monsters that die should respawn (come back to life) after a while. Not for the inexperienced.</dd> 
<dt><b>-fast</b></dt> 
<dd>Tells DSDA-Doom to make all the monsters move and react faster. Not for the inexperienced.</dd> 
<dt><b>-nomonsters</b></dt> 
<dd>Tells DSDA-Doom to include no monsters in the game.</dd> 
<dt><b>-nocheats</b></dt> 
<dd>Disable applying cheats from dehacked files.</dd>
</dl> <h2>WAD OPTIONS</h2>
<dl> 
<dt><b>-iwad </b><i>iwadname</i></dt> 
<dd>Specifies the location of the IWAD file, typically doom.wad or doom2.wad (or doom2f.wad). This tells DSDA-Doom where the main .wad file that came with the version of Doom that you own is.</dd> 
<dt><b>-file </b><i>wad1 ...</i></dt> 
<dd>Specifies a list of PWAD files to load in addition to the IWAD file. PWAD files modify the existing Doom game, by adding levels or new sounds or graphics. PWAD files are widely available for download; try http://www.doomworld.com/idgames/ for starters.</dd> 
<dt><b>-deh </b><i>deh_file</i></dt> 
<dd>Tells DSDA-Doom to load the dehacked patch <i>deh_file</i>.</dd>
</dl> <h2>DEMO (LMP) OPTIONS</h2>
<dl> 
<dt><b>-record </b><i>demofile</i></dt> 
<dd>Instructs DSDA-Doom to begin recording a demo, to be stored in <i>demofile.lmp</i>. You should specify <b>game options</b> to specify which level and skill to record at.</dd> 
<dt><b>-playdemo </b><i>demofile</i></dt> 
<dd>Play the recorded demo <i>demofile.lmp</i>.</dd> 
<dt><b>-timedemo </b><i>demofile</i></dt> 
<dd>Play the recorded demo <i>demofile.lmp</i>, reporting information about the length of the demo (in gametics) afterwards.</dd> 
<dt><b>-viddump </b><i>filename</i></dt> 
<dd>Record a movie file, it requires external command-line encoding tools, oggenc2 (ogg vorbis audio encoder), x264 (h264 video encoder) and mkvmerge (mkv muxer). It is meant to be used with -timedemo, e.g. &quot;dsda-doom -timedemo anydemo.lmp -viddump filename.mkv&quot;.</dd> 
<dt><b>-fastdemo </b><i>demofile</i></dt> 
<dd>Play the recorded demo <i>demofile.lmp</i> as fast as possible. Useful for benchmarking DSDA-Doom, as compared to other versions of Doom.</dd> 
<dt><b>-ffmap </b><i>num</i></dt> 
<dd>Fast forward the demo (play at max speed) until reaching map <i>num</i> (note that this takes just a number, not a map name, so so <b>-ffmap 7</b> to go fast until MAP07 or ExM7).</dd> 
<dt><b>-warp </b><i>x</i></dt> 
<dd>Warps directly to the start of map x of a recording without rendering any of the play up to that point. Pressing Use (&lt;Space&gt; by default) during skipping shows the current frame.</dd> 
<dt><b>-avidemo </b><i>fileprefix</i></dt> 
<dd>Grabbing of the screenshots to frmXXXX.tga.</dd> 
<dt><b>-skipsec </b><i>x</i></dt> 
<dd>Skip X secs during viewing of the demo.</dd> 
<dt><b>-warp </b><i>x</i><b> -skipsec </b><i>y</i></dt> 
<dd>Will skip y seconds on level x.</dd> 
<dt><b>-recordfromto </b><i>n.lmp m</i></dt> 
<dd>Play back the demo n.lmp, allowing the user to take over the controls at a point of his choosing, and save the resulting demo as m.lmp.</dd> 
<dt><b>-levelstat</b></dt> 
<dd>Outputs a text-file called levelstat.txt containing level-by-level information on times, kills, items and secrets.</dd> 
<dt><b>-spechit </b><i>xxx</i></dt> 
<dd>Provides a spechits magic number, overriding the program's default value.</dd> 
<dt><b>-nomonsters</b></dt> 
<dd>For playback of -nomonsters demos recorded with Doom.exe 1.2.</dd> 
<dt><b>-respawn</b></dt> 
<dd>For playback of -respawn demos recorded with Doom.exe 1.2.</dd> 
<dt><b>-auto</b></dt> 
<dd>Enables the autoloading of wads according to the lmp file-name. See below for information.</dd>
</dl> <h3>DEMOS OLD VERSIONS COMPATIBILITY PARAMETERS</h3>
<dl> 
<dt><b>-emulate </b><i>prboom_ver</i></dt> 
<dd>For viewing old desynching PrBoom demos with all recording bugs from a particular version emulated. For example, &quot;-emulate 2.2.6&quot; would be used to play back a desynching demo recorded with PrBoom 2.2.6. This would be instead of using the various command-line options for each recording bug (see below) from that version.</dd> 
<dt><b>-force_monster_avoid_hazards</b></dt> 
<dd>For viewing old desynching doom-compatible PrBoom demos recorded with &quot;monster_avoid_hazards 1&quot; in config.</dd> 
<dt><b>-force_remove_slime_trails</b></dt> 
<dd>For viewing old desynching doom-compatible demos recorded with old versions of PrBoom (&lt; 2.4.6) or PrBoom+ (&lt; 2.4.6.1) that are affected by the &quot;remove slime trails&quot; incompatibility.</dd> 
<dt><b>-reject_pad_with_ff</b></dt> 
<dd>For viewing old desynching doom-compatible demos recorded with old versions of PrBoom (including 2.2.5 and 2.2.6) that padded a short REJECT with ones instead of zeroes.</dd> 
<dt><b>-force_truncated_sector_specials</b></dt> 
<dd>For emulation of old buggy behaviour whereby Boom's generalized effects could work instead of failing in a compatibility mode in the case of a bad action number.</dd> 
<dt><b>-force_no_dropoff</b></dt> 
<dd>For emulation of MBF_compatibility behaviour in PrBoom 2.2.2 - 2.4.7, whereby things did not drop off ledges when they would have done in MBF.</dd> 
<dt><b>-force_prboom_friction</b></dt> 
<dd>For emulation of old buggy behaviour whereby Boom's friction and bobbing code were not faithfully replicated.</dd> 
<dt><b>-force_force_boom_brainawake</b></dt> 
<dd>For emulation of Boom's behaviour with respect to the Monster Spawner, which differed slightly from that of &quot;vanilla&quot; Doom.</dd> 
<dt><b>-force_lxdoom_demo_compatibility</b></dt> 
<dd>For emulation of all bugs in demo compatibility mode in lxdoom.</dd> 
<dt><b>-boom_deh_parser</b></dt> 
<dd>Forces the Boom DEH parser.</dd> 
<dt><b>-setmem </b><i>system</i></dt> 
<dd>The desynch in fez1-924.lmp @ fez1.wad is gone, but you still need to add &quot;-setmem dosbox&quot; or &quot;-setmem dos71&quot; command line parameter, because the default &quot;dos622&quot; memory layout causes a desynch.</dd> 
<dt><b>-deathmatch</b></dt> 
<dd>No longer used. Tells DSDA-Doom to begin a deathmatch game, but this is overridden by the server's settings. Only works for single play (!).</dd> 
<dt><b>-altdeath</b></dt> 
<dd>Similar to <b>-deathmatch</b>, but implies a different set of rules for the deathmatch game. No longer used (specified by the server).</dd> 
<dt><b>-timer </b><i>mins</i></dt> 
<dd>No longer used. Specifies that levels will end after <i>mins</i> minutes of play if the level is still being played, but is overridden by the server in a netgame. Not really useful for single play.</dd> 
<dt><b>-avg</b></dt> 
<dd>Equivalent to <b>-timer 20</b>.</dd> 
<dt><b>-solo-net</b></dt> 
<dd>Used to run a single-player network game, without a network game server. This enables network game items &amp; options for an otherwise single-player game; some demos are recorded like this.</dd>
</dl> <h2>VIDEO OPTIONS</h2>
<dl> 
<dt><b>-width </b><i>w</i></dt> 
<dd>Specifies the width of the DSDA-Doom window, in pixels. Default is <b>320</b>, the width must be greater than 320.</dd> 
<dt><b>-height </b><i>h</i></dt> 
<dd>Specifies the height of the DSDA-Doom window, in pixels. Default is <b>200</b>, the height must be greater than 200.</dd> 
<dt><b>-viewangle </b><i>n</i></dt> 
<dd>Causes the player view to be rotated by a given offset (specified in 45degree increments, in the range 0..7) from the way the player is facing.</dd> 
<dt><b>-vidmode </b><i>gl</i></dt> 
<dd>Use the OpenGL video mode. The default is to use the software video mode.</dd> 
<dt><b>-fullscreen, -nofullscreen</b></dt> 
<dd>These options toggle fullscreen mode. The default is fullscreen.</dd> 
<dt><b>-window, -nowindow</b></dt> 
<dd>This pair of options also toggle fullscreen mode. They only take effect for this DSDA-Doom+ session and do not alter your configuration file.</dd> 
<dt><b>-noaccel</b></dt> 
<dd>For DSDA-Doom, this prevents it using the MITShm server extension for passing the screen data to the X server. This option may be required if the X server is not local. For lsdoom, this tells lsdoom not to use the accelerated graphics functions that SVGALib provides even when they are supported for your video card (normally this is autodetected).</dd> 
<dt><b>-1</b>, <b>-2</b>, <b>-3</b></dt> 
<dd>Specifies the scale factor by which to enlarge the window. The default, <b>-1</b>, displays the normal 320x200 pixel Doom screen (or whatever size is specified by the <b>-width</b> and <b>-height</b> parameters or in the config file for DSDA-Doom). If this window is too small, try using <b>-2</b> or <b>-3</b> to enlarge the window.</dd> 
<dt><b>-nodraw</b></dt> 
<dd>Suppress all graphical display. Only for debugging &amp; demo testing.</dd> 
<dt><b>-aspect </b><i>NxM</i></dt> 
<dd>For using a different aspect ratio; e.g. -aspect 5x4, -aspect 8x5 or -aspect 2x1.</dd> 
<dt><b>-videodriver </b><i>name</i></dt> 
<dd>For setting up the videodriver name that SDL will use (See SDL documentation). &quot;-videodriver default&quot; can be used to force SDL behaviour by default.</dd> 
<dt><b>-resetgamma</b></dt> 
<dd>Restores the original gamma after a crash.</dd> 
<dt><b>-geom </b><i>NxM</i></dt> 
<dd>Basic syntax, for temporarily using a particular resolution without saving this in the cfg; e.g. -geom 1280x1024.</dd> 
<dt><b>-geom </b><i>WidthxHeight[w|f]</i></dt> 
<dd>Advanced syntax, w - windowed, f - fullscreen. Examples: -geom 320x200f, -geom 640x480w.</dd>
</dl> <h2>I/O OPTIONS</h2>
<dl> 
<dt><b>-nosound</b></dt> 
<dd>Disables all sound effects and in-game music. This prevents the sound server loading, which lets the game run a little faster.</dd> 
<dt><b>-nosfx</b></dt> 
<dd>Disables sound effects during the game. This does not stop the sound server loading, however, so for best performance use -nosound.</dd> 
<dt><b>-nomusic</b></dt> 
<dd>Disables playing of music in the game.</dd> 
<dt><b>-nojoy</b></dt> 
<dd>Disables joystick support.</dd> 
<dt><b>-nomouse</b></dt> 
<dd>Prevents the mouse being grabbed by the DSDA-Doom window.</dd> 
<dt><b>-shorttics</b></dt> 
<dd>Forces the same mouse behaviour as when recording (i.e. the converse of &quot;-longtics&quot;).</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>-config </b><i>myconf</i></dt> 
<dd>Loads an alternative configuration file, named <i>myconf</i>. The default is <b>dsda-doom.cfg</b>(5), taken from the same directory as DSDA-Doom was run from.</dd> 
<dt><b>-save </b><i>savedir</i></dt> 
<dd>Causes DSDA-Doom to save games in the directory specified by <i>savedir</i> instead of <b>~/.dsda-doom/</b>.</dd> 
<dt><b>-shotdir </b><i>shotdir</i></dt> 
<dd>Causes DSDA-Doom to save screenshots in <i>shotdir</i> instead of the current directory.</dd>
</dl> <h2>DEBUGGING/PROFILING OPTIONS</h2>
<dl> 
<dt><b>-devparm</b></dt> 
<dd>Development mode. Mostly redundant these days, but it does force non-lazy generation of texture lookups which can be useful for level authors debugging PWADs.</dd> 
<dt><b>-debugfile </b><i>debug_file</i></dt> 
<dd>Causes some debugging information, mainly network info, to be written to the named file as DSDA-Doom runs.</dd> 
<dt><b>-nodrawers</b></dt> 
<dd>Causes no rendering to be done. The only conceivable use of this is (a) a multiplayer server (b) to test the speed of the other routines in the program, when combined with <b>-timedemo</b>.</dd> 
<dt><b>-noblit</b></dt> 
<dd>Causes no copying to the screen from the rendering buffer to be performed. The only conceivable use of this is (a) a multiplayer server (b) to test the speed of the other routines in the program, when combined with <b>-timedemo</b>.</dd> 
<dt><b>-bexout </b><i>bexdbg</i></dt> 
<dd>Causes diagnostics related to bex and dehacked file processing to be written to the names file.</dd> 
<dt><b>-blockmap</b></dt> 
<dd>Use if dsda-doom reports a buggy blockmap.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsda-doom.cfg</b>(5), <b>dsda-doom-game-server</b>(6)</p>
<p>For more information, see the <b>README.md</b> that came with DSDA-Doom, the Boom documentation, and your original Doom documentation.</p>
<p>Doom is a registered trademark of id software (http://www.idsoftware.com/).</p> <h2>AUTHORS</h2>
<p>See the file <b>AUTHORS</b> included with the DSDA-Doom distribution.</p>
