---
title: "megaglest(6)"
name: "megaglest"
section: "6"
letter: "m"
url: "/docs/linux/man/6-megaglest/"
description: "megaglest – 3D multi-player real time strategy game"
---

<p>megaglest – 3D multi-player real time strategy game</p> <h2>DESCRIPTION</h2>
<p>megaglest, usage</p>
<p>Commandline Parameter: Description: <b>----------------------</b> <b>------------</b> <b>--help</b> displays this help text. <b>--autostart-lastgame</b> Automatically starts a game with the last game</p>
<dl> 
 
<dd>settings you played.</dd>
</dl>
<p><b>--load-saved-game</b>=<i>x</i> Loads the last saved game.</p>
<dl> 
<dt>Where x is an optional name of the saved game file to load.</dt> 
<dd>If x is not specified we load the last game that was saved.</dd>
</dl>
<p><b>--auto-test</b>=<i>x</i>,y,z Run in auto test mode.</p>
<dl> 
<dt>Where x is an optional maximum # seconds to play.</dt> 
<dd>If x is not specified the default is 1200 seconds (20 minutes). Where y is an optional game settings file to play. If y is not specified (or is empty) then auto test cycles through playing scenarios. Where z is the word exit indicating the game should exit after the game is finished or the time runs out. If z is not specified (or is empty) then auto test continues to cycle.</dd>
</dl>
<p><b>--connect</b>=<i>x</i>:y Auto connect to host server at IP or hostname x using port y</p>
<dl> 
<dt>Shortcut version of using <b>--connecthost</b> and <b>--use-ports</b>.</dt> 
<dd>*NOTE: to automatically connect to the first LAN</dd>
<dd>host you may use: <b>--connect</b>=<i>auto-connect</i></dd></dl>
<p><b>--connecthost</b>=<i>x</i> Auto connect to host server at IP or hostname x</p>
<dl> 
<dt>*NOTE: to automatically connect to the first LAN</dt> 
<dd>host you may use: <b>--connecthost</b>=<i>auto-connect</i></dd>
</dl>
<p><b>--starthost</b> Auto create a host server. <b>--headless-server-mode</b>=<i>x</i>,x Run as a headless server.</p>
<dl> 
<dt>Where x is an optional comma delimited command</dt> 
<dd>list of one or more of the following:</dd> 
<dt>exit - which quits the application after a game</dt> 
<dd>has no more connected players.</dd> 
<dt>vps</dt> 
<dd>- which does NOT read commands from the</dd> 
<dt>local console (for some vps's).</dt> 
<dd>lan - which does not broadcast the hosting server</dd>
<dd>to the masterserver (for local LAN games).</dd></dl>
<p><b>--headless-server-status</b> Check the current status of a headless server. <b>--use-ports</b>=<i>x</i>,y,z Force hosted games to listen internally on port</p>
<dl> 
<dt>x, externally on port y and game status on port z.</dt> 
<dd>Where x is the internal port # on the local</dd> 
<dt>machine to listen for connects</dt> 
<dd>y is the external port # on the</dd> 
<dt>router/proxy to forward connection</dt> 
<dd>from to the internal port #</dd> 
<dt>z is the game status port # on the</dt> 
<dd>local machine to listen for status requests</dd> 
<dt>*NOTE: If enabled the FTP Server port #'s will</dt> 
<dd>be set to x+1 to x+9</dd>
</dl>
<p><b>--server-title</b>=<i>x</i> Set server title. <b>--load-scenario</b>=<i>x</i> Auto load a scenario by scenario name. <b>--load-mod</b>=<i>x</i> Auto load a mod by mod pathname. <b>--preview-map</b>=<i>Map</i>,Tileset Auto Preview a map by map name. (tileset is optional) <b>--version</b> displays the version string of this program. <b>--opengl-info</b> displays your video driver's OpenGL info. <b>--sdl-info</b> displays your SDL version information. <b>--lua-info</b> displays your LUA version information. <b>--lua-debug</b> displays LUA debug information. <b>--curl-info</b> displays your CURL version information. <b>--xerces-info</b> displays your XERCES version information. <b>--validate-techtrees</b>=<i>x=purgeunused=purgeduplicates=gitdelete=hideduplicates</i></p>
<dl> 
<dt>display a report detailing any known problems</dt> 
<dd>related to your selected techtrees game data. Where x is a comma-delimited list of techtrees</dd> 
<dt>to validate.</dt> 
<dd>Where purgeunused is an optional parameter</dd> 
<dt>telling the validation to delete</dt> 
<dd>extra files in the techtree that are not used.</dd> 
<dt>Where purgeduplicates is an optional parameter</dt> 
<dd>telling the validation to merge duplicate files in the techtree.</dd> 
<dt>Where gitdelete is an optional parameter</dt> 
<dd>telling the validation to call git rm on duplicate / unused files in the techtree.</dd> 
<dt>Where hideduplicates is an optional parameter</dt> 
<dd>telling the validation to NOT SHOW duplicate files in the techtree.</dd> 
<dt>*NOTE: This only applies when files are</dt> 
<dd>purged due to the above flags being set.</dd> 
<dt>example:</dt> 
<dd>megaglest <b>--validate-techtrees</b>=<i>megapack</i>,vbros_pack_5</dd>
</dl>
<p><b>--validate-factions</b>=<i>x=purgeunused=purgeduplicates=hideduplicates</i></p>
<dl> 
<dt>display a report detailing any known problems</dt> 
<dd>related to your selected factions game data. Where x is a comma-delimited list of factions</dd> 
<dt>to validate.</dt> 
<dd>Where purgeunused is an optional parameter</dd> 
<dt>telling the validation to delete</dt> 
<dd>extra files in the faction that are not used.</dd> 
<dt>Where purgeduplicates is an optional parameter</dt> 
<dd>telling the validation to merge duplicate files in the faction.</dd> 
<dt>Where hideduplicates is an optional parameter</dt> 
<dd>telling the validation to NOT SHOW duplicate files in the techtree.</dd> 
<dt>*NOTE: leaving the list empty is the same as</dt> 
<dd>running: <b>--validate-techtrees</b> example:</dd>
<dd>megaglest <b>--validate-factions</b>=<i>tech</i>,egypt</dd></dl>
<p><b>--validate-scenario</b>=<i>x=purgeunused=gitdelete</i></p>
<dl> 
<dt>display a report detailing any known problems</dt> 
<dd>related to your selected scenario game data. Where x is a single scenario to validate. Where purgeunused is an optional parameter</dd> 
<dt>telling the validation to delete extra</dt> 
<dd>files in the scenario that are not used.</dd> 
<dt>example:</dt> 
<dd>megaglest <b>--validate-scenario</b>=<i>stranded</i></dd>
</dl>
<p><b>--validate-tileset</b>=<i>x=purgeunused=gitdelete</i></p>
<dl> 
<dt>display a report detailing any known problems</dt> 
<dd>related to your selected tileset game data. Where x is a single tileset to validate. Where purgeunused is an optional parameter</dd> 
<dt>telling the validation to delete extra</dt> 
<dd>files in the tileset that are not used.</dd> 
<dt>example:</dt> 
<dd>megaglest <b>--validate-tileset</b>=<i>desert2</i></dd>
</dl>
<p><b>--translate-techtrees</b>=<i>x</i></p>
<dl> 
<dt>Produces a default lng file for the specified techtree</dt> 
<dd>to prepare for translation into other languages. Where x is a techtree name</dd>
</dl>
<p><b>--list-maps</b>=<i>x</i></p>
<dl> 
<dt>display a list of game content: maps</dt> 
<dd>where x is an optional name filter. example:</dd>
<dd>megaglest <b>--list-maps</b>=<i>island</i>*</dd></dl>
<p><b>--list-techtrees</b>=<i>showfactions</i></p>
<dl> 
<dt>display a list of game content: techtrees</dt> 
<dd>where showfactions is an optional parameter. to display factions in each techtree. example:</dd>
<dd>megaglest <b>--list-techtrees</b>=<i>showfactions</i></dd></dl>
<p><b>--list-scenarios</b>=<i>x</i></p>
<dl> 
<dt>display a list of game content: scenarios</dt> 
<dd>where x is an optional name filter. example:</dd>
<dd>megaglest <b>--list-scenarios</b>=<i>beginner</i>*</dd></dl>
<p><b>--list-tilesets</b>=<i>x</i></p>
<dl> 
<dt>display a list of game content: tilesets</dt> 
<dd>where x is an optional name filter. example:</dd>
<dd>megaglest <b>--list-tilesets</b>=<i>f</i>*</dd></dl>
<p><b>--list-tutorials</b>=<i>x</i></p>
<dl> 
<dt>display a list of game content: tutorials</dt> 
<dd>where x is an optional name filter. example:</dd>
<dd>megaglest <b>--list-tutorials=</b>*</dd></dl>
<p><b>--data-path</b>=<i>x</i> Sets the game data path to x</p>
<dl> 
<dt>example:</dt> 
<dd>megaglest <b>--data-path=</b>/usr/local/game_data/</dd>
</dl>
<p><b>--ini-path</b>=<i>x</i> Sets the game ini path to x</p>
<dl> 
<dt>example</dt> 
<dd>megaglest <b>--ini-path=</b>~/game_config/</dd>
</dl>
<p><b>--log-path</b>=<i>x</i> Sets the game logs path to x</p>
<dl> 
<dt>example:</dt> 
<dd>megaglest <b>--log-path=</b>~/game_logs/</dd>
</dl>
<p><b>--font-path</b>=<i>x</i> Sets the game fonts path to x</p>
<dl> 
<dt>example:</dt> 
<dd>megaglest <b>--font-path=</b>~/myfonts/</dd>
</dl>
<p><b>--show-ini-settings</b>=<i>x</i> display merged ini settings information.</p>
<dl> 
<dt>Where x is an optional property name to</dt> 
<dd>filter (default shows all).</dd> 
<dt>example:</dt> 
<dd>megaglest <b>--show-ini-settings</b>=<i>DebugMode</i></dd>
</dl>
<p><b>--convert-models</b>=<i>x=textureformat=keepsmallest</i></p>
<dl> 
<dt>Convert a model file or folder to the current g3d</dt> 
<dd>version format. Where x is a filename or folder containing the g3d</dd> 
<dt>model(s).</dt> 
<dd>Where textureformat is an optional supported</dd> 
<dt>texture format to convert to (tga,bmp,jpg,png).</dt> 
<dd>Where keepsmallest is an optional flag indicating</dd> 
<dt>to keep original texture if its filesize is</dt> 
<dd>smaller than the converted format.</dd>
<dd>example:</dd> 
 
<dd>megaglest <b>--convert-models</b>=<i>techs</i>/megapack/factions/tech/units/castle/models/castle.g3d=png=keepsmallest</dd></dl>
<p><b>--use-language</b>=<i>x</i> force the language to be the language specified by x.</p>
<dl> 
<dt>Where x is a language filename or ISO639-1 code.</dt> 
<dd>example: megaglest <b>--use-language</b>=<i>english</i> example: megaglest <b>--use-language</b>=<i>en</i></dd>
</dl>
<p><b>--show-map-crc</b>=<i>x</i> show the calculated CRC for the map named x.</p>
<dl> 
<dt>Where x is a map name.</dt> 
<dd>example:</dd>
<dd>megaglest <b>--show-map-crc</b>=<i>four_rivers</i></dd></dl>
<p><b>--show-tileset-crc</b>=<i>x</i> show the calculated CRC for the tileset named x.</p>
<dl> 
<dt>Where x is a tileset name.</dt> 
<dd>example:</dd>
<dd>megaglest <b>--show-tileset-crc</b>=<i>forest</i></dd></dl>
<p><b>--show-techtree-crc</b>=<i>x</i> show the calculated CRC for the techtree named x.</p>
<dl> 
<dt>Where x is a techtree name.</dt> 
<dd>example:</dd>
<dd>megaglest <b>--show-techtree-crc</b>=<i>megapack</i></dd></dl>
<p><b>--show-scenario-crc</b>=<i>x</i> show the calculated CRC for the scenario named x.</p>
<dl> 
<dt>Where x is a scenario name.</dt> 
<dd>example:</dd>
<dd>megaglest <b>--show-scenario-crc</b>=<i>storming</i></dd></dl>
<p><b>--show-path-crc</b>=<i>x=y</i></p>
<dl> 
<dt>Show the calculated CRC for files in the path located</dt> 
<dd>in x using file filter y. Where x is a path name. and y is file(s) filter. example:</dd>
<dd>megaglest <b>--show-path-crc</b>=<i>techs</i>/=megapack.7z</dd></dl>
<p><b>--disable-backtrace</b> disables stack backtrace on errors. <b>--disable-sigsegv-handler</b> disables the sigsegv error handler. <b>--disable-vbo</b> disables trying to use Vertex Buffer Objects. <b>--disable-vertex-interpolation</b> disables interpolating animations to make them smoother. <b>--disable-sound</b> disables the sound system. <b>--enable-legacyfonts</b> enables using the legacy font system. <b>--resolution</b>=<i>x</i> override the video resolution.</p>
<dl> 
<dt>Where x is a string with the following format:</dt> 
<dd>widthxheight example: megaglest <b>--resolution</b>=<i>1024x768</i></dd>
</dl>
<p><b>--colorbits</b>=<i>x</i> override the video colorbits.</p>
<dl> 
<dt>Where x is a valid colorbits value supported by</dt> 
<dd>your video driver</dd>
<dd>example: megaglest <b>--colorbits</b>=<i>32</i></dd></dl>
<p><b>--depthbits</b>=<i>x</i> override the video depthbits.</p>
<dl> 
<dt>Where x is a valid depthbits value supported by</dt> 
<dd>your video driver</dd>
<dd>example: megaglest <b>--depthbits</b>=<i>24</i></dd></dl>
<p><b>--fullscreen</b>=<i>x</i> override the video fullscreen mode.</p>
<dl> 
<dt>Where x either true or false</dt> 
<dd>example: megaglest <b>--fullscreen</b>=<i>true</i></dd>
</dl>
<p><b>--set-gamma</b>=<i>x</i> override the video gamma (contrast) value.</p>
<dl> 
<dt>Where x a floating point value</dt> 
<dd>example: megaglest <b>--set-gamma</b>=<i>1</i>.5</dd>
</dl>
<p><b>--use-font</b>=<i>x</i> override the font to use.</p>
<dl> 
<dt>Where x is the path and name of a font file supported</dt> 
<dd>by freetype2.</dd>
<dd>example:</dd> 
 
<dd>megaglest <b>--use-font=</b>$APPLICATIONDATAPATH/data/core/fonts/Vera.ttf</dd></dl>
<p><b>--font-basesize</b>=<i>x</i> override the font base size.</p>
<dl> 
<dt>Where x is the numeric base font size to use.</dt> 
<dd>example: megaglest <b>--font-basesize</b>=<i>5</i></dd>
</dl>
<p><b>--disable-videos</b> disables video playback. <b>--disable-opengl-checks</b> disables opengl capability checks (for corrupt or flaky video drivers). <b>--create-data-archives</b>=<i>x=y</i> compress selected game data into archives for network sharing.</p>
<dl> 
<dt>Where x is one of the following data items to compress.</dt> 
<dd>techtrees, tilesets or all. Where y = include_main to include main (non mod) data. example: megaglest <b>--create-data-archives</b>=<i>all</i></dd>
</dl>
<p><b>--verbose</b> displays verbose information in the console.</p>
<p>Compiled using: GNUC: 150300 platform: Linux endianness: little GIT: [Rev: $5604.3a5d459$] - using STREFLOP [SOFTFLOAT] - [no-denormals]</p>
