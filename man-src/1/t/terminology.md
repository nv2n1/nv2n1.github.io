---
title: "terminology(1)"
name: "terminology"
section: "1"
letter: "t"
url: "/docs/linux/man/1-terminology/"
description: "Terminology – Terminal Emulator written with EFL (Enlightenment Foundation Libraries)."
---

<p>Terminology – Terminal Emulator written with EFL (Enlightenment Foundation Libraries).</p> <h2>SYNOPSIS</h2>
<pre><code>terminology [options]</code></pre><h2>DESCRIPTION</h2>
<p>This is an EFL terminal emulator with some extra bells and whistles. It has many features including split terminal support, support for tabs, preview icons for files and so on...</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e, --exec &lt;cmnd&gt;</b></dt> 
<dd>Specify command to execute. Defaults to <b>$SHELL</b> (or passwd shell or <b>/bin/sh</b>) When used along with <b>-S</b>/<b>--split</b>, each argument is used as a command for a split, leaving away the extra arguments. With 3 splits, one vertical, a command on the right, an horizontal split on the left with only a command on the bottom, the following arguments should be used: <b>--split v-h-- -e command1 $SHELL command2</b></dd> 
<dt><b>-d=CURRENT-DIRECTORY, --current-directory=CURRENT-DIRECTORY</b></dt> 
<dd>Change to directory for execution of terminal command. Type: STR.</dd> 
<dt><b>-t=THEME, --theme=THEME</b></dt> 
<dd>Use the named edje theme or path to theme file. Type: STR.</dd> 
<dt><b>-b=BACKGROUND, --background=BACKGROUND</b></dt> 
<dd>Use the named file as a background wallpaper for terminology. Type: STR.</dd> 
<dt><b>-g=GEOMETRY, --geometry=GEOMETRY</b></dt> 
<dd>Terminal geometry to use (eg <b>80x24</b> or <b>80x24+50+20</b> etc.). Type: STR.</dd> 
<dt><b>-n=NAME, --name=NAME</b></dt> 
<dd>Set window name. Type: STR.</dd> 
<dt><b>-r=ROLE, --role=ROLE</b></dt> 
<dd>Set window role. Type: STR.</dd> 
<dt><b>-S=vh-, --split=vh-</b></dt> 
<dd>Terminology can start with splits opened as described below. The arguments are a string with the following characters: <br/> <b>-S v</b> splits terminal vertically <br/> <b>-S h</b> splits horizontally <br/> <b>-</b> defines a placeholder for a shell or a command when used with <br/> <b>--exec</b>/<b>-e</b> <br/> Examples: <br/> ______ <br/> | | | <br/> $ <b>terminology -S v</b> |__|__| <p> <br/> ______ <br/> |_____| <br/> $ <b>terminology -S h</b> |_____|</p> <p> <br/> ______ <br/> |__| | <br/> $ <b>terminology -S vh</b> |__|__|</p> <p> <br/> ______ <br/> | |__| <br/> $ <b>terminology -S v-h</b> |__|__|</p> <p> <br/> ______ <br/> $ <b>terminology -S vh--h</b> |__|__| <br/> <b>hv--v</b> |__|__| <br/> Type: STR.</p> </dd> 
<dt><b>-T=TITLE, --title=TITLE</b></dt> 
<dd>Set window title. Type: STR.</dd> 
<dt><b>-i=ICON-NAME, --icon-name=ICON-NAME</b></dt> 
<dd>Set icon name. Type: STR.</dd> 
<dt><b>-f=FONT, --font=FONT</b></dt> 
<dd>Set font (NAME/SIZE for scalable, NAME for bitmap). Type: STR.</dd> 
<dt><b>-l=LOGIN, --login=LOGIN</b></dt> 
<dd>Run the shell as a login shell. Type: BOOL.</dd> 
<dt><b>-m=VIDEO-MUTE, --video-mute=VIDEO-MUTE</b></dt> 
<dd>Set mute mode for video playback. Type: BOOL.</dd> 
<dt><b>-c=CURSOR-BLINK, --cursor-blink=CURSOR-BLINK</b></dt> 
<dd>Set cursor blink mode. Type: BOOL.</dd> 
<dt><b>-G=VISUAL-BELL, --visual-bell=VISUAL-BELL</b></dt> 
<dd>Set visual bell mode. Type: BOOL.</dd> 
<dt><b>-F, --fullscreen</b></dt> 
<dd>Go into the fullscreen mode from start.</dd> 
<dt><b>-I, --iconic</b></dt> 
<dd>Go into an iconic state from the start.</dd> 
<dt><b>-B, --borderless</b></dt> 
<dd>Become a borderless managed window.</dd> 
<dt><b>-O, --override</b></dt> 
<dd>Become an override-redirect window.</dd> 
<dt><b>-M, --maximized</b></dt> 
<dd>Become maximized from the start.</dd> 
<dt><b>-W, --nowm</b></dt> 
<dd>Terminology is run without a wm.</dd> 
<dt><b>-H, --hold</b></dt> 
<dd>Don't exit when the command process exits.</dd> 
<dt><b>-s, --single</b></dt> 
<dd>Force single executable if multi-instance is enabled..</dd> 
<dt><b>-2, --256color</b></dt> 
<dd>Set TERM to <b>xterm-256color</b> instead of <b>xterm</b>.</dd> 
<dt><b>--active-links=ACTIVATE-LINKS</b></dt> 
<dd>Whether to highlight links. Type: BOOL.</dd> 
<dt><b>--no-wizard</b></dt> 
<dd>Do not display the wizard on start up. Type: BOOL.</dd> 
<dt><b>--scale=SCALE</b></dt> 
<dd>Scaling factor to use on the UI. Type: DOUBLE.</dd> 
<dt><b>--colorscheme=COLORSCHEME</b></dt> 
<dd>Use the named color scheme. Type: STR.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show program version.</dd> 
<dt><b>-C, --copyright</b></dt> 
<dd>Show copyright.</dd> 
<dt><b>-L, --license</b></dt> 
<dd>Show license.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show this message.  </dd>
</dl> <h2>CONTROLS / SHORTCUTS</h2>
<dl> 
<dt><b>Shift+PgUp</b></dt> 
<dd>Scroll terminology one page up.</dd> 
<dt><b>Shift+PgDn</b></dt> 
<dd>Scroll terminology one page down.</dd> 
<dt><b>Shift+Up</b></dt> 
<dd>Scroll terminology one line up.</dd> 
<dt><b>Shift+Down</b></dt> 
<dd>Scroll terminology one line down.</dd> 
<dt><b>Shift+Home</b></dt> 
<dd>Scroll terminology to the top of the backlog.</dd> 
<dt><b>Shift+End</b></dt> 
<dd>Reset scroll in terminology.</dd> 
<dt><b>Shift+Left</b></dt> 
<dd>Switch focus to previous terminal inside a window when using splits, or the previous tab.</dd> 
<dt><b>Shift+Right</b></dt> 
<dd>Switch focus to next terminal inside a window when using splits, or the next tab.</dd> 
<dt><b>Shift+Insert</b></dt> 
<dd>Paste Clipboard (ctrl+v/c) selection.</dd> 
<dt><b>Shift+Ctrl+Insert</b></dt> 
<dd>Paste Primary (highlight) selection.</dd> 
<dt><b>Shift+Keypad-Plus</b></dt> 
<dd>Font size up by one unit.</dd> 
<dt><b>Shift+Keypad-Minus</b></dt> 
<dd>Font size down by one unit.</dd> 
<dt><b>Shift+Keypad-Multiply</b></dt> 
<dd>Reset font size.</dd> 
<dt><b>Shift+Keypad-Divide</b></dt> 
<dd>Copy highlight to Clipboard (same as ctrl+c in gui apps).</dd> 
<dt><b>Ctrl+PgUp</b></dt> 
<dd>Switch focus to previous terminal inside a window when using splits, or the previous tab.</dd> 
<dt><b>Ctrl+PgDn</b></dt> 
<dd>Switch focus to next terminal inside a window when using splits, or the next tab.</dd> 
<dt><b>Ctrl+Shift+h</b></dt> 
<dd>Toggle displaying the miniview of the history.</dd> 
<dt><b>Ctrl+Alt+t</b></dt> 
<dd>Set tab's title.</dd> 
<dt><b>Ctrl+Shift+t</b></dt> 
<dd>Create a new terminal on top of current inside window (tabs).</dd> 
<dt><b>Ctrl+Shift+n</b></dt> 
<dd>Launch new terminology.</dd> 
<dt><b>Ctrl+Shift+End</b></dt> 
<dd>Close the current terminal.</dd> 
<dt><b>Ctrl+Shift+Home</b></dt> 
<dd>Bring up &quot;tab&quot; switcher.</dd> 
<dt><b>Ctrl+Shift+PgUp</b></dt> 
<dd>Split terminal horizontally (one terminal above the other).</dd> 
<dt><b>Ctrl+Shift+PgDn</b></dt> 
<dd>Split terminal vertically (one terminal to the left of the other).</dd> 
<dt><b>Alt+Home</b></dt> 
<dd>Enter command mode (enter commands to control terminology itself).</dd> 
<dt><b>Alt+Return</b></dt> 
<dd>Paste primary selection.</dd> 
<dt><b>Alt+g</b></dt> 
<dd>Group input: send input to all visible terminals in the window</dd> 
<dt><b>Alt+Shift+g</b></dt> 
<dd>Group input: send input to all terminals in the window</dd> 
<dt><b>Alt+w</b></dt> 
<dd>Copy selection to primary.</dd> 
<dt><b>Alt+Up</b></dt> 
<dd>Focus the terminal above</dd> 
<dt><b>Alt+Down</b></dt> 
<dd>Focus the terminal down</dd> 
<dt><b>Alt+Left</b></dt> 
<dd>Focus the terminal on the left</dd> 
<dt><b>Alt+Right</b></dt> 
<dd>Focus the terminal on the right</dd> 
<dt><b>Ctrl+Shift+c</b></dt> 
<dd>Copy current selection to clipboard.</dd> 
<dt><b>Ctrl+Shift+v</b></dt> 
<dd>Paste current clipboard selection.</dd> 
<dt><b>Ctrl+1 through Ctrl+0</b></dt> 
<dd>Switch to terminal tab 1 through 10.</dd> 
<dt><b>Ctrl+Alt+Equal</b></dt> 
<dd>Increase font size. Note that it works on scalable fonts only.</dd> 
<dt><b>Ctrl+Alt+Minus</b></dt> 
<dd>Decrease font size. Note that it works on scalable fonts only.</dd> 
<dt><b>Ctrl+Alt+0</b></dt> 
<dd>Reset font to default setting saved in config.</dd> 
<dt><b>Ctrl+Alt+9</b></dt> 
<dd>Display big font size (10x20 bitmap, or size 20 with scalable).  </dd>
</dl> <h2>MOUSE CONTROLS</h2>
<dl> 
<dt><b>Right mouse click</b></dt> 
<dd>Bring up controls menus.</dd> 
<dt><b>Middle mouse click</b></dt> 
<dd>Paste highlight selection.</dd> 
<dt><b>Left mouse click/drag</b></dt> 
<dd>Make a selection highlight.</dd> 
<dt><b>Ctrl + Left mouse click/drag</b></dt> 
<dd>Make a block selection.</dd> 
<dt><b>Wheel</b></dt> 
<dd>Scroll up or down in history.</dd> 
<dt><b>Ctrl + Wheel</b></dt> 
<dd>Zoom font size up/down.  </dd>
</dl> <h2>COMMAND MODE COMMANDS</h2>
<p>To enter command mode in terminology press Alt+Home. Currently command mode understands the following commands:</p>
<dl> 
<dt><b>f</b></dt> 
<dd>Reset font to default setting saved in config.</dd> 
<dt><b>f+</b></dt> 
<dd>Increase font size. Note that it works on scalable fonts only.</dd> 
<dt><b>f-</b></dt> 
<dd>Decrease font size. Note that it works on scalable fonts only.</dd> 
<dt><b>fb</b></dt> 
<dd>Display big font size (10x20 bitmap, or size 20 with scalable).</dd> 
<dt><b>gNxM</b></dt> 
<dd>Make terminal NxM chars in size (if possible). e.g. <b>g80x48</b> <b>g40x20</b>. If just one number is provided, it will use the following shortcuts: <b>g0=80x24</b>; <b>g1=80x40</b>; <b>g2=80x60</b>; <b>g3=80x80</b>; <b>g4=120x24</b>; <b>g5=120x40</b>; <b>g6=120x60</b>; <b>g7=120x80</b>; <b>g8=120x120</b></dd> 
<dt><b>b</b></dt> 
<dd>Reset the background (no media).</dd> 
<dt><b>bPATH</b></dt> 
<dd>Set the background media to an absolute file PATH.  </dd>
</dl> <h2>THEMES:</h2>
<p>Apart from the ones shipped with Terminology, themes can be stored in <b>~/.config/terminology/themes/</b>.</p>
 <h2>COMPANION TOOLS:</h2>
<dl> 
<dt><b>tyls</b></dt> 
<dd>List directory contents with bells and whistles</dd> 
<dt><b>tyalpha</b></dt> 
<dd>Set transparency level of the background</dd> 
<dt><b>tybg</b></dt> 
<dd>Change the background image</dd> 
<dt><b>tycat</b></dt> 
<dd>Display inline a media file or a URI</dd> 
<dt><b>typop</b></dt> 
<dd>Display in a popup a media file or a URI</dd> 
<dt><b>tyq</b></dt> 
<dd>Queue media files or URI to be popped up</dd> 
<dt><b>tysend</b></dt> 
<dd>Send files to the terminal (useful through ssh)  </dd>
</dl> <h2>EXTENDED ESCAPES FOR TERMINOLOGY:</h2>
<dl> 
<dt><b>[\033][}][COMMAND][\000]</b></dt> 
<dd>i.e. <br/> 1. ESC char (<b>\033</b> or <b>0x1b</b>) <br/> 2. <b>}</b> char <br/> 3... sequence of UTF8 chars other than nul (<b>\000</b> or <b>0x00</b>). <br/> 4 <b>\000</b> char (nul byte or <b>0x00</b> to indicate end of sequence) e.g. <br/> <b>echo -n '\033}Hello world\000'</b> <p><b>Commands:</b></p> <p>any values inside square brackets [] are to be replaced by some content (numbers, strings, paths, url's etc.). example:</p> <p><b>aa[PATH-OF-FILE]</b> should be come something like: <br/> <b>aa/tmp/file.png</b> or <b>aa[true/false]</b> should become something like: <br/> <b>aatrue</b> or <br/> <b>aafalse</b></p> <p>---</p> <p><b>pn[FULL-PATH-OR-URL]</b> <br/> popup the given media file/url now.</p> <p><b>pq[FULL-PATH-OR-URL]</b> <br/> queue a popup for the given media file/url.</p> <p><b>bt[FULL-PATH-OR-URL]</b> <br/> set the terminal background media file/url temporarily.</p> <p><b>bp[FULL-PATH-OR-URL]</b> <br/> set the terminal background media file/url permanently.</p> <p><b>at[on/true/yes/off/false/no]</b> <br/> set the terminal alpha state to be on, or off temporarily.</p> <p><b>ap[on/true/yes/off/false/no]</b> <br/> set the terminal alpha state to be on, or off permanently.</p> <p><b>qs</b> <br/> query grid and font size. stdin will have written to it: <br/> <b>W;H;FW;FH</b> <br/> where <b>W</b> is the width of the terminal grid in characters <br/> where <b>H</b> is the height of the terminal grid in characters <br/> where <b>FW</b> is the width of 1 character cell in pixels <br/> where <b>FH</b> is the height of 1 character cell in pixels</p> <p><b>is[CW;H;FULL-PATH-OR-URL]</b> <br/> insert STRETCHED media (where image will stretch to fill the <br/> cell area) and define expected cell area to be <b>W</b> cells <br/> wide and <b>H</b> cells high, with the image/media/url. <br/> where <b>C</b> is the replace character to be identified in later <br/> text where <b>W</b> is the width in character cells (up to 511). <br/> where <b>H</b> is the height in character cells (up to 511).</p> <p> <br/> note that this escape alone has no effect. It indicates a future intention of inserting media into the terminal. the terminal will EXPECT a grid of <b>W</b>x<b>H</b> &quot;replace characters&quot; to follow, with each sequence of such replace characters bebung with a <b>ib</b> escape command and ending with an <b>ie</b> escape command.</p> <p> <br/> the <b>FULL-PATH-OR-URL</b> for all the <b>i</b> commands (<b>is</b>, <br/> <b>ic</b>, <b>if</b>, <b>it</b>) may be of the form:</p> <p> <br/> <b>/full/path/to/file.png</b></p> <p> <br/> OR</p> <p> <br/> <b>/full/path/to/link0full/path/to/file.png</b></p> <p> <br/> where a newline character separates a URI for a link and <br/> a full path to a file to display in the region. the link <br/> is the destination URI when a user may click on the given <br/> media image.</p> <p> <br/> example:</p> <p> <br/> <b>printf(&quot;\ 33}is#5;3;%s 00&quot;</b> <br/> <b>&quot;\ 33}ib#####\ 33}ie\0</b> <br/> <b>&quot;\ 33}ib#####\ 33}ie\0</b> <br/> <b>&quot;\ 33}ib#####\ 33}ie\0, &quot;/tmp/icon.png&quot;);</b></p> <p> <br/> note that <b>#</b> is the replace character, and later <b>#</b> chars if inside begin/end escapes, will be replaced by the given media indicated in the insert media escape.</p> <p><b>ic[CW;H;FULL-PATH-OR-URL]</b> <br/> insert CENTERED media (centered in cell area). Otherwise <br/> parameters are identical to the <b>is</b> command, but <br/> retains aspect and is padded by blank space.</p> <p><b>if[CW;H;FULL-PATH-OR-URL]</b> <br/> insert FILLED media (fill in cell area). Otherwise parameters <br/> are identical to the <b>is</b> command but ensures the entire <br/> area is filled like a background even if media goes beyond <br/> cell bounds and is clipped.</p> <p><b>it[CW;H;FULL-PATH-OR-URL]</b> <br/> insert THUMB media (thumbnail cell area). Otherwise parameters <br/> are identical to the <b>is</b> command, but uses thumbnail <br/> generation to make a fast to load but low resolution version <br/> (cached) of the media.</p> <p><b>it[CW;H;LINK\nFULL-PATH-OR-URL]</b> <br/> insert THUMB media with link (thumbnail cell area). Otherwise parameters <br/> are identical to the <b>is</b> command, but uses thumbnail generation to <br/> make a fast to load but low resolution version (cached) of the media. <br/> <b>LINK</b> is a path (or url) to open _when_ the thumb is clicked on by the <br/> user.</p> <p><b>ij[CW;H;FULL-PATH\nGROUP][\n][cmd1][\r\n][cmd2]...</b> <br/> insert EDJE object with file path given, and the group name given. <br/> The command list (and the <b>\n</b> whitespace delimiter before the list) <br/> is optional, but is executed/parsed before display of the actual <br/> object to do things like initialize its initial state. See `iC` <br/> command for more details on the command list.</p> <p> <br/> Be aware that once you have an object with an assigned channel id, <br/> it can send back signals and messages via escapes on stdin. These <br/> escapes will follow terminology extended escape format <br/> <b>(ESC + } ...  00)</b>, and the content will be one of:</p> <p> <br/> ;CHID\ndrag\nPART NAME\nVAL1\nVAL2 <br/> ;CHID\ndrag,start\nPART NAME\nVAL1\nVAL2 <br/> ;CHID\ndrag,stop\nPART NAME\nVAL1\nVAL2 <br/> ;CHID\ndrag,step\nPART NAME\nVAL1\nVAL2 <br/> ;CHID\drag,set\nPART NAME\nVAL1\nVAL2 <br/> signal;CHID\nSIGNAL STRING\nSOURCE STRING <br/> message;CHID\nOPCODE ID\nstring\nSTRING1 <br/> message;CHID\nOPCODE ID\nint\nINT1 <br/> message;CHID\nOPCODE ID\nfloat\nFLOAT1 <br/> message;CHID\nOPCODE ID\nstring_set\nSTRING1\nSTRING2\nSTRING3... <br/> message;CHID\nOPCODE ID\nint_set\nINT1\nINT2\nINT3... <br/> message;CHID\nOPCODE ID\nfloat_set\nFLOAT1\nFLOAT2\nFLOAT3... <br/> message;CHID\nOPCODE ID\nstring_int\nSTRING1\nINT1 <br/> message;CHID\nOPCODE ID\nstring_float\nSTRING1\nFLOAT1 <br/> message;CHID\nOPCODE ID\nstring_int_set\nSTRING1\nINT1\nINT2\nINT3... <br/> message;CHID\nOPCODE ID\nstring_float_set\nSTRING1\nFLOAT1\nFLOAT2\nFLOAT3...</p> <p><b>iC[CHID]\n[cmd1][\r\n][cmd2][\r\n][cmd3]...</b> <br/> send a COMMAND (<b>cmd1, cmd2, cmd3</b> etc.) to an existing named <br/> channel id <b>CHID</b>. this can be a list of 1 or more command strings, <br/> with each string broken by a continuous sequence of 1 or more <b>\r</b> <br/> and/or <b>\n</b> characters. e.g. &quot;<b>\n</b>&quot;, &quot;<b>\r</b>&quot;, &quot;<b>\r\n</b>&quot;, <br/> &quot;<b>\n\r</b>&quot;, &quot;<b>\n\r\n\n\n</b>&quot;, etc.</p> <p> <br/> commands understood are:</p> <p> <br/> <b>text\nPART NAME\nTEXT STRING</b> <br/> set the text of &quot;<b>PART NAME</b>&quot; to string &quot;<b>TEXT STRING</b>&quot;</p> <p> <br/> <b>emit\nSIGNAL STRING\nSOURCE STRING</b> <br/> emit signal &quot;<b>SIGNAL STRING</b>&quot; &quot;<b>SOURCE STRING</b>&quot;</p> <p> <br/> <b>drag\nPART NAME\n[value|size|step|page]\nVAL1\nVAL2</b> <br/> manipulate dragable of name &quot;<b>PART NAME</b>&quot; and either set <br/> &quot;<b>value</b>&quot;, &quot;<b>size</b>&quot;, &quot;<b>step</b>&quot; or &quot;<b>page</b>&quot; properties <br/> to &quot;<b>VAL1</b>&quot; and &quot;<b>VAL2</b>&quot; for <b>x</b> and <b>y</b>, where <br/> <b>VAL1</b> and <b>VAL2</b> are floating point values</p> <p> <br/> <b>chid\nCHANNEL ID</b> <br/> set the channel id of a given edje object (only valid in setup <br/> commands for the inline edje object) to &quot;<b>CHANNEL ID</b>&quot; so it can <br/> be addressed later.</p> <p> <br/> <b>message\nOPCODE ID\n[string|int|float|string_set|int_set|...</b> <br/> <b>float_set|string|int|string_float|string_int_set|...</b> <br/> <b>string_float_set]\n[message data]</b> <br/> send a message with opcode (integer) id &quot;<b>OPCODE ID</b>&quot; of one of <br/> the given types supported (&quot;<b>string</b>&quot;, &quot;<b>int</b>&quot;, &quot;<b>float</b>&quot;, <br/> etc.) and then with the given &quot;<b>message data</b>&quot; at the end. <br/> <b>message data</b> format depends on message type: <br/> <b>string</b>: <b>STRING1</b> <br/> <b>int</b>: <b>INT1</b> <br/> <b>float</b>: <b>FLOAT1</b> <br/> <b>string_set</b>: <b>STRING1\nSTRING2\nSTRING3...</b> <br/> <b>int_set</b>: <b>INT1\nINT2\nINT3...</b> <br/> <b>float_set</b>: <b>FLOAT1\nFLOAT2\nFLOAT3...</b> <br/> <b>string_int</b>: <b>STRING1\nINT1</b> <br/> <b>string_float</b>: <b>STRING1\nFLOAT1</b> <br/> <b>string_int_set</b>: <b>STRING1\nINT1\nINT2\nINT3...</b> <br/> <b>string_float_set</b>: <b>STRING1\nFLOAT1\nFLOAT2\nFLOAT3...</b></p> <p><b>ib</b> <br/> begin media replace sequence run.</p> <p><b>ie</b> <br/> end media replace sequence run.</p> <p><b>fr[PATH/FILE]</b> <br/> begin file send for a file named <b>PATH</b> / <b>FILE</b></p> <p><b>fs[SIZE_BYTES]</b> <br/> set the size in bytes of a file send started with the above fr escape</p> <p><b>fd[CHECKSUM DATA]</b> <br/> block of data for the current file transfer with checksum as a <br/> string decimal which is the sum of every byte when taken as an <br/> unsigned char per byte. the checksum is a signed 32bit integer. <br/> the checksum is the sum of the data after escaping. 4 bits at a <br/> time per data byte, encoded with high bits in one byte then low <br/> bits, with the bits encoded as 4 bit value being <b>0x40</b> + 4 bit value <br/> per byte. <b>(@ == 0x0, A == 0x1, B == 0x2, ... N == 0xe, O == 0xf)</b>. <br/> so to rebuild a byte will be <b>(((bytes[0] - 0x40) &amp; 0xf) &lt;&lt; 4) |</b> <br/> <b> ((bytes[1] - 0x40) &amp; 0xf)</b> per byte pair in the data block.</p> <p><b>fx</b> <br/> exit file send mode (normally at the end of the file or when it's <br/> complete)</p>  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug or for known issues/bugs/feature requests please email enlightenment-devel@lists.sourceforge.net or visit the place where all the hard work is done http://phab.enlightenment.org/</p>
 <h2>AUTHOR</h2>
<p>Terminology was written by Carsten Haitzler &lt;raster@rasterman.com&gt; and others. It is maintained by Boris Faure &lt;boris@fau.re&gt; and others. See AUTHORS file for other contributors.</p>
