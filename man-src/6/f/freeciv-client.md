---
title: "freeciv-client(6)"
name: "freeciv-client"
section: "6"
letter: "f"
url: "/docs/linux/man/6-freeciv-client/"
description: "freeciv-gtk3.22, freeciv-gtk4, freeciv-sdl2, freeciv-sdl3, freeciv-qt – The clients for the Freeciv game"
---

<p>freeciv-gtk3.22, freeciv-gtk4, freeciv-sdl2, freeciv-sdl3, freeciv-qt – The clients for the Freeciv game</p> <h2>SYNOPSIS</h2>
<p>freeciv-gtk3.22|freeciv-gtk4|freeciv-sdl2|freeciv-sdl3|freeciv-qt [ -A|--Announce protocol ] [ -a|--autoconnect ] [ -d|--debug level ] [ -F|--Fatal [ signal_number ] ] [ -f|--file filename ] [ -h|--help ] [ -l|--log filename ] [ -M|--Meta URL ] [ -n|--name name ] [ -p|--port port ] [ -P|--Plugin string ] [ -r|--read filename ] [ -s|--server address ] [ -S|--Sound name ] [ -t|--tiles name ] [ -v|--version ] [ -- client-specific-parameters ]</p><p>freeciv-gtk3.22 accepts the standard Gtk parameters following --; see the Gtk documentation. It also accepts [ -h|--help ] [ -r|--resolution WIDTHxHEIGHT ]</p><p>freeciv-gtk4 accepts the following parameters following --: [ -h|--help ] [ -r|--resolution WIDTHxHEIGHT ]</p><p>freeciv-qt accepts the standard Qt parameters following --; see the Qt documentation. It also accepts [ -h|--help ] [ -f|--flags ]</p><p>freeciv-sdl2 accepts the following parameters following --: [ -f|--fullscreen ] [ -F|--Font size ] [ -h|--help ] [ -s|--swrenderer ] [ -t|--theme string ]</p><p>freeciv-sdl3 accepts the following parameters following --: [ -f|--fullscreen ] [ -F|--Font size ] [ -h|--help ] [ -t|--theme string ]</p><h2>DESCRIPTION</h2>
<p>Freeciv is a free turn-based multiplayer strategy game, in which each player becomes the leader of a civilization, fighting to obtain the ultimate goal: To become the greatest civilization.</p>
<p>Players of Civilization II® by Microprose® should feel at home, since one aim of Freeciv is to have compatible rules.</p>
<p>Freeciv is maintained by an international team of coders and enthusiasts, and is easily one of the most fun and addictive network games out there!</p>
<p>This is the client program used to connect to a Freeciv server - see also <i>freeciv-server</i>(6) . <b>freeciv-gtk3.22</b>, <b>freeciv-gtk4</b>, <b>freeciv-qt</b>, <b>freeciv-sdl2</b>, and <b>freeciv-sdl3</b> can also spawn their own local server for single-player games.</p>
<p>This manual page only lists the command line arguments. For more details about using <b>freeciv-gtk3.22</b>, <b>freeciv-gtk4</b>, <b>freeciv-sdl2</b>, <b>freeciv-sdl3</b>, or <b>freeciv-qt</b>, see the Client Manual which can be found at <a href="https://www.freeciv.org/">the Freeciv website</a> as well as the documentation which is part of the Freeciv distribution.</p> <h2>OPTIONS</h2>
<p>The following options are accepted by all clients. They may not be combined; that is, &quot;-np caesar 5557&quot; will not work, instead you would need to enter &quot;-n caesar -p 5557&quot;. All options have a short form (single hyphen and single letter) and a long form (double hyphen and a complete word); their effects are identical.</p>
<dl> 
<dt><b>-A <i>protocol</i>, --Announce <i>protocol</i></b></dt> 
<dd>Uses <i>protocol</i> when searching for games on a LAN. Possible values for <i>protocol</i> are: <p><b>IPv4</b></p> <p><b>IPv6</b></p> <p><b>none</b></p> </dd> 
<dt><b>-a, --autoconnect</b></dt> 
<dd>Skips the connect dialog, automatically inserting the default values. This is quite convenient when all has been set up properly.</dd> 
<dt><b>-d <i>level</i>, --debug <i>level</i></b></dt> 
<dd>Sets the amount of debugging information to be logged in the file named by the <i>-l</i> option. Acceptable values for the <i>level</i> are: <p><b>fatal</b> for fatal messages only.</p> <p><b>error</b> for fatal and error messages.</p> <p><b>warning</b> for fatal, error and warning messages</p> <p><b>normal</b> for fatal, error, warning and normal messages (default).</p> <p><b>verbose</b> for fatal, error, warning, normal, and verbose messages.</p>  </dd> 
<dt><b>-F [ <i>signal_number</i> ], --Fatal [ <i>signal_number</i> ]</b></dt> 
<dd>Raise a custom signal on failed assertion. If <i>signal_number</i> is not specified, then the ABRT signal will be used.</dd> 
<dt><b>-f <i>filename</i>, --file <i>filename</i></b></dt> 
<dd>Loads a saved game file (<i>filename</i>). This is for reloading previously saved games, or for starting scenarios from the command line.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints a short summary of the standard command line options.</dd> 
<dt><b>-l <i>filename</i>, --log <i>filename</i></b></dt> 
<dd>Defines a log file, <i>filename</i>, to be produced during processing. Use the <i>-d</i> option to set how much is logged. By default, fatal, error, warning, and normal messages are printed to standard output. With a log file, such messages go to the log instead. If <i>filename</i> already exists, it is appended to.</dd> 
<dt><b>-M <i>URL</i>, --Meta <i>URL</i></b></dt> 
<dd>Specifies the <i>URL</i> of the metaserver to connect to. A metaserver is a place where Freeciv servers can publish their presence. Freeciv clients consult the metaserver to offer users a selection of games to join. By default, the standard metaserver run by the Freeciv maintainers will be used.</dd> 
<dt><b>-n <i>name</i>, --name <i>name</i></b></dt> 
<dd>Specifies the user name (<i>name</i>) to use to connect to the server. This option is critical when reconnecting to a game. Please note that you might need to quote your username.</dd> 
<dt><b>-p <i>port</i>, --port <i>port</i></b></dt> 
<dd>Specifies the server <i>port</i> to connect to. By default this is 5556, if in doubt ask the server administrator.</dd> 
<dt><b>-P <i>string</i>, --Plugin <i>string</i></b></dt> 
<dd>Specifies the plugin to use for sound output. Available options for <i>string</i> are: <p><b>none</b></p> <p><b>sdl</b></p>  </dd> 
<dt><b>-r <i>filename</i>, --read <i>filename</i></b></dt> 
<dd>Specifies a file, <i>filename</i>, of server commands which a server spawned by the client will automatically read and process, as if you had typed them in at the server's prompt.</dd> 
<dt><b>-s <i>address</i>, --server <i>address</i></b></dt> 
<dd>Specifies the game server <i>address</i> to connect to. This server might easily run on the same machine as the client.</dd> 
<dt><b>-S <i>name</i>, --Sound <i>name</i></b></dt> 
<dd>Specifies the sound set to use. A file called <i>name</i>.soundspec is searched for in the usual places (see the <i>FILES</i> section).</dd> 
<dt><b>-t <i>name</i>, --tiles <i>name</i></b></dt> 
<dd>Specifies the map graphics (&quot;tiles&quot;) to be used within the game. A file called <i>name</i>.tilespec is searched for in the usual places (see the <i>FILES</i> section). Currently the following tilespecs are distributed with Freeciv: <p>• <i>amplio2.tilespec</i></p> <p>• <i>cimpletoon.tilespec</i></p> <p>• <i>hex2t.tilespec</i></p> <p>• <i>isophex.tilespec</i></p> <p>• <i>isotrident.tilespec</i></p> <p>• <i>trident.tilespec</i></p> </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the version number and exits.</dd> 
<dt><b>--</b></dt> 
<dd>All parameters following this <i>--</i> will be considered as client-specific parameters.</dd> 
<dt><b>-- -f, -- --fullscreen</b></dt> 
<dd>Starts the client in full screen mode. Only implemented in the <b>freeciv-sdl2</b> and <b>freeciv-sdl3</b> clients.</dd> 
<dt><b>-- -h, -- --help</b></dt> 
<dd>Print the client-specific parameter help.</dd> 
<dt><b>-- -r <i>WIDTHxHEIGHT</i>, -- --resolution <i>WIDTHxHEIGHT</i></b></dt> 
<dd>Behave as if screen resolution were WIDTHxHEIGHT. Only implemented in the <b>freeciv-gtk3.22</b> and <b>freeiv-gtk4</b> clients.</dd> 
<dt><b>-- -t <i>theme</i>, -- --theme <i>theme</i></b></dt> 
<dd>Use a particular GUI theme. Only implemented in the <b>freeciv-sdl2</b> and <b>freeciv-sdl3</b> clients.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>freeciv-gtk3.22 --name &quot;King Richard&quot; --server io.daimi.aau.dk</b></dt> 
<dd>Starts the GTK3.22 client using the name <i>King Richard</i> and connecting to the server at <i>io.daimi.aau.dk</i>.</dd> 
<dt><b>freeciv-sdl3 -a -t trident</b></dt> 
<dd>Starts the SDL3-client with the <i>trident</i> tiles and autoconnects to <i>localhost</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.freeciv/freeciv-client-rc-<i>[version-number]</i></b></dt> 
<dd>This is where your local settings will be stored.</dd> 
<dt><b>tilespecs</b></dt> 
<dd>These are searched for in the data path; see <i>ENVIRONMENT</i>.</dd> 
<dt><b>soundspecs</b></dt> 
<dd>These are searched for in the data path; see <i>ENVIRONMENT</i>.</dd>
</dl>
<p>The <i>freeciv-modpack</i>(6) utility can be used to locate and download additional content such as tilesets and soundsets and (for client-spawned servers only) scenarios and rulesets; it saves files under ~/.freeciv .</p> <h2>ENVIRONMENT</h2>
<p>The Freeciv client accepts these environment variables:</p>
<dl> 
<dt><b>FREECIV_CAPS</b></dt> 
<dd>A string containing a list of &quot;capabilities&quot; provided by the server. The compiled-in default should be correct for most purposes, but if you are familiar with the capability facility in the source you may use it to enforce some constraints between clients and server.</dd> 
<dt><b>FREECIV_COMPRESSION_LEVEL</b></dt> 
<dd>Sets the compression level for network traffic.</dd> 
<dt><b>FREECIV_DATA_ENCODING</b></dt> 
<dd>Sets the character encoding used for data files, savegames, and network strings). This should not normally be changed from the default of UTF-8, since that is the format of the supplied rulesets and the standard network protocol.</dd> 
<dt><b>FREECIV_INTERNAL_ENCODING</b></dt> 
<dd>Sets the character encoding used internally by the <b>freeciv</b> client. This generally needs to match the GUI toolkit, so its default depends on the specific client; most clients default to UTF-8.</dd> 
<dt><b>FREECIV_LOCAL_ENCODING</b></dt> 
<dd>Sets the local character encoding (used for the command line and terminal output). The default is inferred from other aspects of the environment.</dd> 
<dt><b>FREECIV_MULTICAST_GROUP</b></dt> 
<dd>Sets the multicast group (for the LAN tab).</dd> 
<dt><b>FREECIV_DATA_PATH</b></dt> 
<dd>A colon separated list of directories pointing to the <b>freeciv</b> data directories. By default Freeciv looks in the following directories, in order, for any data files: the current directory; the &quot;data&quot; subdirectory of the current directory; the subdirectory &quot;.freeciv/3.2&quot; in the user's home directory; and the directory where the files are placed by running &quot;make install&quot;. If not set, <b>FREECIV_SAVE_PATH</b> A colon separated list of directories pointing to the <b>freeciv</b> save directories. By default Freeciv looks in the following directories, in order, for save files: the current directory; and the subdirectory &quot;.freeciv/saves&quot; in the user's home directory. <p>(This does not affect where the server spawned by the client creates save game files; these are always created in &quot;.freeciv/saves&quot; in the user's home directory.)</p> </dd> 
<dt><b>FREECIV_SCENARIO_PATH</b></dt> 
<dd>A colon separated list of directories pointing to the <b>freeciv</b> scenario directories. By default Freeciv looks in the following directories, in order, for scenario files: the current directory; the &quot;data/scenarios&quot; subdirectory of the current directory; the subdirectories &quot;.freeciv/3.2/scenarios&quot; and then &quot;.freeciv/scenarios&quot; in the user's home directory; and the directory where the files are placed by running &quot;make install&quot;. <p>(This does not affect where the server spawned by the client creates scenario files; these are always created in &quot;.freeciv/scenarios&quot; in the user's home directory.)</p> </dd> 
<dt><b>FREECIV_OPT</b></dt> 
<dd>Specifies a file to contain local settings, instead of ~/.freeciv/freeciv-client-rc-<i>[version-number]</i>.</dd> 
<dt><b>HOME</b></dt> 
<dd>Specifies the user's home directory.</dd> 
<dt><b>http_proxy</b></dt> 
<dd>Set this variable accordingly when using a proxy.</dd> 
<dt><b>LANG</b> or <b>LANGUAGE</b></dt> 
<dd>Sets the language and locale on some platforms.</dd> 
<dt><b>LC_ALL</b> or <b>LC_CTYPE</b></dt> 
<dd>Similar to LANG (see documentation for your system).</dd> 
<dt><b>USER</b></dt> 
<dd>Specifies the username of the current user.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to <a href="https://redmine.freeciv.org/projects/freeciv">the Freeciv bug tracker</a> .</p>
 <h2>MORE INFO</h2>
<p>See the <a href="https://www.freeciv.org/">Freeciv homepage</a> .</p>
<p>Updates and new info is first posted there.</p> <h2>AUTHORS</h2>
<p>The Freeciv Team &lt;freeciv-dev AT freelists.org&gt;.</p>
<p>This manpage was originally put together by Florian Ernst &lt;florian_ernst AT gmx.net&gt; using the Client Manual and the comments in the sourcecode. It was updated by Ben Bettin &lt;bwbettin AT gmail.com&gt; to add new features, integrate information from the website's online documentation, and for slight formatting adjustments. Feel free to use it as you wish.</p>
 <h2>SEE ALSO</h2>
<p><i>freeciv-server</i>(6) <i>freeciv-modpack</i>(6) and the Client Manual at the Freeciv homepage.</p>
