---

title: "xine(1)"
name: "xine"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xine/"
description: "xine – a free video player"
---

<p>xine – a free video player</p> <h2>SYNOPSIS</h2>
<pre><code>xine [options] [MRL] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xine</b> audio/video player.</p>
<p><b>xine</b> plays MPEG system (audio and video) streams, mpeg elementary streams (e.g. .mp3 or .mpv files), mpeg transport streams, ogg files, avi files, asf files, quicktime files, (S)VCDs and DVDs and many more.</p> <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`--'). A summary of options are included below. For a complete description, see <i>README</i> and <i>FAQ</i> in <i>/usr/share/doc/xine-ui</i> or on the xine home page.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and available output drivers (plugins).</dd> 
<dt><b>--verbose</b><i>[=level]</i></dt> 
<dd>Set verbose level.</dd> 
<dt><b>-c, --config </b><i>&lt;file&gt;</i></dt> 
<dd>Use <b>config</b> file instead of default one.</dd> 
<dt><b>-a, --audio-channel </b><i>&lt;num&gt;</i></dt> 
<dd>Select the given audio channel. <i>&lt;num&gt;</i> is the audio channel number, default is <b>0</b>. <br/> xine 0.5 and newer tries its best to collect all valid audio channels (ac3, mpeg audio, avi audio, ...) from the stream and maps them to &quot;virtual channels&quot; with channel numbers starting at <b>0</b>.</dd> 
<dt><b>-V, --video-driver </b><i>&lt;drv&gt;</i></dt> 
<dd>Select video driver. Check out <i>xine --help</i> for a list of available video output plugins on your system. This selection is stored automatically in your <i>~/.xine/config</i> so you'll have to specify the video driver only once.</dd> 
<dt><b>-A, --audio-driver </b><i>&lt;drv&gt;</i></dt> 
<dd>Select audio driver. Check out <i>xine --help</i> for a list of available audio output plugins on your system. This selection is stored automatically in your <i>~/.xine/config</i> so you'll have to specify the audio driver only once.</dd> 
<dt><b>-u, --spu-channel </b><i>&lt;num&gt;</i></dt> 
<dd>Select subpicture (subtitle) channel. <i>&lt;num&gt;</i> is the subpicture channel id, default is no subtitle (<b>-1</b>).</dd> 
<dt><b>-p, --auto-play=</b><i>[f][F][h][w][q][d][v]</i></dt> 
<dd>Start playing immediately after start. Can be followed by: <br/> `<i>f</i>' in fullscreen mode, <br/> `<i>F</i>' in xinerama fullscreen mode, <br/> `<i>h</i>' hide GUI (main panel, etc...), <br/> `<i>w</i>' hide video output window, <br/> `<i>q</i>' for quitting after playback, <br/> It is also possible to request the playlist from DVD `<i>d</i>', or VCD `<i>v</i>'. There is now a more generic option, <i>--auto-scan</i>, for that (see below).</dd> 
<dt><b>-s, --auto-scan </b><i>&lt;plugin&gt;</i></dt> 
<dd>Auto-scan playlist from named input plugin. Many plugins allow one to read a default playlist, in order to play <b>everything</b>. This works fine for DVDs or VCDs, for example. Giving this option has the same effect as pressing the according button on xine's main panel. <p>This option is especially useful in combination with auto-play. You could start <i>xine --auto-play --auto-scan dvd</i> in order to play a whole DVD without having to press any additional buttons. This also works for plugins that are not supplied with xine, just give the name of the button that the desired plugin adds to the xine panel!</p> </dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>Switch xine to fullscreen mode on start (just like pressing `<b>f</b>')</dd> 
<dt><b>-F, --xineramafull</b></dt> 
<dd>Switch xine to xinerama fullscreen mode on start (just like pressing `<b>F</b>'). That is to say, try to expand display on several screens. Screens to use are defined in config file.</dd> 
<dt><b>-g, --hide-gui</b></dt> 
<dd>Hide all GUI windows (except the video window) on start. This is the same as pressing `<b>G</b>' within xine.</dd> 
<dt><b>-H, --hide-video</b></dt> 
<dd>Hide video output window.</dd> 
<dt><b>-L, --no-lirc</b></dt> 
<dd>Turn off LIRC support. This option is <i>only available</i> if xine has been compiled with LIRC support.</dd> 
<dt><b>--visual </b><i>&lt;visual-class-or-id&gt;</i></dt> 
<dd>Try to use a specific X11 server visual for xine windows. The <i>&lt;visual-class-or-id&gt;</i> parameter is either the name of an X11 visual class (<b>StaticGray</b>, <b>GrayScale</b>, <b>StaticColor</b>, <b>PseudoColor</b>, <b>TrueColor</b> or <b>DirectColor</b>) or the <b>hexadecimal</b> value for a specific X11 visual. <p>When used with a visual class name, xine tries to find such a visual with depth <b>15</b> or <b>16</b>, <b>24</b>, <b>32</b> or <b>8</b> (in that order). The default visual class used by xine in absence of a <i>--visual</i> option is <b>TrueColor</b>.</p> <p>If no usable visual is found, xine falls back to the default visual used on the X11 server's root window.</p> </dd> 
<dt><b>--install</b></dt> 
<dd>When using an X11 visual with changeable colors (colormaps), install a private colormap for xine. With a private colormap, xine can allocate more colors so that video output may look better.</dd> 
<dt><b>--keymap </b><i>[=option]</i></dt> 
<dd>Display keymap. Option are: <br/> `<b>default</b>' display default keymap table, <br/> `<b>lirc</b>' display draft of a <i>~/.lircrc</i> config file, <br/> `<b>remapped</b>' user remapped keymap table, <br/> `<b>file:&lt;file&gt;</b>' use <b>file</b> as keymap table, <br/> If no option is given, `<b>default</b>' is selected.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>Enable network remote control server. To use network remote control server, a password file is required. If xine cannot find it, the server is stopped. The syntax of the password file follows the (familiar) scheme &lt;<i>identification</i>&gt;:&lt;<i>password</i>&gt;. Since cryptography is subject to legal issues in some countries, the password is not encrypted and also transmitted unencrypted, so take care with remote connections. Two (optional) generic rules are available as well (one at a time) <pre><b>ALL:ALLOW</b> or <b>ALL:DENY</b></pre> In the first case, all clients are allowed to execute all available commands, without restriction. In the second case, no-one is allowed to execute any commands, except identified users (using 'identify' command). <p>If a password entry begins with an asterisk `<b>*</b>', the user is blocked. If a password entry is empty, the full entry is ignored. Here is an example of a small <i>~/.xine/passwd</i> file:</p> <pre>ALL:DENY
daniel:mypasswd
foo:*
    </pre> This will allow only 'daniel' to execute commands, after a successfully identifying stage. <p>The default port of the server is <b>6789</b>, this number is totally arbitrary. You can connect the server using a simple <i>telnet</i> command:</p> <pre><b>telnet localhost 6789</b></pre> To change the default port, you can (as root) edit your <i>/etc/services</i>, and add an entry like this: <pre>xinectl    7890/tcp        # xine control
    </pre> This will change the default port from 6789 to 7890, and create a &quot;human&quot; service called <i>xinectl</i>. <p>The server itself offers command help/syntax: <br/> <b>help </b><i>[command]</i> <br/> Without <i>command</i> specified, all available commands will be displayed. If a command is specified, short text about the command functionality will be given. <br/> <b>syntax </b><i>&lt;command&gt;</i> <br/> Display the <i>command</i> syntax.</p> </dd> 
<dt><b>-R, --root</b></dt> 
<dd>Use root window as video window.</dd> 
<dt><b>-G, --geometry </b><i>&lt;WxH[+X+Y]&gt;</i></dt> 
<dd>You can set video output size and position using the X like geometry (see <b><a href="/docs/linux/man/7-x/">X</a></b>(7)). <b>X</b> and <b>Y</b> offset are optional.</dd> 
<dt><b>-B, --borderless</b></dt> 
<dd>Remove borders of video output window, in windowed mode.</dd> 
<dt><b>-N, --animation </b><i>&lt;mrl&gt;</i></dt> 
<dd>Specify one or more mrl to play with audio only streams.</dd> 
<dt><b>-P, --playlist </b><i>&lt;filename&gt;</i></dt> 
<dd>Use file as playlist. Known formats are: asx, toxine, m3u, pls, sfv and raw text file.</dd> 
<dt><b>-l, --loop </b><i>[=mode]</i></dt> 
<dd>Set playlist loop mode. If mode isn't specified, mode <b>loop</b> is used. Possible modes are: <br/> <b>loop</b>: loop entire playlist. <br/> <b>repeat</b>: repeat current playlist entry. <br/> <b>shuffle</b>: select randomly an entry in playlist from those not yet played. <br/> <b>shuffle+</b>: same as shuffle, but indefinitely replay the playlist.</dd> 
<dt><b>--skin-server-url </b><i>&lt;url&gt;</i></dt> 
<dd>Define the skin server url.</dd> 
<dt><b>--enqueue </b><i>&lt;mrl&gt;</i><b>...</b></dt> 
<dd>Enqueue one or more mrl in a running session (session 0). <br/> If you want to specify another session, use <b>-S session=</b><i>x</i> option.</dd> 
<dt><b>-S, --session </b><i>&lt;option1,option2,...&gt;</i></dt> 
<dd>Session managements. All options can be used more than one time, except <b>session</b>. <br/> Options are: <br/> <b>session=</b><i>n</i> specify session &lt;<i>n</i>&gt; number, <br/> <b>mrl=</b><i>m</i> add mrl &lt;<i>m</i>&gt; to the playlist, <br/> <b>audio=</b><i>c</i> select audio channel (&lt;<i>c</i>&gt;: <b>next</b> or <b>prev</b>), <br/> <b>spu=</b><i>c</i> select spu channel (&lt;<i>c</i>&gt;: <b>next</b> or <b>prev</b>), <br/> <b>volume=</b><i>v</i> set audio volume (&lt;<i>v</i>&gt;: 0 to 100), <br/> <b>amp=</b><i>v</i> set audio amplification of instance (&lt;<i>v</i>&gt;: 0 to 200), <br/> <b>loop=</b><i>m</i> set loop mode (&lt;<i>m</i>&gt;: <b>none</b> <b>loop</b> <b>repeat</b> <b>shuffle</b> or <b>shuffle+</b>), <br/> <b>get_speed</b> get current speed status. Return values are: <br/> - 1: error <br/> - 2: stop <br/> - 3: play <br/> - 4: pause <br/> - 5: slow4 <br/> - 6: slow2 <br/> - 7: fast2 <br/> - 8: fast4 <br/> <b>get_time[=p|pos]</b> get current position status in seconds, or in position in stream (0..65535). <br/> (<b>playlist</b>|<b>pl</b>)<b>=</b><i>p</i> <br/> &lt;<i>p</i>&gt; can be: <br/> <b>clear</b>: clear the playlist, <br/> <b>first</b>: play first entry in the playlist, <br/> <b>prev</b>: play previous playlist entry, <br/> <b>next</b>: play next playlist entry, <br/> <b>last</b>: play last entry in the playlist, <br/> <b>load:</b><i>s</i>: load playlist file &lt;<i>s</i>&gt;, <br/> <b>stop</b>: stop playback at the end of the current playback, <br/> <b>cont</b>: continue playback at the end of current playback. <br/> There are also some self explanatory options. <br/> <b>play</b>, <b>slow2</b>, <b>slow4</b>, <b>pause</b>, <b>fast2</b>, <b>fast4</b>, <b>stop</b>, <b>quit</b>, <b>fullscreen</b>, <b>eject</b>.</dd> 
<dt><b>-Z</b></dt> 
<dd>Don't automatically start playback, affect only auto-start when smart mode is used.</dd> 
<dt><b>-D, --deinterlace </b><i>[post[:..][;]]</i></dt> 
<dd>Deinterlace video output. You can override configuration option of post(s) used to deinterlace the output picture. See <i>--post</i> for syntax.</dd> 
<dt><b>-r, --aspect-ratio </b><i>&lt;mode&gt;</i></dt> 
<dd>Set aspect ratio of video output. &lt;<i>mode</i>&gt; can be: <b>auto</b>, <b>square</b>, <b>4:3</b>, <b>anamorphic</b>, <b>dvb</b>.</dd> 
<dt><b>--broadcast-port </b><i>&lt;port&gt;</i></dt> 
<dd>Set port of xine broadcaster (master side), slave is started with 'xine slave://address:port'</dd> 
<dt><b>--no-logo</b></dt> 
<dd>Don't display the logo.</dd> 
<dt><b>-E, --no-reload</b></dt> 
<dd>Don't reload old playlist. Playlist is saved when you leave xine, then it is reloaded and played the next time you lanch xine. This feature can be disabled via setup window.</dd> 
<dt><b>--post </b><i>&lt;plugin&gt;[:parameter=value][,...][;...]</i></dt> 
<dd>Load one or more post plugin(s). Parameters are comma separated. This option can be used more than one time to chain two or more video postprocess plugins. You can specify two or more plugin, which may be separated by a semi-colon ';'.</dd> 
<dt><b>--disable-post</b></dt> 
<dd>Don't enable post plugin(s). This way, you can specify one more plugin to use, using the --post command line option, but don't enable those effects.</dd> 
<dt><b>--no-splash</b></dt> 
<dd>Don't display the splash screen.</dd> 
<dt><b>--stdctl</b></dt> 
<dd>Turn on controlling xine over STDIN.</dd> 
<dt><b>-T, --tvout</b><i>&lt;backend&gt;</i></dt> 
<dd>Turn on TVout support. &lt;<i>backend</i>&gt; can be: nvtv, ati.</dd> 
<dt><b>--list-plugins</b><i>[=type]</i></dt> 
<dd>Display the list of available plugins. Optional &lt;<i>type</i>&gt; can be: audio_out, video_out, demux, input, sub, post, audio_decoder, video_decoder</dd> 
<dt><b>--bug-report</b><i>[=mrl]</i></dt> 
<dd>Enable bug report mode. This turns verbosity on, gathers all output messages and writes them to a file named BUG-REPORT.TXT. If &lt;<i>mrl</i>&gt; is given, xine will play that mrl then quit (like -pq does).</dd>
</dl>
<p>If you don't specify any MRL, you'll have to select a file by drag and drop. Dragging files from the <b>GNOME Midnight Commander</b> (gmc), <b>Nautilus</b> or <b>Konqueror</b> is known to work. <br/>
</p> <h2>MRL (media resource locator)</h2>
<p>MRLs are similar to URLs in your web browser. They describe the media to read from. <b><a href="/docs/linux/man/5-xine/">xine</a></b>(5) describes them in some detail. xine extends the syntax as follows:</p>
<dl> 
<dt><b>&lt;mrl&gt;::&lt;subtitlefile&gt;</b></dt> 
<dd>This is the xine-ui specific way to define the subtitle file to use. The filename will be extracted by the frontend, that permit one to change it, save it in a playlist, etc...</dd>
</dl> <h2>STREAM OPTIONS</h2>
<p>After a delimiting <b>#</b> you can add several stream parameters:</p>
<dl> 
<dt><b>novideo</b></dt> 
<dd>video will be ignored</dd> 
<dt><b>noaudio</b></dt> 
<dd>audio will be ignored</dd> 
<dt><b>nospu</b></dt> 
<dd>subpictures will be ignored</dd> 
<dt><b>demux:</b><i>&lt;demux name&gt;</i></dt> 
<dd>specify the demux plugin to use</dd> 
<dt><b>volume:</b><i>&lt;level&gt;</i></dt> 
<dd>set audio volume</dd> 
<dt><b>compression:</b><i>&lt;level&gt;</i></dt> 
<dd>set audio dynamic range compression</dd> 
<dt><b>&lt;config entry&gt;</b><i>:</i><b>&lt;config value&gt;</b></dt> 
<dd>assign a new value to any config entry</dd> 
<dt><b>change configuration option 'on the fly':</b></dt> 
<dd>You can change a configuration option at anytime, using the special cfg:/ mrl style. The syntax is: <br/> cfg:/&lt;config entry&gt; : &lt;config value&gt; <br/> Unlike stream config option, you can change anything <i>before</i> playing the stream.</dd>
</dl> <h2>CONTROL KEYS</h2>
<p>Many features can be controlled by pressing control keys. `<b>M-</b>' is the Meta key (`<b>Alt</b>' key on PC keyboard), `<b>C-</b>' is the Control `<b>CTRL</b>' key, other special keys are delimited by `<b>&lt;</b>' and `<b>&gt;</b>' characters, e.g. the `<b>HOME</b>' key is displayed as <b>&lt;home&gt;</b>. The default key bindings are:</p>
<dl> 
<dt><b>&lt;Return&gt;</b></dt> 
<dd>Start playback</dd> 
<dt><b>&lt;space&gt;</b></dt> 
<dd>Playback pause toggle</dd> 
<dt><b>S</b></dt> 
<dd>Stop playback</dd> 
<dt><b>t</b></dt> 
<dd>Take a snapshot</dd> 
<dt><b>e</b></dt> 
<dd>Eject the current medium</dd> 
<dt><b>&lt;Next&gt;</b></dt> 
<dd>Select and play next MRL in the playlist</dd> 
<dt><b>&lt;Prior&gt;</b></dt> 
<dd>Select and play previous MRL in the playlist</dd> 
<dt><b>l</b></dt> 
<dd>Loop mode toggle</dd> 
<dt><b>C</b>-<b>s</b></dt> 
<dd>Scan playlist to grab stream infos</dd> 
<dt><b>C</b>-<b>a</b></dt> 
<dd>Add a mediamark from current playback</dd> 
<dt><b>C</b>-<b>e</b></dt> 
<dd>Edit selected mediamark</dd> 
<dt><b>&lt;Left&gt;</b></dt> 
<dd>Set position to -60 seconds in current stream</dd> 
<dt><b>&lt;Right&gt;</b></dt> 
<dd>Set position to +60 seconds in current stream</dd> 
<dt><b>M</b>-<b>&lt;Left&gt;</b></dt> 
<dd>Set position to -30 seconds in current stream</dd> 
<dt><b>M</b>-<b>&lt;Right&gt;</b></dt> 
<dd>Set position to +30 seconds in current stream</dd> 
<dt><b>C</b>-<b>&lt;Left&gt;</b></dt> 
<dd>Set position to -15 seconds in current stream</dd> 
<dt><b>C</b>-<b>&lt;Right&gt;</b></dt> 
<dd>Set position to +15 seconds in current stream</dd> 
<dt><b>M3</b>-<b>&lt;Left&gt;</b></dt> 
<dd>Set position to -7 seconds in current stream</dd> 
<dt><b>M3</b>-<b>&lt;Right&gt;</b></dt> 
<dd>Set position to +7 seconds in current stream</dd> 
<dt><b>C</b>-<b>0</b></dt> 
<dd>Set position to beginning of current stream</dd> 
<dt><b>C</b>-<b>1</b></dt> 
<dd>Set position to 10% of current stream</dd> 
<dt><b>C</b>-<b>2</b></dt> 
<dd>Set position to 20% of current stream</dd> 
<dt><b>C</b>-<b>3</b></dt> 
<dd>Set position to 30% of current stream</dd> 
<dt><b>C</b>-<b>4</b></dt> 
<dd>Set position to 40% of current stream</dd> 
<dt><b>C</b>-<b>5</b></dt> 
<dd>Set position to 50% of current stream</dd> 
<dt><b>C</b>-<b>6</b></dt> 
<dd>Set position to 60% of current stream</dd> 
<dt><b>C</b>-<b>7</b></dt> 
<dd>Set position to 70% of current stream</dd> 
<dt><b>C</b>-<b>8</b></dt> 
<dd>Set position to 80% of current stream</dd> 
<dt><b>C</b>-<b>9</b></dt> 
<dd>Set position to 90% of current stream</dd> 
<dt><b>&lt;Up&gt;</b></dt> 
<dd>Increment playback speed</dd> 
<dt><b>&lt;Down&gt;</b></dt> 
<dd>Decrement playback speed</dd> 
<dt><b>M</b>-<b>&lt;Down&gt;</b></dt> 
<dd>Reset playback speed</dd> 
<dt><b>V</b></dt> 
<dd>Increment audio volume</dd> 
<dt><b>v</b></dt> 
<dd>Decrement audio volume</dd> 
<dt><b>C</b>-<b>V</b></dt> 
<dd>Increment amplification level</dd> 
<dt><b>C</b>-<b>v</b></dt> 
<dd>Decrement amplification level</dd> 
<dt><b>C</b>-<b>A</b></dt> 
<dd>Reset amplification to default value</dd> 
<dt><b>C</b>-<b>m</b></dt> 
<dd>Audio muting toggle</dd> 
<dt><b>&lt;plus&gt;</b></dt> 
<dd>Select next audio channel</dd> 
<dt><b>&lt;minus&gt;</b></dt> 
<dd>Select previous audio channel</dd> 
<dt><b>&lt;period&gt;</b></dt> 
<dd>Select next sub picture (subtitle) channel</dd> 
<dt><b>&lt;comma&gt;</b></dt> 
<dd>Select previous sub picture (subtitle) channel</dd> 
<dt><b>i</b></dt> 
<dd>Interlaced mode toggle</dd> 
<dt><b>a</b></dt> 
<dd>Cycle aspect ratio values</dd> 
<dt><b>&lt;less&gt;</b></dt> 
<dd>Reduce the output window size by factor 1.2</dd> 
<dt><b>&lt;greater&gt;</b></dt> 
<dd>Enlarge the output window size by factor 1.2</dd> 
<dt><b>M</b>-<b>1</b></dt> 
<dd>Set video output window to 50%</dd> 
<dt><b>M</b>-<b>2</b></dt> 
<dd>Set video output window to 100%</dd> 
<dt><b>M</b>-<b>3</b></dt> 
<dd>Set video output window to 200%</dd> 
<dt><b>z</b></dt> 
<dd>Zoom in</dd> 
<dt><b>Z</b></dt> 
<dd>Zoom out</dd> 
<dt><b>C</b>-<b>z</b></dt> 
<dd>Zoom in horizontally</dd> 
<dt><b>C</b>-<b>Z</b></dt> 
<dd>Zoom out horizontally</dd> 
<dt><b>M</b>-<b>z</b></dt> 
<dd>Zoom in vertically</dd> 
<dt><b>M</b>-<b>Z</b></dt> 
<dd>Zoom out vertically</dd> 
<dt><b>C</b>-<b>M</b>-<b>z</b></dt> 
<dd>Reset zooming</dd> 
<dt><b>s</b></dt> 
<dd>Resize output window to stream size</dd> 
<dt><b>f</b></dt> 
<dd>Fullscreen toggle</dd> 
<dt><b>F</b></dt> 
<dd>Xinerama fullscreen toggle</dd> 
<dt><b>b</b></dt> 
<dd>Video window borders appearance toggle</dd> 
<dt><b>&lt;Escape&gt;</b></dt> 
<dd>Jump to media Menu</dd> 
<dt><b>&lt;F1&gt;</b></dt> 
<dd>Jump to Title Menu</dd> 
<dt><b>&lt;F2&gt;</b></dt> 
<dd>Jump to Root Menu</dd> 
<dt><b>&lt;F3&gt;</b></dt> 
<dd>Jump to Subpicture Menu</dd> 
<dt><b>&lt;F4&gt;</b></dt> 
<dd>Jump to Audio Menu</dd> 
<dt><b>&lt;F5&gt;</b></dt> 
<dd>Jump to Angle Menu</dd> 
<dt><b>&lt;F6&gt;</b></dt> 
<dd>Jump to Part Menu</dd> 
<dt><b>&lt;Keypad Up&gt;</b></dt> 
<dd>Menu navigate up</dd> 
<dt><b>&lt;Keypad Down&gt;</b></dt> 
<dd>Menu navigate down</dd> 
<dt><b>&lt;Keypad Left&gt;</b></dt> 
<dd>Menu navigate left</dd> 
<dt><b>&lt;Keypad Right&gt;</b></dt> 
<dd>Menu navigate right</dd> 
<dt><b>&lt;Keypad Enter&gt;</b></dt> 
<dd>Menu select</dd> 
<dt><b>&lt;Keypad Next&gt;</b></dt> 
<dd>Jump to next chapter</dd> 
<dt><b>&lt;Keypad Prior&gt;</b></dt> 
<dd>Jump to previous chapter</dd> 
<dt><b>&lt;Keypad Home&gt;</b></dt> 
<dd>Select next angle</dd> 
<dt><b>&lt;Keypad End&gt;</b></dt> 
<dd>Select previous angle</dd> 
<dt><b>M</b>-<b>h</b></dt> 
<dd>Visibility toggle of help window</dd> 
<dt><b>M</b>-<b>P</b></dt> 
<dd>Visibility toggle of video post effect window</dd> 
<dt><b>C</b>-<b>M</b>-<b>P</b></dt> 
<dd>Toggle post effect usage</dd> 
<dt><b>h</b></dt> 
<dd>Visibility toggle of output window</dd> 
<dt><b>g</b></dt> 
<dd>Visibility toggle of UI windows</dd> 
<dt><b>M</b>-<b>c</b></dt> 
<dd>Visibility toggle of control window</dd> 
<dt><b>M</b>-<b>m</b></dt> 
<dd>Visibility toggle of mrl browser window</dd> 
<dt><b>M</b>-<b>p</b></dt> 
<dd>Visibility toggle of playlist editor window</dd> 
<dt><b>M</b>-<b>s</b></dt> 
<dd>Visibility toggle of the setup window</dd> 
<dt><b>M</b>-<b>e</b></dt> 
<dd>Visibility toggle of the event sender window</dd> 
<dt><b>M</b>-<b>t</b></dt> 
<dd>Visibility toggle of analog TV window</dd> 
<dt><b>M</b>-<b>l</b></dt> 
<dd>Visibility toggle of log viewer</dd> 
<dt><b>M</b>-<b>i</b></dt> 
<dd>Visibility toggle of stream info window</dd> 
<dt><b>C</b>-<b>i</b></dt> 
<dd>Display stream information using OSD</dd> 
<dt><b>M</b>-<b>k</b></dt> 
<dd>Enter key binding editor</dd> 
<dt><b>C</b>-<b>o</b></dt> 
<dd>Open file selector</dd> 
<dt><b>C</b>-<b>S</b></dt> 
<dd>Select a subtitle file</dd> 
<dt><b>C</b>-<b>d</b></dt> 
<dd>Download a skin from the skin server</dd> 
<dt><b>C</b>-<b>t</b></dt> 
<dd>Display MRL/Ident toggle</dd> 
<dt><b>&lt;Insert&gt;</b></dt> 
<dd>Grab pointer toggle</dd> 
<dt><b>0</b></dt> 
<dd>Enter the number 0</dd> 
<dt><b>1</b></dt> 
<dd>Enter the number 1</dd> 
<dt><b>2</b></dt> 
<dd>Enter the number 2</dd> 
<dt><b>3</b></dt> 
<dd>Enter the number 3</dd> 
<dt><b>4</b></dt> 
<dd>Enter the number 4</dd> 
<dt><b>5</b></dt> 
<dd>Enter the number 5</dd> 
<dt><b>6</b></dt> 
<dd>Enter the number 6</dd> 
<dt><b>7</b></dt> 
<dd>Enter the number 7</dd> 
<dt><b>8</b></dt> 
<dd>Enter the number 8</dd> 
<dt><b>9</b></dt> 
<dd>Enter the number 9</dd> 
<dt><b>M3</b>-<b>&lt;plus&gt;</b></dt> 
<dd>Add 10 to the next entered number</dd> 
<dt><b>&lt;slash&gt;</b></dt> 
<dd>Set position in current stream to numeric percentage See the section on &quot;Numeric Input&quot; below.</dd> 
<dt><b>M</b>-<b>&lt;Up&gt;</b></dt> 
<dd>Set position forward by numeric argument in current stream</dd> 
<dt><b>M3</b>-<b>&lt;Up&gt;</b></dt> 
<dd>Set position back by numeric argument in current stream</dd> 
<dt><b>m</b></dt> 
<dd>Change audio video syncing (delay video)</dd> 
<dt><b>n</b></dt> 
<dd>Change audio video syncing (delay audio)</dd> 
<dt><b>&lt;Home&gt;</b></dt> 
<dd>Reset audio video syncing offset</dd> 
<dt><b>M</b></dt> 
<dd>Change subtitle syncing (delay video)</dd> 
<dt><b>N</b></dt> 
<dd>Change subtitle syncing (delay subtitles)</dd> 
<dt><b>C</b>-<b>M</b>-<b>o</b></dt> 
<dd>Toggle TV modes (on the DXR3)</dd> 
<dt><b>d</b></dt> 
<dd>Switch Monitor to DPMS standby mode</dd> 
<dt><b>C</b>-<b>l</b></dt> 
<dd>Stop playback after played stream</dd> 
<dt><b>q</b></dt> 
<dd>Quit the program</dd>
</dl> <h3>Third party plugins</h3>
<p>Following shortcuts are used by third party plugins, generally for DVD navigation:</p>
<dl> 
<dt><b>&lt;KeyPad Up&gt;</b></dt> 
<dd>Up event.</dd> 
<dt><b>&lt;KeyPad Down&gt;</b></dt> 
<dd>Down event.</dd> 
<dt><b>&lt;KeyPad Left&gt;</b></dt> 
<dd>Left event.</dd> 
<dt><b>&lt;KeyPad Right&gt;</b></dt> 
<dd>Right event.</dd> 
<dt><b>&lt;KeyPad Prior&gt;</b></dt> 
<dd>Prior event.</dd> 
<dt><b>&lt;KeyPad Next&gt;</b></dt> 
<dd>Next event.</dd> 
<dt><b>&lt;KeyPad End&gt;</b></dt> 
<dd>Previous angle event.</dd> 
<dt><b>&lt;KeyPad Home&gt;</b></dt> 
<dd>Next angle event.</dd> 
<dt><b>&lt;KeyPad Enter&gt;</b></dt> 
<dd>Select event  </dd>
</dl> <h3>Synchronization fine tuning</h3>
<p>Some streams have bad timestamps, so synchronization fails. This can be tweaked using these keys:</p>
<dl> 
<dt>n</dt> 
<dd>press if video lags behind audio</dd> 
<dt>m</dt> 
<dd>press if video runs ahead of audio</dd> 
<dt><b>&lt;home&gt;</b></dt> 
<dd>press to reset audio/video offset to <b>0</b>, so stream timestamps are unchanged.  </dd>
</dl> <h3>Subtitle synchronization</h3>
<p>You can adjust subtitle synchronization by using these keys:</p>
<dl> 
<dt>M / N</dt> 

</dl> <h3>Numeric Input</h3>
<p>You can specify a numeric argument to be applied to a command typing in a number and then entering a function key. For example entering &quot;99/&quot;, that is, the number-9 key twice and then the slash key, you should seek 99% of the current stream.</p>
<p>The new VCD/SVCD plugin allows some numeric input. Entering a number followed by the &quot;Select event&quot; (by default the keypad enter), one can go to a specific &quot;Chapter&quot; (track or entry) or selection number. As this is a relatively new feature, perhaps over time more plugins will make use of numeric selection.</p>
<p>Other commands that can be numeric prefaced by a numeric argument are next/previous MRL (<b>MRL_NEXT</b>, <b>MRL_PRIOR</b>), next/previous subtitle (<b>SPU_NEXT</b>, <b>SPU_PRIOR</b>), and next/previous audio channel (<b>AUDIOCHAN_NEXT</b>, <b>AUDIOCHAN_PRIOR</b>). With a numeric prefix, it is as though one entered that command the number of times. Here, the argument 0, since it would otherwise meaningless, is interpreted here to be 1 instead.</p>
<p>Admittedly the use of numeric input here is of limited value. Over time perhaps more useful commands like specifying a specific or absolute MRL, subtitle or audio channel number will be implemented.</p>
 <h2>FILES</h2>
<dl> 
<dt>~/.xine/config</dt> 
<dd>Main config file</dd> 
<dt>~/.xine/keymap</dt> 
<dd>Key bindings for xine-ui</dd> 
<dt>~/.xine/passwd</dt> 
<dd>Passwords file xine-ui</dd> 
<dt>~/.xine/xinerc</dt> 
<dd>Additional command line arguments <br/> Each line specifies an additional command line argument (one argument per line): <pre>--geometry 720x576+0+0
--network
-s DVD
-p</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xine-remote/">xine-remote</a></b>(1) <br/> <b><a href="/docs/linux/man/5-xine/">xine</a></b>(5) for details of the MRL syntax</p>
<p>The programs are documented fully on the xine home page: <a href="http://www.xine-project.org/"><i>http://www.xine-project.org/</i></a></p> <h2>AUTHOR</h2>
<p>This manual page was written by Siggi Langauf &lt;siggi@debian.org&gt;, for the xine project. Lots of additions by Guenter Bartsch &lt;guenter@users.sourceforge.net&gt;, Daniel Caujolle-Bert &lt;f1rmb@users.sourceforge.net&gt;, Rocky Bernstein &lt;rocky@panix.com&gt;, and Philipp Hahn &lt;pmhahn@users.sourceforge.net&gt;.</p>
