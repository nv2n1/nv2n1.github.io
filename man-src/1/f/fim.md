---
title: "fim(1)"
name: "fim"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fim/"
description: "fim – Fbi (linux framebuffer imageviewer) IMproved, an universal image viewer"
---

<p>fim – <b>F</b>bi (linux <b>f</b>rame<b>b</b>uffer <b>i</b>mageviewer) <b>IM</b>proved, an universal image viewer</p> <h2>SYNOPSIS</h2>
<pre><code>fim [{options}] [--] {imagepath} [{imagepaths}]
fim --output-device [fb|sdl|gtk|ca|aa|dumb][={gfxopts}]
... | fim [{options}] [--] [{imagepaths}] -
fim [{options}] [--] [{files}] - &lt; {file_name_list_text_file}
fim --image-from-stdin [{options}] &lt; {imagefile}
fim --script-from-stdin [{options}] &lt; {scriptfile}
fim --help[=s|d|l|m] [{help-item} ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>fim</b> is a `swiss army knife' for displaying image files. It is capable of displaying image files using different graphical devices while offering a uniform look and feel. Key bindings are customizable and specified in an initialization file. Interaction with standard input and output is possible, especially in shell scripts. An internal scripting language specialized for image viewing allows image navigation, scaling, manipulation of internal variables, command aliases, and Vim-like autocommands. The internal language can be interacted with via a command line mode capable of autocompletion and history (the readline mode). Further features are display of EXIF tags, JPEG comments, EXIF rotation/orientation, load of &quot;description files&quot;, faster load via image caching, command recording, and much more.</p>
<p>As a default, <b>fim</b> displays the specified file(s) on the detected, most convenient graphical device. This can be with SDL if running under X, an ASCII-art driver (aalib or libcaca) if running behind ssh without X forwarding, or the linux framebuffer device. Graphical file formats BMP, PCX are supported natively, while JPEG, PNG, GIF, TIFF, PPM, PGM, PBM, QOI, AVIF, WEBP are supported via third party libraries. Further formats are supported via external converters. For XCF (Gimp's) images, 'xcftopnm' or 'xcf2pnm' is used. For FIG vectorial images, 'fig2dev' is used. For DIA vectorial images, 'dia' is used. For NEF raw camera images, 'dcraw' is used. For SVG vectorial images, 'inkscape' is used. For other formats ImageMagick's 'convert' is used. The converter is given 15 seconds for the conversion before a timeout.</p>

<p>If <i>{imagepath}</i> is a file, its format is guessed not by its name but by its contents. See the <b>_file_loader</b> variable to change this default.</p>

<p>If <i>{imagepath}</i> is a directory, load files of supported formats contained there. If <i>{imagepath}</i> contains a trailing slash (/), it is treated as a directory; otherwise that is checked via <b><a href="/docs/linux/man/2-stat/">stat</a>(2)</b>. To change this default, see description of the <b>_pushdir_re</b> variable and the <b>--no-stat-push</b> and <b>--recursive</b> options.</p>
<p>This man page describes <b>fim</b> command line options and usage. See man <i>fimrc</i>(5) for a full specification of the <b>fim</b> language, commands, keysyms, autocommands, variables, aliases, examples for a configuration file and readline usage samples.</p>
 <h2>USAGE</h2>
<p>You may invoke <b>fim</b> from an interactive shell and control it with the keyboard, as you would do with any image viewer with reasonable key bindings.</p>
<p><b>fim</b> is keyboard oriented: there are no user menus or buttons available. If you need some feature or setting which is not accessible from the default keyboard configuration, you probably need a custom configuration or simply need to type a custom command. For these, you can use the internal command and configuration language.</p>
<p>See options <b>--read-from-stdin</b>, <b>--script-from-stdin</b>, and <b>--image-from-stdin</b> for more script-oriented usages.</p>
<p>The full commands specification is also accessible at runtime using the internal help system (typing :help).</p>

 <h2>OPTIONS</h2>
<p>Accepted command line <b></b><i>{options}</i><i>:</i></p>
<dl> 
<dt><b>--</b></dt> 
<dd>Treat arguments after <b>--</b> as filenames. Treat arguments before <b>--</b> as command line options if these begin with <b>-</b>, and as filenames otherwise.  </dd> 
<dt><b>-a</b>, <b>--autozoom</b></dt> 
<dd>Enable autozoom. Automagically pick a reasonable zoom factor when displaying a new image (as in <b>fbi</b>).</dd> 
<dt><b>-b[24|1]</b>, <b>--binary[=24|1]</b></dt> 
<dd>Display contents of binary files (of any filetype) as these were raw 24 or 1 bits per pixel pixelmaps. The width of this image will not exceed the value of the <b>_preferred_rendering_width</b> variable. Regard this as an easter bunny option.  </dd> 
<dt><b>--as-text</b></dt> 
<dd>Display contents of files (of any filetype) as these were text. The width of this image will not exceed the value of the <b>_preferred_rendering_width</b> variable. Non-printable characters are then displayed as &quot; &quot;. Regard this as another easter bunny option.  </dd> 
<dt><b>--cd-and-readdir</b></dt> 
<dd>Step in the directory of the first file to be loaded, push other files from that directory, and jump back to the first file. Useful when invoking from a desktop environment.</dd> 
<dt><b>-c </b><i>{commands}</i><i>, </i><b>--execute-commands </b><i>{commands}</i><i></i></dt> 
<dd>Execute <i>{commands}</i> after reading the initialization file, just before entering the interactive mode. No semicolon (<b>;</b>) is required at the end of <i>{commands}</i>. Do not forget quoting <i>{commands}</i> in a manner suitable to your shell. So -c next is fine as it is. A more complicated example, with quotings: -c '*2;2pan_up;display;while(1){align &quot;bottom&quot;;sleep &quot;1&quot; ; align &quot;top&quot;}' (with the single quotes) tells fim to: double the displayed image size, pan twice up, display the image, and finally do an endless loop consisting of bottom and top aligning, alternated.  </dd> 
<dt><b>-C </b><i>{commands}</i><i>, </i><b>--execute-commands-early </b><i>{commands}</i><i></i></dt> 
<dd>Similar to the <b>--execute-commands</b> option, but execute <i>{commands}</i> earlier, just before reading the initialization file. If <i>{commands}</i> takes the special 'early' form <i>=var=val</i>, it assigns value <i>val</i> to variable <i>var</i> immediately, before the interpreter is started, and with no value quoting needed. <p>For example, -C '<b>_scale_style</b>=&quot; &quot;' starts fim no auto-scaling; the equivalent early form is: -C '=<b>_scale_style</b>= '.</p>   </dd> 
<dt><b>-d </b><i>{fbdev}</i><i>, </i><b>--device </b><i>{fbdev}</i><i></i></dt> 
<dd>Framebuffer device to use. Default is the one your vc is mapped to (as in fbi).</dd> 
<dt><b>--dump-reference-help[=man]</b></dt> 
<dd>Dump to stdout language reference help and quit.</dd> 
<dt><b>--dump-default-fimrc</b></dt> 
<dd>Dump default configuration (the one hardcoded in the fim executable) to standard output and quit.</dd> 
<dt><b>-E </b><i>{scriptfile}</i><i>, </i><b>--execute-script </b><i>{scriptfile}</i><i></i></dt> 
<dd>Execute <i>{scriptfile}</i> after the default initialization file is read, and before executing <b>--execute-commands</b> commands.</dd> 
<dt><b>-f </b><i>{fimrc}</i><i>, </i><b>--etc-fimrc </b><i>{fimrc}</i><i></i></dt> 
<dd>Specify an alternative system-wide initialization file (default: /usr/local/etc/fimrc), to be read prior to any other configuration file. See also <b>--no-etc-fimrc-file</b>.  </dd> 
<dt><b>-F </b><i>{commands}</i><i>, </i><b>--final-commands </b><i>{commands}</i><i></i></dt> 
<dd>Similar to the <b>--execute-commands</b> option, but execute <i>{commands}</i> after exiting the interactive mode, just before terminating the program.</dd> 
<dt><b>-h[s|d|l|m]</b>, <b>--help[=s|d|l|m]</b></dt> 
<dd>Print program invocation help, and exit. Depending on the option, output can be: short, descriptive, long from man, or complete man. For each further argument <i>{help-item}</i> passed to <b>fim</b>, an individual help message is shown. If <i>{help-item}</i> starts with a /, it is treated as a search string (not a regexp, though).</dd> 
<dt><b>-k </b><i>{keysym}</i><i>, </i><b>--keysym-press </b><i>{keysym}</i><i></i></dt> 
<dd>Execute any command bound (via the bind command) to a specified keysym at startup. A keysym can be prefixed by a repetition count number. You can specify the option multiple times to simulate multiple keystrokes. Presses entered via <b>--keysym-press</b> are processed with the same priority as those entered via <b>--chars-press</b>, that is, as they appear. See man <i>fimrc</i>(5) for a list of keysyms and the use of bind.</dd> 
<dt><b>-K </b><i>{chars}</i><i>, </i><b>--chars-press </b><i>{chars}</i><i></i></dt> 
<dd>Input one or more keyboard characters at program startup (simulate keyboard presses). This option can be specified multiple times. Each additional time (or if the string is empty), a press of Enter (ASCII code 0x0D) key is prepended. Examples: -K '' simulates press of an Enter; -K ':next;' activates the command line and enter &quot;next;&quot; without executing it; -K &quot;:next;&quot; -K &quot;next&quot; executes &quot;next&quot;, stays in the command line and enter keys &quot;next&quot;; -K &quot;:next;&quot; -K &quot;&quot; -K &quot;next&quot; executes &quot;next&quot;, leaves the command line, and executes in sequence any command bound to keys 'n', 'e', 'x', 't'. Presses entered via <b>--chars-press</b> are processed with the same priority as those entered via <b>--keysym-press</b>, that is, as they appear.</dd> 
<dt><b>-D </b><i>{filename}</i><i>, </i><b>--load-image-descriptions-file </b><i>{filename}</i><i></i></dt> 
<dd>Load image descriptions from file <i>{filename}</i>. Each line begins with the basename of an image file, followed by a Tab character (or a different character if specified via <b>--image-descriptions-file-separator</b>), then the description text. The description text is copied into the <b>i:_comment</b> variable of the image at load time, overriding the comment possibly loaded from the file (e.g. JPEG, PNG or TIFF comment). If a '@' followed by an identifier <i>{identifier}</i> is encountered, and i:<i>{var}</i> is set, its value is substituted here. If &quot;@#&quot; is encountered, the remainder of the description line is ignored. Special comment lines like &quot;#!fim:<i>{var}</i>=<i>{val}</i>&quot; lead i:<i>{var}</i> to be assigned value <i>{val}</i> (unquoted) at image loading time (cached variable), unless <i>{var}</i> starts with an underscore ('_'). Special comment lines like &quot;#!fim:@<i>{var}</i>=<i>{val}</i>&quot; create a variable <i>{var}</i> that are only valid in expanding @<i>{var}</i> in comments. Special comment lines like &quot;#!fim:<i>{var}</i>@=<i>{val}</i>&quot; or &quot;#!fim:@<i>{var}</i>@=<i>{val}</i> (notice @ before =) also expand whatever @<i>{identifier}</i> encountered in <i>{val}</i> . Special comment lines like &quot;#!fim:+=<i>{val}</i>&quot; add <i>{val}</i> to current description. Special comment lines like &quot;#!fim:^=<i>{val}</i>&quot; set <i>{val}</i> to be the base of each description. Special comment lines like &quot;#!fim:!=&quot; reset all cached variables. Special comment lines like &quot;#!fim:/=<i>{dir}</i>&quot; prepend <i>{dir}</i> to each file's basename. Special comment lines like &quot;#!fim:\=<i>{dir}</i>&quot; prepend <i>{dir}</i> to each file's name. Special description text (to be associated to an image) begins with markers: with &quot;#!fim:=&quot;, the last description line is reused; with &quot;#!fim:+&quot;, what follows is appended to the last description line; with &quot;#!fim:^&quot;, what follows is prepended to the last description line; with &quot;#!fim:s/<i>{f}</i>/<i>{t}</i>&quot;, the last description line is used and substituted substring <i>{t}</i> to occurrences of substring <i>{f}</i> (<i>{f}</i> and <i>{t}</i> cannot contain newlines or a '/'). If <i>{val}</i> is empty that variable is unset. These variables are stored also in an internal index used by the limit command. This option sets <b>_caption_over_image</b>=2, so that a caption is displayed over the image. A description file beginning with &quot;#!fim:desc&quot; can be loaded without specifying this switch.</dd> 
<dt><b>-S </b><i>{sepchar}</i><i>, </i><b>--image-descriptions-file-separator </b><i>{sepchar}</i><i></i></dt> 
<dd>A character to be used as a separator between the filename and the description part of lines specified just before a --load-image-descriptions-file.</dd> 
<dt><b>-i</b>, <b>--image-from-stdin</b></dt> 
<dd>Read one single image from the standard input (the image data, not the filename). May not work with all supported file formats. In the image list, this image takes the special name &quot;&lt;STDIN&gt;&quot;.  </dd> 
<dt><b>--mark-from-image-descriptions-file </b><i>{filename}</i><i></i></dt> 
<dd>Set those files specified in <i>{filename}</i> (see --load-image-descriptions-file for the file format) as marked (see the list command).  </dd> 
<dt><b>-m </b><i>{vmode}</i><i>, </i><b>--mode </b><i>{vmode}</i><i></i></dt> 
<dd>Name of the video mode to use video mode (must be listed in /etc/fb.modes). Default is not to change the video mode. In the past, the XF86 config file (/etc/X11/XF86Config) used to contain Modeline information, which could be fed to the modeline2fb perl script (distributed with fbset). On many modern xorg based systems, there is no direct way to obtain a fb.modes file from the xorg.conf file. So instead one could obtain useful fb.modes info by using the (fbmodes (no man page AFAIK)) tool, written by bisqwit. An unsupported mode should make fim exit with failure. But it is possible the kernel could trick fim and set a supported mode automatically, thus ignoring the user set mode.</dd> 
<dt><b>-N</b>, <b>--no-rc-file</b></dt> 
<dd>No personal initialization file is read (default is ~/.fimrc) at startup.</dd> 
<dt><b>--no-etc-fimrc-file</b></dt> 
<dd>No system-wide initialization file is read (default is /usr/local/etc/fimrc) at startup. See also <b>--etc-fimrc</b>.  </dd> 
<dt><b>--no-internal-config</b></dt> 
<dd>No internal default configuration at startup (uses internal variable <b>_no_default_configuration</b>). Will only provide a minimal working configuration.</dd> 
<dt><b>--no-commandline</b></dt> 
<dd>With internal command line mode disabled.</dd> 
<dt><b>--no-history-save</b></dt> 
<dd>Do not save execution history at finalization (uses internal variable <b>_save_fim_history</b>).</dd> 
<dt><b>--no-history-load</b></dt> 
<dd>Do not load execution history at startup.</dd> 
<dt><b>--no-history</b></dt> 
<dd>Do not load or save execution history at startup.</dd> 
<dt><b>-p</b>, <b>--script-from-stdin</b></dt> 
<dd>Read commands from stdin before entering in interactive mode.</dd> 
<dt><b>-o [fb|sdl|gtk|ca|aa|dumb][=</b><i>{gfxopts}</i>]<i>, </i><b>--output-device [fb|sdl|gtk|ca|aa|dumb][=</b><i>{gfxopts}</i>]<i></i></dt> 
<dd>Use the specified <b>device</b> (one among fb|sdl|gtk|ca|aa|dumb) as fim video output device, overriding automatic checks. If the <b>device</b> is empty and followed by <i>{gfxopts}</i>, it will be selected automatically. The available devices depend on the current environment and on the configuration and compilation options. You can get the list of available output devices issuing <b>fim --version</b>. The possible values to <i>{gfxopts}</i> that we describe here can also be passed as &quot;display 'reinit' <i>{gfxopts}</i>&quot; -- see man <i>fimrc</i> for this. The device name with options (perhaps with modifications due to auto-detection) is stored in variable <b>_device_string</b>. The <b>fb</b> option selects the Linux framebuffer. Presence of <i>{gfxopts}</i> with value <b>'S'</b> (e.g. '<b>fb=S</b>') makes framebuffer initialization more picky: it does not tolerate running in a screen session. The <b>ca</b> option (coloured ASCII-art) can be specified as <b>ca</b><b>[={['w']['h']['H']['d:'DITHERMODE]}] </b>; if supplied, <b>'w'</b> selects windowed mode, provided libcaca is running under X; by default (or with <b>'W'</b>), windowed mode is being turned off internally during initialization by unsetting the DISPLAY environment variable. If <b>'d:'</b> is present, the <b>DITHERMODE</b> following it will be passed as dither algorithm string (alternatively, it can be a non-negative number, too). The <b>aa</b> (monochrome ASCII-art) option can be specified as <b>aa[={['w'|'W']}]</b>; if supplied, <b>'w'</b> selects windowed mode, provided aalib is running under X; by default (or with <b>'W'</b>), windowed mode is being turned off internally during initialization by unsetting the DISPLAY environment variable. Please note that the readline (internal command line) functionality in <b>ca</b> and <b>aa</b> modes is limited. If the graphical windowed mode is <b>sdl</b> or <b>gtk</b> it can be followed by <b> ={['w']['m']['r']['h']['W']['M']['R']['H'][width[:height]]['%']}</b>, where <b>width</b> and <b>height</b> are integer numbers specifying the desired resolution (if <b>height</b> not specified, it takes the value of <b>width</b>); the <b>'w'</b> character requests windowed mode (instead of <b>'W'</b> for fullscreen); the <b>'m'</b> character requests mouse pointer display; the <b>'h'</b> character requests help grid map draw (can be repeated for variants); the <b>'r'</b> character requests support for window resize; the <b>'%'</b> character requests to treat <b>width</b> and <b>height</b> as percentage of possible window resolution. The same letters uppercase request explicit negation of the mentioned features. Additionally, in <b>gtk</b> mode: <b>'b'</b> hides the menu bar, <b>'e'</b> starts with empty menus, <b>'f'</b> rebuilds the menus, and <b>'D'</b> removes the menus. <b>Note</b>: the <b>gtk</b> mode is a recent addition and may have defects. The <b>sdl</b> mode works best with libsdl-2; libsdl-1.2 support is being discontinued. <br/> The <b>imlib2</b> option requests imlib2 and is unfinished: do not use it. <br/> The <b>dumb</b> test mode is there only for test purposes and is not interactive.  </dd> 
<dt><b>--offset </b><i>{bytes-offset[{:upper-offset}|{+offset-range}]}</i><i></i></dt> 
<dd>Use the specified <i>offset</i> (in bytes) for opening the specified files. If <i>:upper-offset</i> is specified, further bytes until <i>upper-offset</i> are probed. If <i>+offset-range</i> is specified instead, that many additional bytes are to be probed. Use this option to search damaged file systems for image files. Appending a modifier among 'K','M','G' (case irrelevant) to an offset number changes the unit to be respectively 2^10, 2^20, or 2^30 bytes.</dd> 
<dt><b>--pread-cmd </b><i>{cmd-filter-pipeline}</i><i></i></dt> 
<dd>Specify a shell command with <i>{cmd-filter-pipeline}</i>. If the current filename matches &quot;^[/A-Za-z0-9_.][/A-Za-z0-9_.-]*$&quot;, it is be substituted to any occurrence of '{}'. The resulting command output is assumed to be file data, which is read, decoded, and displayed. This works by setting the internal <b>_pread_cmd</b> variable (empty by default).</dd> 
<dt><b>-P</b>, <b>--text-reading</b></dt> 
<dd>Enable textreading mode. This has the effect that fim displays images scaled to the width of the screen, and aligned to the top. If the images you are watching are text pages, all you have to do to get the next piece of text is to press space (in the default key configuration, of course).</dd> 
<dt><b>-s </b><i>{value}</i><i>, </i><b>--scroll </b><i>{value}</i><i></i></dt> 
<dd>Set scroll steps for internal variable <b>_steps</b> (default is &quot;20%&quot;).</dd> 
<dt><b>--slideshow </b><i>{number}</i><i></i></dt> 
<dd>Interruptible slideshow mode. Wait for <i>{number}</i> of seconds (can have a decimal part, and is assigned to the _slideshow_sleep_time variable) after each image. Implemented by executing reload; i:fresh=1; while(_fileindex &lt;= _filelistlen-_loop_only_once){sleep _slideshow_sleep_time; next;} _loop_only_once=0; sleep _slideshow_sleep_time; as a first command. Can be interrupted by : or Esc. The other keys execute accordingly to their function but do not interrupt the slideshow. Like in fbi, this cycles forever, unless <b>--once</b> is specified.</dd> 
<dt><b>--sanity-check</b></dt> 
<dd>Perform a quick sanity check, just after the initialization, and terminate.</dd> 
<dt><b>-t</b>, <b>--no-framebuffer</b></dt> 
<dd><b>fim</b> Use an ASCII Art driver. If present, use either of libcaca (coloured), or aalib (monochrome). For more, see (man fimrc), (info aalib) or (apropos caca)). If no ASCII Art driver had been enabled at compile time, fim does not display any image at all.</dd> 
<dt><b>-T </b><i>{terminal}</i><i>, </i><b>--vt </b><i>{terminal}</i><i></i></dt> 
<dd>The <i>{terminal}</i> is to be used as virtual terminal device file (as in fbi). See (chvt (1)), (openvt (1)) for more info about this. Use (con2fb (1)) to map a terminal to a framebuffer device.  </dd> 
<dt><b>--reverse</b></dt> 
<dd>Reverse files list before browsing (can be combined with the other sorting options).</dd> 
<dt><b>--sort</b></dt> 
<dd>Sort files list before browsing according to full filename.</dd> 
<dt><b>--sort-basename</b></dt> 
<dd>Sort files list before browsing according to file basename's.</dd> 
<dt><b>--sort-mtime</b></dt> 
<dd>Sort files list before browsing according to file modification time.</dd> 
<dt><b>--sort-fsize</b></dt> 
<dd>Sort files list before browsing according to file size.</dd> 
<dt><b>-u</b>, <b>--random</b></dt> 
<dd>Randomly shuffle the files list before browsing (seed depending on time() function).</dd> 
<dt><b>--random-no-seed</b></dt> 
<dd>Pseudo-random shuffle the files list before browsing (no seeding).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose: show status bar.</dd> 
<dt><b>--verbose-load</b></dt> 
<dd>Load files verbosely (repeat option to increase verbosity).</dd> 
<dt><b>--verbose-font-load</b></dt> 
<dd>Load font verbosely (sets <b>_fbfont_verbosity</b>).</dd> 
<dt><b>--verbose-interpreter</b></dt> 
<dd>Execute interpreter verbosely (Sets immediately <b>_debug_commands</b>=&quot;ackCm&quot; if specified once, <b>_debug_commands</b>=&quot;ackCmmi&quot; if specified twice).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print to stdout program version, compile flags, enabled features, linked libraries information, supported filetypes/file loaders, and then exit.</dd> 
<dt><b>-w</b>, <b>--autowidth</b></dt> 
<dd>Scale the image according to the screen width.</dd> 
<dt><b>-=</b>, <b>--no-auto-scale</b></dt> 
<dd>Do not scale the images after loading (sets '<b>_scale_style</b>=&quot; &quot;';).</dd> 
<dt><b>--autowindow</b></dt> 
<dd>Resize the window size (if supported by the video mode) to the image size. Don't use this with other image scaling options.</dd> 
<dt><b>--no-stat-push</b></dt> 
<dd>Sets <b>_push_checks</b>=0 before initialization, thus disabling file/dir existence checks with <a href="/docs/linux/man/2-stat/">stat</a>(2) at push push time (and speeding up startup).</dd> 
<dt><b>-H</b>, <b>--autoheight</b></dt> 
<dd>Scale the image according to the screen height.</dd> 
<dt><b>-W </b><i>{scriptfile}</i><i>, </i><b>--write-scriptout </b><i>{scriptfile}</i><i></i></dt> 
<dd>All the characters that you type are recorded in the file <i>{scriptfile}</i>, until you exit <b>fim</b>. This is useful if you want to create a script file to be used with &quot;fim -c&quot; or &quot;:exec&quot; (analogous to Vim's -s and &quot;:source!&quot;). If the <i>{scriptfile}</i> file exists, it is not touched (as in Vim's -w).</dd> 
<dt><b>-L </b><i>{fileslistfile}</i><i>, </i><b>--read-from-file </b><i>{fileslistfile}</i><i></i></dt> 
<dd>Read file list from a file: each line one file to load (similar to <b>--read-from-stdin</b>; use <b>--read-from-stdin-elds</b> to control line breaking).   </dd> 
<dt><b> -, </b><b>--read-from-stdin</b></dt> 
<dd>Read file list from stdin: each line one file to load; use with --read-from-stdin-elds to control line breaking). <p>Note that these three standard input reading functionalities (-i,-p and -) conflict : if two or more of them occur in fim invocation, fim exits with an error and warn about the ambiguity.</p> <p>See the section <b>INVOCATION EXAMPLES</b> below to read some useful (and unique) ways of employing fim.</p>  </dd> 
<dt><b>--read-from-stdin-elds </b><i>{delimiter-char}</i><i></i></dt> 
<dd>Specify an endline delimiter character for breaking lines read via -/--read-from-stdin/--read-from-file (which shall be specified after this). Line text before the delimiter are be treated as names of files to load; the text after is ignored. This is also useful e.g. to load description files (see --load-image-descriptions-file) as filename list files. Default is the newline character (0x0A); to specify an ASCII NUL byte (0x00) use ''.  </dd> 
<dt><b>-A</b>, <b>--autotop</b></dt> 
<dd>Align images to the top border (by setting '<b>_autotop</b>=1' after initialization).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet execution mode. Sets _display_status=0;_display_busy=0;.  </dd> 
<dt><b>-r </b><i>{{width:height}|'fullscreen'}</i><i>, </i><b>--resolution </b><i>{{width:height}|'fullscreen'}</i><i></i></dt> 
<dd>Set resolution specification in pixels dimensions. Supported only by GTK and SDL. Will be appended to the argument to --output-device. Shorthand value 'fullscreen' is translated as 'W'.</dd> 
<dt><b>-R[</b><i>{exp}</i>]<i>, </i><b>--recursive[=</b><i>{exp}</i>]<i></i></dt> 
<dd>Push files/directories to the files list recursively. The expression in variable <b>_pushdir_re</b> (default: &quot;.(JPG|PNG|GIF|BMP|TIFF|TIF|JPEG|JFIF|PPM|PGM|PBM|PCX|QOI|AVIF|WEBP)$&quot;) lists extensions of filenames which are loaded in the list. You can overwrite its value by optionally passing an expression <i>{exp}</i> here as argument. If starting with '+' or '|', the expression following is to be appended to it.</dd> 
<dt><b>-X</b>, <b>--no-pipe-load</b></dt> 
<dd>Do not load via external converter programs: only use built-in file decoders.</dd> 
<dt><b>-B</b>, <b>--background-recursive</b></dt> 
<dd>Push files/directories to the files list recursively, in background during program execution. Any sorting options are ignored. Experimental feature, unfinished.</dd> 
<dt><b>--load-shadow-directory </b><i>{dirname}</i><i></i></dt> 
<dd>Add <i>{dirname}</i> to the shadow directory list. Then 'scale &quot;shadow&quot;' temporarily substitutes the image being displayed with that of the first same-named file located under a shadow directory. Useful to browse low-res images, but still being able to quickly view the hi-res original residing in a shadow directory. This works as intended as long as unique filenames are involved.</dd> 
<dt><b>-/ </b><i>{pattern}</i><i>, </i><b>--/ </b><i>{pattern}</i><i></i></dt> 
<dd>After startup jump to pattern; short for -c '/' <i>{pattern}</i>.</dd> 
<dt><b>--// </b><i>{pattern}</i><i></i></dt> 
<dd>After startup jump to pattern; as -c '/'<i>{pattern}</i> but with search on the full path (with <b>_re_search_opts=&quot;f&quot;</b>).</dd> 
<dt><b>-1</b>, <b>--once</b></dt> 
<dd>If running --slideshow, loop only once (as in fbi).  </dd>
</dl> <h2>PROGRAM RETURN STATUS</h2>
<p>The program return status is 0 on correct operation; 252 on unsupported device specification; 248 on bad input; 255 on a generic error; 42 on a signal-triggered program exit; or a different value in case of an another error. <br/> The return status may be controlled by the use of the quit command.</p> <h2>COMMON KEYS AND COMMANDS</h2>
<pre>The following keys and commands are default hardcoded in the minimal configuration. These are working by default before any configuration file loading, and before the hardcoded config loading (see variable <b>_fim_default_config_file_contents</b>).
 n    goto '+1f'
 p    goto '-1f'
 +    scale '+'
 -    scale '-'
 h    pan 'left'
 l    pan 'right'
 k    pan 'up-'
 j    pan 'down+'
 q    quit
You can type a number before a command binding to iterate the assigned command:
3k    3pan 'up-'
:       enter command line mode (here one can use readline bindings as C-r, C-s, M-b, M-f, ...)
:<i>{number}</i>       jump to <i>{number}</i>^th image in the list
:^	        jump to first image in the list
:$	        jump to last image in the list
:*<i>{factor}</i>      scale the image by <i>{factor}</i>
:<i>{scale}</i>%       scale the image to the desired <i>{scale}</i>
:+<i>{scale}</i>%       scale the image up to the desired percentage <i>{scale}</i> (relatively to the original)
:-<i>{scale}</i>%       scale the image down to the desired percentage <i>{scale}</i> (relatively to the original)
/<i>{regexp}</i>		 entering the pattern <i>{regexp}</i> (with '/') makes fim jump to the next image whose filename matches <i>{regexp}</i>
/*.png$		 entering this pattern (with '/') makes fim jump to the next image whose filename ends with 'png'
/png		 a shortcut for '/.*png.*'
2,4 stdout '{}'	print three filenames to standard output.
!<i>{syscmd}</i>		executes the <i>{syscmd}</i> quoted string as an argument to the  &quot;system&quot; fim command.
You can visualize all of the default bindings invoking fim --dump-default-fimrc | grep bind .
You can visualize all of the default aliases invoking fim  --dump-default-fimrc | grep alias .
</pre>
<p>The Return vs. Space key thing can be used to create a file list while reviewing the images and use the list for batch processing later on.</p>
<p>All of the key bindings are reconfigurable; see the default <b>fimrc</b> file for examples on this, or read the complete manual: the FIM.TXT file distributed with fim.</p> <h2>AFFECTING ENVIRONMENT VARIABLES</h2>
<pre>FBFONT		(just like in fbi) a Linux consolefont font file.
If using a gzipped font file, the zcat program is used to uncompress it (via <b>execvp(3)</b>).
If FBFONT is unset, the following files are probed and the first existing one is selected:
/usr/share/kbd/consolefonts/cp866-8x16.psf.gz
/usr/share/consolefonts/Uni3-TerminusBoldVGA14.psf.gz
/usr/lib/kbd/consolefonts/lat9-16.psf.gz
/usr/share/consolefonts/lat1-16.psf
/usr/share/consolefonts/lat1-16.psf.gz
/usr/share/consolefonts/lat1-16.psfu.gz
/usr/share/kbd/consolefonts/lat1-16.psf
/usr/share/kbd/consolefonts/lat1-16.psf.gz
/usr/share/kbd/consolefonts/lat1-16.psfu.gz
/usr/lib/kbd/consolefonts/lat1-16.psf
/usr/lib/kbd/consolefonts/lat1-16.psf.gz
/usr/lib/kbd/consolefonts/lat1-16.psfu.gz
/lib/kbd/consolefonts/lat1-16.psf
/lib/kbd/consolefonts/lat1-16.psf.gz
/lib/kbd/consolefonts/lat1-16.psfu.gz
/lib/kbd/consolefonts/Lat2-VGA14.psf.gz
/lib/kbd/consolefonts/Lat2-VGA16.psf.gz
/lib/kbd/consolefonts/Lat2-VGA8.psf.gz
/lib/kbd/consolefonts/Uni2-VGA16.psf.gz
/usr/share/consolefonts/default8x16.psf.gz
/usr/share/consolefonts/default8x9.psf.gz
/usr/share/consolefonts/Lat15-Fixed16.psf.gz
/usr/share/consolefonts/default.psf.gz
fim://
If the special fim:// string is specified, a hardcoded font is used.
FBGAMMA		(just like in fbi) gamma correction (applies to dithered 8 bit mode only). Default is 1.0.
FRAMEBUFFER	(just like in fbi) user set framebuffer device file (applies only to the fb mode).
If unset, fim probes for /dev/fb0.
TERM		(only in fim) influences the output device selection algorithm, especially if $TERM==&quot;screen&quot;.
SSH_TTY	if set and no output device specified, assume we're over <b>ssh</b>, and give precedence to ca, then aa (if present).
TERMUX_VERSION	if set and no output device specified, assume we're over <b>termux</b>, and give precedence to ca, then aa (if present).
WAYLAND_DISPLAY	if set and no output device specified, assume we're over <b>Wayland</b>, and give precedence to gtk, then sdl, then ca, then aa (if present).
DISPLAY	If this variable is set, then the gtk driver has precedence, then sdl.</pre> <h2>COMMON PROBLEMS</h2>
<p><b>fim -o fb</b> needs read-write access to the framebuffer devices (/dev/fbN or /dev/fb/N), i.e you (our your admin) have to make sure fim can open the devices in rw mode. The IMHO most elegant way is to use pam_console (see /etc/security/console.perms) to chown the devices to the user logged in on the console. Another way is to create some group, chown the special files to that group and put the users which are allowed to use the framebuffer device into the group. You can also make the special files world writable, but be aware of the security implications this has. On a private box it might be fine to handle it this way through.</p>
<p>If using udev, you can edit: /etc/udev/permissions.d/50-udev.permissions and set these lines like here: <br/> # fb devices <br/> fb:root:root:0600 <br/> fb[0-9]*:root:root:0600 <br/> fb/*:root:root:0600</p>
<p><b>fim -o fb</b> also needs access to the linux console (i.e. /dev/ttyN) for sane console switch handling. That is obviously no problem for console logins, but any kind of pseudo tty (xterm, ssh, screen, ...) will <b>not</b> work.</p> <h2>INVOCATION EXAMPLES</h2>
<p><b>fim --help -R -B</b> <br/> # get help for options <b>-R</b> and <b>-B</b></p>
<p><b>fim media/</b> <br/> # load files from the directory <b>media/</b></p>
<p><b>fim -R media/ --sort</b> <br/> # open files found by recursive traversal of directory media, then sorting the list</p>
<p><b>find /mnt/media/ -name *.jpg | fim -</b> <br/> # read input files list from standard input</p>
<p><b>find /mnt/media/ -name *.jpg | shuf | fim -</b> <br/> # read input files list from standard input, randomly shuffled</p>
<p><b>cat script.fim | fim -p images/*</b> <br/> # read a script file <b>script.fim</b> from standard input before displaying files in the directory <b>images</b></p>
<p><b>scanimage ... | tee scan.ppm | fim -i</b> <br/> # read the image scanned from a flatbed scanner as soon as it is read</p>
<p><b>h5topng -x 1 -y 2 dataset.hdf -o /dev/stdout | fim -i</b> <br/> # visualize a slice from an HDF5 dataset file</p>
<p><b>fim * &gt; selection.txt</b> <br/> # output the file names marked interactively with the 'list &quot;mark&quot;' command in fim to a file</p>
<p><b>fim * | fim -</b> <br/> # output the file names marked with 'm' in fim to a second instance of fim, in which these could be marked again</p>
<p><b>fim</b> -c 'pread &quot;vgrabbj -d /dev/video0 -o png&quot;;reload' <br/> # display an image grabbed from a webcam</p>
<p><b>fim</b> -o aa -c 'pread &quot;vgrabbj -d /dev/video0 -o png&quot;;reload;system &quot;fbgrab&quot; &quot;asciime.png&quot;' <br/> <br/> # if running in framebuffer mode, saves a png screenshot with an ASCII rendering of an image grabbed from a webcam</p>
<p><b>fim</b> -c 'while(1){pread &quot;vgrabbj -d /dev/video0 -o png&quot;;reload;sleep 1;};'</p>
<p> <br/> # display a sequence of images grabbed from a webcam; circa 1 per second</p> <h2>NOTES</h2>
<p>This manual page is neither accurate nor complete. In particular, issues related to driver selection shall be described more accurately. Also the accurate sequence of autocommands execution, variables application is critical to understanding fim, and should be documented. The filename &quot;&lt;STDIN&gt;&quot; is reserved for images read from standard input (view this as a limitation), and thus handling files with such name may incur in limitations.</p> <h2>BUGS</h2>
<p><b>fim</b> has bugs. Please read the <b>BUGS</b> file shipped in the documentation directory to discover the known ones. There are also inconsistencies in the way the internal command line works across the different graphical devices.</p> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/share/doc/fim</b></dt> 
<dd>The directory with <b>fim</b> documentation files.</dd> 
<dt><b>/usr/local/etc/fimrc</b></dt> 
<dd>The system-wide <b>fim</b> initialization file (executed at startup, after executing the hardcoded configuration).</dd> 
<dt><b>~/.fimrc</b></dt> 
<dd>The personal <b>fim</b> initialization file (executed at startup, after the system-wide initialization file).</dd> 
<dt><b>~/.fim_history</b></dt> 
<dd>File where to load from or save command history. See (man <i>fimrc</i>(5), man <i><a href="/docs/linux/man/3-readline/">readline</a></i>(3)).</dd> 
<dt><b>~/.inputrc</b></dt> 
<dd>If <b>fim</b> is built with GNU readline support, it is susceptible to changes in the user set ~/.inputrc configuration file contents. For details, see (man <i><a href="/docs/linux/man/3-readline/">readline</a></i>(3)).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Other <b>fim</b> man pages: <i>fimgs</i>(1), <i>fimrc</i>(1). <br/> Conversion programs: <i><a href="/docs/linux/man/1-convert/">convert</a></i>(1), <i><a href="/docs/linux/man/1-dia/">dia</a></i>(1), <i>xcftopnm</i>(1), <i><a href="/docs/linux/man/1-fig2dev/">fig2dev</a></i>(1), <i><a href="/docs/linux/man/1-inkscape/">inkscape</a></i>(1). <br/> Related programs: <i>fbset</i>(1), <i>con2fb</i>(1), <i><a href="/docs/linux/man/1-vim/">vim</a></i>(1), <i><a href="/docs/linux/man/1-mutt/">mutt</a></i>(1), <i><a href="/docs/linux/man/1-exiftool/">exiftool</a></i>(1), <i>exiftags</i>(1), <i>exiftime</i>(1), <i>exifcom</i>(1), <i><a href="/docs/linux/man/1-fbi/">fbi</a></i>(1), <i>fbida</i>(1), <i><a href="/docs/linux/man/1-feh/">feh</a></i>(1), <i>qiv</i>(1), <i>sxiv</i>(1), <i>fbgrab</i>(1). <br/> Related documentation: <i><a href="/docs/linux/man/4-fbdev/">fbdev</a></i>(4), <i><a href="/docs/linux/man/4-vcs/">vcs</a></i>(4), <i>fb.modes</i>(8), <i><a href="/docs/linux/man/8-fbset/">fbset</a></i>(8), <i><a href="/docs/linux/man/8-setfont/">setfont</a></i>(8). <br/>
</p> <h2>AUTHOR</h2>
<pre>Michele Martone &lt;dezperado _CUT_ autistici _CUT_ org&gt; is the author of fim, &quot;Fbi IMproved&quot;. </pre> <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2007-2024 Michele Martone &lt;dezperado _CUT_ autistici _CUT_ org&gt; (author of fim)</pre>
<p>Copyright (C) 1999-2004 Gerd Hoffmann &lt;kraxel _CUT_ bytesex.org&gt; is the author of &quot;fbi&quot;, upon which <b>fim</b> was originally based.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
