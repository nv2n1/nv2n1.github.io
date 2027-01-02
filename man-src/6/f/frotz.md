---
title: "frotz(6)"
name: "frotz"
section: "6"
letter: "f"
url: "/docs/linux/man/6-frotz/"
description: "frotz – interpreter for Infocom and other Z-Machine games"
---

<p>frotz – interpreter for Infocom and other Z-Machine games</p>
 <h2>SYNOPSIS</h2>
<p>frotz [options] file [blorb_file]</p><p>At least one file must be specified on the command line. This can be either a plain Z-code file or a Blorb file. A Z-code file is a compiled executable for the Z-Machine. A Blorb file contains audio, graphics, and other things in addition to the game wrapped up into a single file. It can also optionally contain the Z-Machine executable. If a plain Z-code file is supplied, then Frotz will check for a Blorb file with the same base name but an extension of .blb, .blorb, or .zblorb and load it if found.</p><p>If the file supplied on the command line is a Blorb file, then Frotz will check to see if a Z-code file is contained within. If not found, then Frotz will complain and exit.</p><p>An alternatively-named Blorb file can be supplied as the optional second parameter to the command line invocation.</p><p>If you want to play any of the games from Infocom that use sound or graphics, you will need to get a corresponding Blorb file from the Interactive Fiction Archive. See FURTHER INFORMATION below.</p><h2>DESCRIPTION</h2>
<p><b>Frotz</b> is a Z-Machine interpreter. The Z-machine is a virtual machine designed by Infocom to run all of their text adventures. It went through multiple revisions during the lifetime of the company, and two further revisions (V7 and V8) were created by Graham Nelson after the company's demise. The specification is now quite well documented; this version of <b>Frotz</b> supports version 1.1. See <b>Z-MACHINE STANDARDS</b> below.</p>
<p>This version of <b>Frotz</b> fully supports all these versions of the Z-Machine except for version 6. Version 6 is semi-supported by displaying the outlines of V6 graphics with the picture number in the bottom-right corner.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Watch attribute setting. Setting and clearing of attributes on objects will be noted in debugging messages.</dd> 
<dt><b>-A</b></dt> 
<dd>Watch attribute testing. Every time the Z-machine tests an attribute value, the test and the result will be reported.</dd> 
<dt><b>-b &lt;colorname&gt;</b></dt> 
<dd>Sets the default background color. &lt;colorname&gt; corresponds to one of the Z-machine colors, which are as follows: <br/> <i>    black red green yellow blue magenta cyan white</i> <br/> If color support is disabled or not available on your terminal, this option does nothing.</dd> 
<dt><b>-c N</b></dt> 
<dd>Sets the number of context lines used. By default, after a ''[MORE]'' prompt, and assuming there is enough output pending, <b>Frotz</b> will allow all the currently visible lines to scroll off the screen before prompting again. This switch specifies how many lines of text <b>Frotz</b> will hold over and display at the top of the next screen.  </dd> 
<dt><b>-d</b></dt> 
<dd>Disable color.</dd> 
<dt><b>-e</b></dt> 
<dd>Enable sound. If you've disabled sound in a config file and want to hear sound effects, use this.</dd> 
<dt><b>-E &lt;mode&gt;</b></dt> 
<dd>Emphasis mode. <b>&lt;mode&gt;</b> corresponds to one of three possible ways to render emphasized text. Possible choices are as follows: <br/> <i>    italic underline none</i> <br/> Infocom created an EMPHASIS_STYLE for the Z-machine, which was supposed to make the text be underlined or be italicized. Exactly what to do is left up to the interpreter. Some platforms/terminals could support either, both of these, or neither. Underlining was more common than italic. This option allows you to choose how EMPHASIS_STYLE is displayed.</dd> 
<dt><b>-f &lt;colorname&gt;</b></dt> 
<dd>Sets the default foreground color. &lt;colorname&gt; corresponds to one of the Z-machine colors, which are as follows: <br/> <i>    black red green yellow blue magenta cyan white</i> <br/> If color support is disabled or is not available on your terminal, this option does nothing.</dd> 
<dt><b>-F</b></dt> 
<dd>Force color mode. If you've disabled color in a config file and want to <b>Frotz</b> to display colors, use this.</dd> 
<dt><b>-h N</b></dt> 
<dd>Manually sets the text height. Though most curses libraries are intelligent enough to determine the current width from the terminal, it may sometimes be necessary to use this option to override the default.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore fatal errors. If a Z-Machine interpreter encounters a zcode error such as division-by-zero or addressing an illegal object, the proper response is to abort execution. This is done because the zcode program doesn't have a clear idea of what is going on. There are some games out there that cause fatal errors because the authors were careless and used an interpreter that didn't properly check for errors. This option is intended to get around such bugs, but be warned that Strange Things may happen if fatal errors are not caught.</dd> 
<dt><b>-I N</b></dt> 
<dd>Set the interpreter number. Infocom designed the Z-machine such that a game could tell on what kind of machine the interpreter was running. See <b>INTERPRETER NUMBER</b> below.</dd> 
<dt><b>-l N</b></dt> 
<dd>Sets the left margin, for those who might have specific formatting needs.</dd> 
<dt><b>-L &lt;filename&gt;</b></dt> 
<dd>When the game starts, load this saved game file.</dd> 
<dt><b>-m</b></dt> 
<dd>Enable mouse support. Naturally, this is quite limited, but it's available for anyone who wants to experiment with it. When active, the mouse cannot be used to copy text from the terminal.</dd> 
<dt><b>-o</b></dt> 
<dd>Watch object movement. This option enables debugging messages from the interpreter which describe the moving of objects in the object tree.</dd> 
<dt><b>-O</b></dt> 
<dd>Watch object location. These debugging messages detail the locations of objects in the object tree.</dd> 
<dt><b>-p</b></dt> 
<dd>Plain ASCII output only. This inhibits the output of accented letters and other characters from the Latin-1 character set, replacing them with reasonable alternatives. This may be necessary on devices lacking these characters. The OE/oe dipthongs are missing from the Latin-1 set. These are handled as well.</dd> 
<dt><b>-P</b></dt> 
<dd>Alter the <i>@piracy</i> opcode. The <i>@piracy</i> opcode was never used by Infocom. This switch is really only useful for those who like to toy around with Z-code.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet. Turns off sound effects. Useful when running <b>Frotz</b> on a remote machine and you don't want to bother whoever's near the console with weird noises.</dd> 
<dt><b>-r N</b></dt> 
<dd>Sets the right margin.</dd> 
<dt><b>-R &lt;path&gt;</b></dt> 
<dd>Restricted read/write. Reading and writing files will be restricted only to the provided path. Ordinarily <b>Frotz</b> will write or read its saves, transcripts, and move recordings in whatever path or directory the user provides when the <b>SAVE,</b> <b>SCRIPT,</b> or <b>RECORDING</b> commands are given. This can be undesirable if <b>Frotz</b> is run in a restricted environment, by a front end, or by a chatbot. This option will cause <b>Frotz</b> to write or read only to the provided path and nowhere else. Then the controlling process can then watch that directory for changes and need not worry about someone scribbling or snooping who-knows-where.</dd> 
<dt><b>-s N</b></dt> 
<dd>Set the random number seed value. The given seed value is used as the initial seed value on every restart. By default, the random number generator is initialized based on the system clock; this allows you to make the random number generator predictable, for use in recorded scripts or debugging. For instance, <b>Curses</b> makes random decisions before the first input (such that the hot key Alt-S does not really help).</dd> 
<dt><b>-t</b></dt> 
<dd>Sets the Z-machine's <i>Tandy bit,</i> which may affect the behavior of certain Infocom games. For example, Zork I pretends not to have sequels, and Witness has its language toned down.</dd> 
<dt><b>-u N</b></dt> 
<dd>Sets the number of slots available for <b>Frotz's</b> multiple undo hotkey (see below). This defaults to 25, which should be sufficient for most purposes. Setting too high a number here may be dangerous on machines with limited memory.</dd> 
<dt><b>-w N</b></dt> 
<dd>Manually sets the text width.</dd> 
<dt><b>-x</b></dt> 
<dd>Expand the abbreviations &quot;g&quot;, &quot;x&quot;, and &quot;z&quot; to &quot;again&quot;, &quot;examine&quot;, and &quot;wait&quot;. This switch is for use with old Infocom games that lack these common abbreviations which were introduced in later games. Use it with caution: A few games might use &quot;g&quot;, &quot;x&quot; or &quot;z&quot; for different purposes.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information and exit. This will display the version of <b>Frotz,</b> some information about what's enabled and what's not, the commit date of the source code, and a <b><a href="/docs/linux/man/1-git/">git</a></b>(1) hash of that commit.</dd> 
<dt><b>-Z N</b></dt> 
<dd>Error checking mode. <br/> 0 = don't report errors. <br/> 1 = report first instance of an error. <br/> 2 = report all errors. <br/> 3 = exit after any error. <br/> Default is 1 (report first instance of an error).  </dd>
</dl> <h2>HOT KEYS</h2>
<p>These hot keys are enabled only when the Z-machine is waiting for line input (for Z-machine experts: the <i>@read</i> opcode).</p>
<dl> 
 
<dd><b>Alt-D</b> Set debugging options. <br/> <b>Alt-H</b> Help (print the list of hot keys). <br/> <b>Alt-N</b> New game (restart). <br/> <b>Alt-P</b> Playback on. <br/> <b>Alt-R</b> Recording on/off. <br/> <b>Alt-S</b> Set random number seed. <br/> <b>Alt-U</b> Undo one turn. <br/> <b>Alt-X</b> Exit game (after confirmation).  </dd>
</dl> <h2>INTERPRETER NUMBER</h2>
<p>The interpreter number is a setting in the Z-machine header which is used to tell the game on what sort of machine the interpreter is running. <b>Frotz</b> will automatically choose the most appropriate number for a given Infocom-produced game. Should you want to override the number, the <b>-I</b> option is available.</p>
<p>An interpreter should choose the interpreter number most suitable for the machine it will run on. In Versions up to 5, the main consideration is that the behaviour of 'Beyond Zork' depends on the interpreter number (in terms of its usage of the character graphics font). In Version 6, the decision is more serious, as existing Infocom story files depend on interpreter number in many ways: moreover, some story files expect to be run only on the interpreters for a particular machine. There are, for instance, specifically Amiga versions. The DECSystem-20 was Infocom's own in-house mainframe.</p>
<p>For Infocom's four V6 games, the interpreter number will be automatically chosen based on the title and release number. Of course, this can be overridden at the command line.</p>
<p>Infocom used the following interpreter numbers:</p>
<dl> 
 
<dd><b>1  DECSystem 20</b> <br/> <b>2  Apple IIe</b> <br/> <b>3  Macintosh</b> <br/> <b>4  Amiga</b> <br/> <b>5  Atari ST</b> <br/> <b>6  IBM PC</b> <br/> <b>7  Commodore 128</b> <br/> <b>8  Commodore 64</b> <br/> <b>9  Apple IIc</b> <br/> <b>10 Apple IIgs</b> <br/> <b>11 Tandy Color</b>  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>On startup, <b>Frotz</b> will first check the system's frotz.conf then $HOME/.frotzrc for configuration information. The configuration file uses a simple syntax of</p>
<dl> 
 
<dd><b>&lt;variable&gt; &lt;whitespace&gt; &lt;value&gt;</b></dd>
</dl>
<p>Color names may be any of the following:</p>
<dl> 
 
<dd><b>black | red | green | blue | magenta | cyan | white</b></dd>
</dl>
<p><b>ascii</b>   on | off <br/> Use plain ASCII only. Default is &quot;off&quot;.</p>
<p><b>background</b>   &lt;colorname&gt; <br/> Set background color. Default is terminal's default background color.</p>
<p><b>color</b>   yes | no <br/> Use color text. Default is &quot;yes&quot; if supported.</p>
<p><b>errormode</b>   never | once | always | fatal <br/> Set error reporting mode.</p>
<dl> 
 
<dd><i>never</i> Don't report any errors except for fatal ones. <br/> <i>once</i> Report only the first instance of an error. <br/> <i>always</i> Report every instance of an error. <br/> <i>fatal</i> Abort on any error, even non-fatal ones. <br/> Default is &quot;once&quot;.</dd>
</dl>
<p><b>expand_abb</b>   on | off <br/> Expand abbreviations. Default is off. Expand the abbreviations &quot;g&quot;, &quot;x&quot;, and &quot;z&quot; to &quot;again&quot;, &quot;examine&quot;, and &quot;wait&quot;. This switch is for use with old Infocom games that lack these common abbreviations which were introduced in later games. Use it with caution. A few games might use the &quot;g&quot;, &quot;x&quot;, or &quot;z&quot; for different purposes.</p>
<p><b>foreground</b>   &lt;colorname&gt; <br/> Set foreground color. Default is terminal's default foreground color.</p>
<p><b>ignore_fatal</b>   on | off <br/> Ignore fatal errors. If a Z-Machine interpreter encounters a zcode error such as division-by-zero or addressing an illegal object, the proper response is to abort execution. This is done because the zcode program doesn't have a clear idea of what is going on. There are some games out there that cause fatal errors because the authors were careless and used an interpreter that didn't properly check for errors. This option is intended to get around such bugs, but be warned that Strange Things may happen if fatal errors are not caught. <br/> Default is &quot;off&quot;</p>
<p><b>piracy</b>   on | off <br/> Alter the piracy opcode. Default is off. The piracy opcode was never used by Infocom. This option is only useful for those who like to toy around with Z-code.</p>
<p><b>randseed</b>   &lt;integer&gt; <br/> Set random number seed. Default comes from the Unix epoch.</p>
<p><b>sound</b>   on | off <br/> Turn sound effects on or off. Default is &quot;on&quot;.</p>
<p><b>tandy</b>   on | off <br/> Set the machine's <i>Tandy bit.</i> This may affect the behavior of certain Infocom games. For example, Zork I pretends not to have sequels, and Witness has its language toned down. Default is &quot;off&quot;.</p>
<p><b>undo_slots</b>   &lt;integer&gt; <br/> Set number of undo slots. Default is 500.</p>
<p><b>zcode_path</b>   /path/to/zcode/files:/another/path <br/> Set path to search for zcode game files. This is just like the $PATH environmental variable except that you can't put environmental variables in the path or use other shortcuts. For example, &quot;$HOME/games/zcode&quot; is illegal because the shell can't interpret that <b>$HOME</b> variable.</p>
<p><b>The following options are really only useful for weird terminals, weird curses libraries or if you want to force a certain look (like play in 40-column mode).</b></p>
<p><b>context_lines</b>   &lt;integer&gt; <br/> Set the number of context lines used. By default, after a ``[MORE]'' prompt, and assuming there is enough output pending, <b>Frotz</b> will allow all the currently visible lines to scroll off the screen before prompting again. This switch specifies how many lines of text <b>Frotz</b> will hold over and display at the top of the next screen. Default is &quot;0&quot;.</p>
<p><b>left_margin</b>   &lt;integer&gt; <br/> Set the left margin. This is for those who might have special formatting needs.</p>
<p><b>right_margin</b>   &lt;integer&gt; <br/> Set the right margin. This is for those who might have special formatting needs.</p>
<p><b>text_height</b>   &lt;integer&gt; <br/> Manually set text height. Most curses libraries are intelligent enough to determine the current width of the terminal. You may need to use this option to override the default.</p>
<p><b>text_width</b>   &lt;integer&gt; <br/> Manually set text width. Again, this should not be necessary except in special circumstances.</p>
<p><b>script_width</b>   &lt;integer&gt; <br/> Set the transcript width. Default is 80 columns per line, regardless of the current text width. This switch allows you to change this setting. You may set this to &quot;0&quot; to deactivate automatic line-splitting in transcript files.</p>
<p><b>The following options are mainly useful for debugging or cheating.</b></p>
<p><b>attrib_set</b>   on | off <br/> Watch attribute setting. Setting and clearing of attributes on objects will be noted in debugging messages. Default is &quot;off&quot;</p>
<p><b>attrib_test</b>   on | off <br/> Watch attribute testing. Every time the Z-machine tests an attribute value, the test and the result will be reported. Default is &quot;off&quot;.</p>
<p><b>obj_loc</b>   on | off <br/> Watch object location. These debugging messages detail the locations of objects in the object tree. Default is &quot;off&quot;.</p>
<p><b>obj_move</b>   on | off <br/> Watch object movement. This option enables debugging messages from the interpreter which describe the movement of objects in the object tree. Default is &quot;off&quot;.</p>
 <h2>COLOR</h2>
<p>Whether or not <b>Frotz</b> will display color depends upon the curses library and the terminal. In general, an xterm or other X11-based terminal emulator will support color. Sometimes the value of $TERM will need to be set to something like &quot;xterm-color&quot; or &quot;rxvt-256color&quot;. For a Linux console, <b>$TERM</b> is almost always set to &quot;linux&quot;. This will support color. For a NetBSD or OpenBSD console on an x86 or amd64, the default value of <b>$TERM</b> is &quot;vt100&quot;. To get color supported there, you need to set $TERM to &quot;pc3&quot;. A FreeBSD console's <b>$TERM</b> is &quot;xterm&quot; and will support color. Color on text consoles on machines other than x86 or amd64 is untested.</p>
<p>On some operating systems, Xterm will not change the cursor color to match that of the text. To fix this, add the following line to your <b>.Xresources</b> file and type <b>xrdb -merge $HOME/.Xresources</b></p>
<dl> 
 
<dd>xterm*cursorColor: *XtDefaultForeground</dd>
</dl>
<p>This can also be added to a systemwide file such as <b>/etc/X11/Xresources/x11-common</b> or <b>/etc/X11/app-defaults/XTerm.</b> The names and locations of the system-wide files can vary from OS to OS.</p>
 <h2>UNICODE</h2>
<p><b>Frotz</b> supports Unicode glyphs by way of UTF-8 if the terminal used supports UTF-8. If you prefer using <b>xterm</b>, start it as <b>uxterm .</b> This is a wrapper script that sets up xterm with UTF-8 locale. You can also manually tell an <b>xterm</b> to switch into UTF-8 mode by holding CTRL and the right mouse button to bring up the VT FONTS menu. Depending on how <b>xterm</b> was installed, you may see an option for &quot;UTF-8 Fonts&quot; which will allow Unicode to be properly displayed.</p>
<p>Getting normal xterm to behave like this all the time can vary from system to system. Other terminal emulators have their own ways of being set to use UTF-8 character encoding.</p>
 <h2>NON ASCII CHARACTERS</h2>
<p>Non-ASCII glyphs can be displayed without the use of UTF-8 by way of the ISO-8859-1 or ISO-8859-15 (Latin-1 or Latin-9) character sets. ISO-8859-15 is more or less identical to ISO-8859-1 except that the OE/oe dipthongs are supported, replacing the seldom-used 1/2 and 1/4 glyphs. See also <b><a href="/docs/linux/man/1-luit/">luit</a>(1)</b> <b><a href="/docs/linux/man/7-charsets/">charsets</a>(7)</b> <b><a href="/docs/linux/man/7-iso_8859-1/">iso_8859-1</a>(7)</b> and <b><a href="/docs/linux/man/7-iso_8859-15/">iso_8859-15</a>(7)</b> for more information.</p>
 <h2>LOCALE</h2>
<p>An important means of ensuring the system knows to use UTF-8 is to make sure the locale is set appropriately. This is valid only when <b>Dumb Frotz</b> runs under Unix-ish systems.</p>
<p>Using the command <b>locale</b> will tell you what is currently in use. Using <b>locale -a</b> will show you what's available. Then set your LANG evironmental variable to something appropriate by using one of these commands:</p>
<dl> 
 
<dd>export LANG=C.UTF-8 export LANG=en_US.utf8</dd>
</dl>
<p>This can be put in your shell configuration file, be it <b>.profile,</b> <b>.bash_profile,</b> <b>.login,</b> <b>.bashrc,</b> or whatever.</p>
<p>It can also be set system-wide in the equivalent files in <b>/etc.</b></p>
 <h2>Z-MACHINE STANDARDS</h2>
<p><b>Frotz</b> complies with the Z-Machine Standard 1.1 of May 2006, revised February 2014. The authoritative version is found here: <br/> http://inform-fiction.org/zmachine/standards/z1point1/index.html</p>
<p>As of 1.1, an additional optional <b>prompt</b> parameter is allowed on Version 5 extended save/restore. This parameter allows a game to read or write an auxiliary (aux) file without prompting the player. See section 15 of the Standard for details. <b>Frotz</b> restricts such files to having an &quot;.aux&quot; filename extension. When the <b>-R</b> (restricted read/write) option is active, reads and writes through this mechanism are restricted to the provided path the same as all other file accesses.</p>
 <h2>ENVIRONMENT</h2>
<p>If the <b>ZCODE_PATH</b> environmental variable is defined, <b>Frotz</b> will search that path for game files. If that doesn't exist, <b>INFOCOM_PATH</b> will be searched. Any additional files required, such as auxilary, or blorb files must be in the same directory as <b>Frotz</b> finds the story file.</p>
<p>For the Alt key to be read correctly in an Xterm, the following lines should be in your .Xresources file:</p>
<dl> 
 
<dd>XTerm*metaSendsEscape: true <br/> XTerm*eightBitInput: false  </dd>
</dl> <h2>FURTHER INFORMATION</h2>
<p>The <b>Frotz</b> homepage is at <b>https://661.org/proj/if/frotz/.</b></p>
<p>A <b><a href="/docs/linux/man/1-git/">git</a></b>(1) repository of all versions of <b>Unix Frotz</b> back to 2.32 to the bleeding edge is available for public perusal at <br/> <b>https://gitlab.com/DavidGriffith/frotz/.</b></p>
<p>The Interactive Fiction Archive, at <b>https://www.ifarchive.org/</b>, is a good place to find games to play with <b>Frotz.</b> To play Infocom's games that use graphics or sound, you'll need to get corresponding Blorb files from there. Various ports and builds for <b>Frotz</b> may also be found at the IF Archive.</p>
<p>Most distributions of Linux and BSD include <b>Frotz</b> in their package repositories.</p>
<p>It is distributed under the GNU General Public License version 2 or (at your option) any later version. It may be viewed at <br/> <b>https://www.gnu.org/licenses/gpl-2.0.en.html</b></p>
<p>This software is offered as-is with no warranty or liability. If you find a bug or would like <b>Frotz</b> to do something it doesn't currently do, please visit the above Gitlab website and report your concerns.</p>
 <h2>CAVEATS</h2>
<p>The Z Machine itself has trouble with the concept of resizing a terminal. It assumes that once the text height and width are set, they will never change; even across saves. This made sense when 24x80 terminals were the norm and graphical user interfaces were mostly unknown. I'm fairly sure there's a way around this problem, but for now, don't resize an xterm in which <b>Frotz</b> is running. Also, you should try to make sure the terminal on which you restore a saved game has the same dimensions as the one on which you saved the game.</p>
<p>Audio latency might be unreasonably long depending on the settings of your operating system. Linux generally has things right. The BSDs may need some <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) settings adjusted. See the <b><a href="/docs/linux/man/4-sound/">sound</a></b>(4) or <b>audio</b>(4) manpages for more information.</p>
<p>You can use a path like <b>/usr/local/games/zcode:$HOME/zcode</b> with <b>$ZCODE_PATH</b> or <b>$INFOCOM_PATH</b> because the shell will digest that <b>$HOME</b> variable for you before setting <b>$ZCODE_PATH</b>. While processing <b>frotz.conf</b> and <b>$HOME/.frotzrc</b>, a shell is not used. Therefore you cannot use environmental variables in the <b>zcodepath</b> option within the config files.</p>
<p>This manpage is not intended to tell users HOW to play interactive fiction. Refer to the file HOW_TO_PLAY included in the Unix Frotz documentation or visit one of the following sites:</p>
<dl> 
 
<dd>http://www.microheaven.com/ifguide/ <br/> http://www.brasslantern.org/beginners/ <br/> http://www.musicwords.net/if/how_to_play.htm <br/> http://ifarchive.org/  </dd>
</dl> <h2>BUGS</h2>
<p>This program has no bugs. no bugs. no bugs. no *WHAP* thank you. If you find one, please report it to the Gitlab site referenced above in <b>FURTHER</b> <b>INFORMATION</b>.</p>
 <h2>AUTHORS</h2>
<p><b>Frotz</b> was written by Stefan Jokisch for MSDOS in 1995-7. <br/> The Unix port was done by Galen Hazelwood. <br/> The Unix port is currently maintained by David Griffith &lt;dave@661.org&gt;.</p>
 <h2>CONTRIBUTORS</h2>
<p>In 2019, a Kickstarter campaign was run to raise funds to pay Mark McCurry to overhaul the audio subsystem for the curses port of <b>Frotz.</b> The following people contributed $100 towards that effort: <br/> Simon Martin <br/> Dan Sanderson <br/> Justin de Vesine <br/> Daniel Sharpe</p>
 <h2>SEE ALSO</h2>
<p><b>sfrotz</b>(6), <b>dfrotz</b>(6), <b>nitfol</b>(6), <b>rezrov</b>(6), <b>jzip</b>(6), <b>xzip</b>(6), <b>inform</b>(1)</p>
