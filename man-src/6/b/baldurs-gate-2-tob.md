---
title: "baldurs-gate-2-tob(6)"
name: "baldurs-gate-2-tob"
section: "6"
letter: "b"
url: "/docs/linux/man/6-baldurs-gate-2-tob/"
description: "GemRB – a reimplementation of the Infinity Engine"
---

<p>GemRB – a reimplementation of the Infinity Engine</p>
 <h2>SYNOPSIS</h2>
<pre><code>gemrb [-q] [-c CONFIG-FILE]
gemrb PATH-TO-GAME
torment</code></pre><h2>DESCRIPTION</h2>
<p><b>GemRB</b> a portable open-source implementation of Bioware’s Infinity Engine, which runs fine RPGs like Baldur's Gate, Icewind Dale and Planescape: Torment.</p>
<p><b>GemRB</b> reimplements only the game engine. To actually play anything, you have to have the data from the original game(s), installed or unpackaged where GemRB can find it. See the <i>GamePath</i> and <i>CDn</i> settings in the engine configuration file below. A full install is recommended.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Disable audio completely, regardless of supported audio plugins.  </dd> 
<dt><b>-f</b></dt> 
<dd>Start in full screen. Try this if the game window suffers from bad aspect ratio. Otherwise just switch to your preference in the game's video options.  </dd> 
<dt><b>-c</b><i> FILE</i></dt> 
<dd>Use the specified configuration file <i>FILE</i> instead of the default <i>gemrb.cfg</i>.  </dd> 
<dt><b>--color</b><i>OPTION</i></dt> 
<dd>Set the ANSI color option for terminal logging. -1 (the default) will attempt to automatically set this according to the terminal environment. 0 will disable color output, 1 will set it to the basic 8 color palette, and 2 will use full 24bit color codes. <p><b>Note:</b> You can also use the program's name as a mean to select the configuration file. For example, if the program's name is <i>torment</i> instead of <i>gemrb</i>, the engine first searches for <i>torment.cfg</i> and only if it's not found it searches for <i>gemrb.cfg</i>.</p> <p>To use this feature, just create a symbolic link <i>torment</i> pointing to the <i>gemrb</i> binary and then run <i>torment</i> instead.</p>  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>A configuration file consists of pairs <i>PARAMETER=VALUE</i>, each on its own line. The case of PARAMETER is not significant, GameType is the same as GAMETYPE. If the same PARAMETER is defined more than once, only the last occurrence is used.</p>
<p>Empty lines and lines starting with `#' (hash sign) are ignored.</p>
<p>At least the <i>GamePath</i> parameter needs to be changed. That is often enough, so do not fiddle with the other paths too much.</p>
 <h2>General Parameters:</h2>
<dl> 
<dt><b>GameType</b>=(auto|bg1|bg2|iwd|iwd2|how|pst)</dt> 
<dd>Type of the game. The value is a name of subdirectory in override/ and GUIScripts/ directories with game type-specific files and scripts. It is at present also used for various tweaks hardcoded in the GemRB engine. To autodetect the game type, use the default &quot;auto&quot;.  </dd> 
<dt><b>GameName</b>=STRING</dt> 
<dd>Arbitrary name of the game. It will be displayed in the window's title bar.  </dd> 
<dt><b>Encoding</b>=(default|japanese|korean|chinese)</dt> 
<dd>Specify language used in the game data.  </dd> 
<dt><b>GUIEnhancements</b>=INT</dt> 
<dd>The value is a bitfield. Set it to 1 to enable a few GUI enhancements, mostly in BG2. Add or set to 2 to try to autoidentify items on transfer (if the character has enough lore). Add or set 4 if you want to skip the item description window when opening bags. Add or set 16 if you want scrolls for spells the pc does not know yet highlighted. Enabled by default. Add or set 8 if you want the game to stop mouse scrolling the area at its edges when the window loses focus.  </dd> 
<dt><b>MultipleQuickSaves</b>=(0|1)</dt> 
<dd>EXPERIMENTAL. Set this to 1 if you want GemRB to keep multiple quicksaves around. Disabled by default.  </dd> 
<dt><b>MaxPartySize</b>=INT</dt> 
<dd>Set this to 1-10 if you want more party members or enforce fewer. 6 by default. <b>NOTE:</b> For bigger parties you need to choose a big enough resolution, so there will be enough room for all the party portraits! No space for that in PST or IWD2. The 10pp mod is required to fix various game scripts, so the extra party members don't get stuck in cutscenes.  </dd> 
<dt><b>Logging</b>=(0|1)</dt> 
<dd>By default (set to 1) logging is enabled and several loggers are used depending on the plaftorm. Use 0 to disable all logging, which can help in performance critical settings.  </dd>
</dl> <h2>Video Parameters:</h2>
<dl> 
<dt><b>Width</b>=INT</dt> 
<dd>Game window width (in pixels). This can be arbitrary, but results depend on the game data. Check the website for a detailed explanation of resolution modes.  </dd> 
<dt><b>Height</b>=INT</dt> 
<dd>Game window height (in pixels).  </dd> 
<dt><b>Bpp</b>=INT</dt> 
<dd>Color depth of the game window (in bits per pixel).  </dd> 
<dt><b>ScaleQuality</b>=(best|linear|nearest)</dt> 
<dd>Use the specified quality for the texture scaling filter. The default is <i>best</i>.  </dd> 
<dt><b>CapFPS</b>=(-1|0|n)</dt> 
<dd>Set FPS handling: <br/> -1: no limit <br/> 0: VSync (SDL2), 30 (SDL1) <br/> n: cap to n FPS  </dd> 
<dt><b>SkipIntroVideos</b>=(0|1)</dt> 
<dd>If set to <i>1</i>, the intro and logo videos are skipped to save developer's nerves. The default is <i>0</i>.  </dd> 
<dt><b>GCDebug</b>=(0|2047)</dt> 
<dd>Bitfield with reserved bits for drawing Map debug layers. <br/> No Debugging features = 0 (default) <br/> DEBUG_SHOW_INFOPOINTS 		= 1 <br/> DEBUG_SHOW_CONTAINERS 		= 2 <br/> DEBUG_SHOW_DOORS				= 4 <br/> DEBUG_SHOW_DOORS_SECRET		= 8 <br/> DEBUG_SHOW_DOORS_DISABLED		= 16 <br/> DEBUG_SHOW_DOORS_ALL			= 28 <br/> DEBUG_SHOW_LIGHTMAP 		= 32 <br/> DEBUG_SHOW_WALLS				= 64 <br/> DEBUG_SHOW_WALLS_ANIM_COVER	= 128 <br/> DEBUG_SHOW_WALLS_ALL			= 192 <br/> DEBUG_SHOW_SEARCHMAP			= 256 <br/> DEBUG_SHOW_FOG_UNEXPLORED		= 512 <br/> DEBUG_SHOW_FOG_INVISIBLE		= 1024 <br/> DEBUG_SHOW_FOG_ALL			= 1536   </dd>
</dl> <h2>Audio Parameters:</h2>
<dl> 
<dt><b>AudioDriver</b>=(openal|sdlaudio|none)</dt> 
<dd>Use the specified plugin as the audio driver. The default is openal, while <i>none</i> will disable all audio.  </dd>
</dl> <h2>Path parameters:</h2>
<dl> 
<dt><b>CaseSensitive</b>=(0|1)</dt> 
<dd>When this parameter is set to <i>1</i>, the engine will try to find files regardless of their names' case at the cost of a slight speed penalty. This is especially important when using game files on CD-ROMs, where the files can't be renamed. Like many Windows programs, the original games use inconsistent mix of lower/upper case letters for naming and referencing their files. <p>Set this parameter to <i>1</i> on Unix-like systems.</p>  </dd> 
<dt><b>GamePath</b>=PATH</dt> 
<dd>Path to the directory where the original game is installed. If you can't install the game under MS Windows or with WINE, you can try to unpack the data files with the <i>unshield</i> program found at <i>http://synce.sourceforge.net</i>.  </dd> 
<dt><b>CD1</b>=PATH</dt> 
 
<dt><b>CD2</b>=PATH</dt> 
 
<dt><b>CDn</b>=...</dt> 
<dd>Path to the data files for the game's particular CDs or any other data sources.  </dd> 
<dt><b>CachePath</b>=PATH</dt> 
<dd>User-writable directory where the engine caches uncompressed and temporary files. Defaults to a subdirectory of the current directory.  </dd> 
<dt><b>GemRBPath</b>=PATH</dt> 
<dd>Path to the GemRB installation. (To be obsoleted; preset at build time).  </dd> 
<dt><b>GUIScriptsPath</b>=PATH</dt> 
<dd>Path to the directory with scripts controlling the game's GUI. (To be obsoleted; preset at build time).  </dd> 
<dt><b>GemRBOverridePath</b>=PATH</dt> 
<dd>Path where GemRB looks for its game override directory. It defaults to <i>GemRBPath</i>. GemRB reuses some of the unused files from the original or replaces them and this is the where they can be found. The path is preset at build time. This directory has the highest priority when searching, so putting files in the game override will not affect them. Use another directory and add it as <i>ModPath</i> to the GemRB config.  </dd> 
<dt><b>GemRBUnhardcodedPath</b>=PATH</dt> 
<dd>Path where GemRB looks for its unhardcoded engine data. It defaults to <i>GemRBPath</i>. The original games hardcoded this information in the engine. The path is preset at build time.  </dd> 
<dt><i>The following variables do not need to be altered, unless you are doing something really special!</i></dt> 
 
<dt><b>SavePath</b>=PATH</dt> 
<dd>Path to the directory with save games. Note that this directory has to contain <i>save/</i> and/or eventually <i>mpsave/</i> subdirectories and that only these subdirectories contain the actual saved games. <p><i>SavePath</i> defaults to <i>GamePath</i>.</p>  </dd> 
<dt><b>GameDataPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>data</i>.  </dd> 
<dt><b>GameOverridePath</b>=PATH</dt> 
<dd>Path to the original game's override dir, relative to GamePath. Usually it's <i>override</i>. Original games use this directory to place last-minute patches.  </dd> 
<dt><b>GameCharactersPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>characters</i>.  </dd> 
<dt><b>GamePortraitsPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>portraits</i>.  </dd> 
<dt><b>GameScriptsPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>scripts</i>.  </dd> 
<dt><b>GameSoundsPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>sounds</i>. <p><b>GameLanguagePath</b>=PATH Path to the original game's installed data files, relative to GamePath. By default, it is <i>lang/en_US</i>.</p>  </dd> 
<dt><b>GameMoviesPath</b>=PATH</dt> 
<dd>Path to the original game's installed data files, relative to GamePath. Usually it's <i>movies</i>.  </dd> 
<dt><b>ModPath</b>=PATH</dt> 
<dd>Path where GemRB looks for additional engine override files. It is not set by default. This directory has precedence over <i>GemRBOverridePath</i>.  </dd> 
<dt><b>CustomFontPath</b>=PATH</dt> 
<dd>Path where GemRB looks for additional font files. It is meant to be used with the TTF font plugin and fonts.2da as a way to specify where to look for system or other external fonts. Check the online documentation for the details. It is not set by default.  </dd>
</dl> <h2>Input Parameters:</h2>
<dl> 
<dt><b>DoubleClickDelay</b>=INT</dt> 
<dd>Millisecond threshold for detecting a double click. The default is 250.  </dd> 
<dt><b>RepeatKeyDelay</b>=INT</dt> 
<dd>Millisecond threshold for detecting a repeated key press. The default is 250.  </dd> 
<dt><b>UseSoftKeyboard</b>=(0|1)</dt> 
<dd>Toggles use of software keyboard on devices that support one. It pops up when text input is required. Disabled by default.  </dd> 
<dt><b>NumFingScroll</b>=(2|3|4)</dt> 
<dd>Number of fingers for multitouch to trigger scrolling. The default is 2.  </dd> 
<dt><b>NumFingKboard</b>=(2|3|4)</dt> 
<dd>Number of fingers for multitouch to open up the software keyboard. The default is 3. The value should not be equal to <i>NumFingScroll</i> above.  </dd> 
<dt><b>NumFingInfo</b>=(2|3|4)</dt> 
<dd>Number of fingers for multitouch to emulate a special keypress (alt, tab). The default is 2.  </dd> 
<dt><b>MouseFeedback</b>=(0-3)</dt> 
<dd>Bitfield with reserved bits for disabling the mouse. <br/> Show mouse+tooltips = 0 (default) <br/> Hide mouse = 1 <br/> Hide tooltips = 2 <br/> Hide mouse+tooltips = 3  </dd> 
<dt><b>TouchInput</b>=(0-1)</dt> 
<dd>Override setting for when autodetection does not have satisfactory results. <br/> Autodetect = -1 (default) <br/> Force disable = 0 <br/> Enable = 1  </dd>
</dl> <h2>Development parameters:</h2>
<dl> 
<dt><b>EnableCheatKeys</b>=(0|1)</dt> 
<dd>This parameter is meant for developers. If set to <i>1</i>, certain keys allow you to inspect the internal state of objects, do forbidden things, etc. The keys are listed in the <i>CheatKeys.txt</i> file. Do NOT use this option unless you want to make your hands dirty :-). The default is <i>0</i>.  </dd> 
<dt><b>DrawFPS</b>=(0|1)</dt> 
<dd>This parameter is meant for developers. If set to <i>1</i>, the current FPS (Frames per Second) value is drawn in the top left window corner. The default is <i>0</i>.  </dd> 
<dt><b>DebugMode</b>=(n)</dt> 
<dd>This parameter is meant for developers. It is a combination of bit values <p><i>1</i> - count references,</p> <p><i>2</i> - display cutscene warnings,</p> <p><i>4</i> - display variable warnings,</p> <p><i>8</i> - display action warnings,</p> <p><i>16</i> - display trigger warnings,</p> <p><i>32</i> - enable views debug mode,</p> <p><i>64</i> - enable window debug mode,</p> <p><i>128</i> - enable font debug mode,</p> <p><i>256</i> - enable text debug mode.</p> <p><i>512</i> - enable pathfinding debug mode.</p> <p>The default is <i>0</i>.</p>  </dd> 
<dt><b>DelayPlugin</b>=FILENAME</dt> 
<dd>Named plugin will be loaded after other (nondelayed) plugins were loaded. <i>FILENAME</i> is a name without path, but with extension, for example <i>libNullSound.so</i> or <i>libNullSound.dll</i>. You can use this parameter more than once.  </dd> 
<dt><b>SkipPlugin</b>=FILENAME</dt> 
<dd>Named plugin will not be loaded. <i>FILENAME</i> is a name without path, but with extension, for example <i>libNullSound.so</i> or <i>libNullSound.dll</i>. You can use this parameter more than once.  </dd> 
<dt><b>SaveAsOriginal</b>=(0|1)</dt> 
<dd>Set this parameter to <i>1</i>, if you want to keep the save game compatible with the original engine. It is enabled by default.  </dd> 
<dt><b>KeepCache</b>=(0|1)</dt> 
<dd>Set this parameter to <i>1</i>, if you want to keep the cache after exiting GemRB. It is disabled by default.  </dd> 
<dt><b>GamepadPointerSpeed</b>=INT</dt> 
<dd>Pointer movement speed with gamepads. The default is 10.  </dd> 
<dt><b>VitaKeepAspectRatio</b>=(0|1)</dt> 
<dd>If set to <i>1</i>, original aspect ratio is preserved while game area is scaled to native PS Vita resolution. It is enabled by default.  </dd> 
<dt><b>UseAsLibrary</b>=INT</dt> 
<dd>If set to non-zero, disables some engine features to facilitate independent use of GemRB libraries. The default is 0.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/gemrb/gemrb.cfg</b></dt> 
<dd>system-wide configuration file  </dd> 
<dt><b>/usr/share/gemrb/unhardcoded/</b></dt> 
<dd>directory with <b>GemRB</b>-distributed data files. These used to be hardcoded in the original engine. The files are sorted into directories for specific games.  </dd> 
<dt><b>/usr/share/gemrb/override/</b></dt> 
<dd>directory with <b>GemRB</b>-distributed data files. These files override their namesakes in the original data.  </dd> 
<dt><b>/usr/share/gemrb/GUIScripts/</b></dt> 
<dd>directory with Python scripts providing GUI setup and interaction. The files are sorted into directories for specific games.  </dd> 
<dt><b>$XDG_CONFIG_HOME/gemrb/</b></dt> 
<dd>user's own configuration files.  </dd>
</dl> <h2>BUGS</h2>
<p>Many. <b>GemRB</b> is still in development stage and not complete.</p>
<p>If you stumble over something which is supposed to work but doesn't, file an issue at https://github.com/gemrb/gemrb or first visit the official IRC channel <i>#GemRB</i> on the FreeNode IRC network.</p>
 <h2>AUTHOR</h2>
<p>The GemRB Project development team at https://gemrb.org</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2003-2021 The GemRB Project</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
