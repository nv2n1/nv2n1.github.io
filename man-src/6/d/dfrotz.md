---
title: "dfrotz(6)"
name: "dfrotz"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dfrotz/"
description: "dfrotz – interpreter for Infocom and other Z-Machine games (dumb interface)"
---

<p>dfrotz – interpreter for Infocom and other Z-Machine games (dumb interface)</p>
 <h2>SYNOPSIS</h2>
<p>dfrotz [options] file [blorb_file]</p><p>At least one file must be specified on the command line. This can be either a plain Z-code file or a Blorb file. A Z-code file is a compiled executable for the Z-Machine. A Blorb file contains audio, graphics, and other things in addition to the game wrapped up into a single file. It can also optionally contain the Z-Machine executable. If a plain Z-code file is supplied, then Frotz will check for a Blorb file with the same base name but an extension of .blb, .blorb, or .zblorb and load it if found.</p><p>If the file supplied on the command line is a Blorb file, then Frotz will check to see if a Z-code file is contained within. If not found, then Frotz will complain and exit.</p><p>An alternatively-named Blorb file can be supplied as the optional second parameter to the command line invocation.</p><p>If you want to play any of the games from Infocom that use sound or graphics, you will need to get a corresponding Blorb file from the Interactive Fiction Archive. See FURTHER INFORMATION below.</p><h2>DESCRIPTION</h2>
<p><b>Frotz</b> is a Z-Machine interpreter. The Z-machine is a virtual machine designed by Infocom to run all of their text adventures. It went through multiple revisions during the lifetime of the company, and two further revisions (V7 and V8) were created by Graham Nelson after the company's demise. The specification is now quite well documented; this version of <b>Frotz</b> supports version 1.1. See <b>Z-MACHINE STANDARDS</b> below.</p>
<p>This version of <b>Frotz</b> fully supports all these versions of the Z-Machine except for version 6. Version 6 is semi-supported by displaying the outlines of V6 graphics with the picture number in the bottom-right corner.</p>

<p>This manpage is for <b>Frotz</b> with the dumb interface. <b>Dumb Frotz</b> does not support sound-effects, graphics, colors, or even screen-handling (for instance, <b><a href="/docs/linux/man/3-curses/">curses</a></b>(3)). Its purpose is to provide a Z-machine interpreter with the absolute minimum system requirements or for applications where those features are not needed</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Watch attribute setting. Setting and clearing of attributes on objects will be noted in debugging messages.</dd> 
<dt><b>-A</b></dt> 
<dd>Watch attribute testing. Every time the Z-machine tests an attribute value, the test and the result will be reported.</dd> 
<dt><b>-f [irc | ansi | normal]</b></dt> 
<dd>Select type of format codes. <b>Dumb Frotz</b> can optionally mark up its output with codes for color, bold, underline, and so on. Currently, formatting codes for <b>irc</b> clients and <b>ansi</b> terminals are supported. Specifying <b>normal</b> or not using this flag at all will result in <b>Dumb Frotz's</b> normal behavior of not using any sort of markup.</dd> 
<dt><b>-h N</b></dt> 
<dd>Text height. Every N lines, a MORE prompt will be printed. Use of the <b>-m</b> option renders this option moot.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore fatal errors. If a Z-Machine interpreter encounters a zcode error such as division-by-zero or addressing an illegal object, the proper response is to abort execution. This is done because the zcode program doesn't have a clear idea of what is going on. There are some games out there that cause fatal errors because the authors were careless and used an interpreter that didn't properly check for errors. This option is intended to get around such bugs, but be warned that Strange Things may happen if fatal errors are not caught.</dd> 
<dt><b>-I N</b></dt> 
<dd>Set the interpreter number. Infocom designed the Z-machine such that a game could tell on what kind of machine the interpreter was running. See INTERPRETER NUMBER below.</dd> 
<dt><b>-L &lt;filename&gt;</b></dt> 
<dd>When the game starts, load this saved game file.</dd> 
<dt><b>-m</b></dt> 
<dd>Turn off MORE prompts. This can be desirable when using a printing terminal.</dd> 
<dt><b>-o</b></dt> 
<dd>Watch object movement. This option enables debugging messages from the interpreter which describe the moving of objects in the object tree.</dd> 
<dt><b>-O</b></dt> 
<dd>Watch object location. These debugging messages detail the locations of objects in the object tree.</dd> 
<dt><b>-p</b></dt> 
<dd>Plain ASCII output only. This inhibits the output of accented letters and other characters from the Latin-1 character set, replacing them with reasonable alternatives. This may be necessary on devices lacking these characters. The OE/oe dipthongs are missing from the Latin-1 set. These are handled as well.</dd> 
<dt><b>-P</b></dt> 
<dd>Alter the <i>@piracy</i> opcode. The <i>@piracy</i> opcode was never used by Infocom. This switch is really only useful for those who like to toy around with Z-code.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Suppress startup messages such as &quot;Loading zork1.z3&quot;.</dd> 
<dt><b>-r xxx</b></dt> 
<dd>Set runtime options. This option may be used repeatedly. See <b>CONFIGURATION</b> below. There is no need to prepend a backslash.</dd> 
<dt><b>-R &lt;path&gt;</b></dt> 
<dd>Restricted read/write. Reading and writing files will be restricted only to the provided path. Ordinarily <b>Frotz</b> will write or read its saves, transcripts, and move recordings in whatever path or directory the user provides when the <b>SAVE,</b> <b>SCRIPT,</b> or <b>RECORDING</b> commands are given. This can be undesirable if <b>Frotz</b> is run in a restricted environment, by a front end, or by a chatbot. This option will cause <b>Frotz</b> to write or read only to the provided path and nowhere else. Then the controlling process can then watch that directory for changes and need not worry about someone scribbling or snooping who-knows-where.</dd> 
<dt><b>-s N</b></dt> 
<dd>Set the random number seed value. The given seed value is used as the initial seed value on every restart. By default, the random number generator is initialized based on the system clock; this allows you to make the random number generator predictable, for use in recorded scripts or debugging. For instance, <b>Curses</b> makes random decisions before the first input (such that the hot key Alt-S does not really help).</dd> 
<dt><b>-S N</b></dt> 
<dd>Set the transcript width. By default your transcript files are formatted to a width of 80 columns per line, regardless of the current text width. This switch allows you to change this setting. In particular, use -S 0 to deactivate automatic line splitting in transcript files.</dd> 
<dt><b>-t</b></dt> 
<dd>Sets the Z-machine's <i>Tandy bit,</i> which may affect the behavior of certain Infocom games. For example, Zork I pretends not to have sequels, and Witness has its language toned down.</dd> 
<dt><b>-u N</b></dt> 
<dd>Sets the number of slots available for <b>Frotz's</b> multiple undo hotkey (see below). This defaults to twenty, which should be sufficient for most purposes. Setting too high a number here may be dangerous on machines with limited memory.</dd> 
<dt><b>-w N</b></dt> 
<dd>Manually sets the text width. This should not be necessary except in special circumstances.</dd> 
<dt><b>-x</b></dt> 
<dd>Expand the abbreviations &quot;g&quot;, &quot;x&quot;, and &quot;z&quot; to &quot;again&quot;, &quot;examine&quot;, and &quot;wait&quot;. This switch is for use with old Infocom games that lack these common abbreviations which were introduced in later games. Use it with caution: A few games might use &quot;g&quot;, &quot;x&quot; or &quot;z&quot; for different purposes.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information and exit. This will display the version of <b>Frotz,</b> some information about what's enabled and what's not, the commit date of the source code, and a <b><a href="/docs/linux/man/1-git/">git</a></b>(1) hash of that commit.</dd> 
<dt><b>-Z N</b></dt> 
<dd>Error checking mode. <br/> 0 = don't report errors. <br/> 1 = report first instance of an error. <br/> 2 = report all errors. <br/> 3 = exit after any error. <br/> Default is 1 (report first instance of an error).  </dd>
</dl> <h2>INTERPRETER NUMBER</h2>
<p>The interpreter number is a setting in the Z-machine header which is used to tell the game on what sort of machine the interpreter is running. <b>Frotz</b> will automatically choose the most appropriate number for a given Infocom-produced game. Should you want to override the number, the <b>-I</b> option is available.</p>
<p>An interpreter should choose the interpreter number most suitable for the machine it will run on. In Versions up to 5, the main consideration is that the behaviour of 'Beyond Zork' depends on the interpreter number (in terms of its usage of the character graphics font). In Version 6, the decision is more serious, as existing Infocom story files depend on interpreter number in many ways: moreover, some story files expect to be run only on the interpreters for a particular machine. There are, for instance, specifically Amiga versions. The DECSystem-20 was Infocom's own in-house mainframe.</p>
<p>For Infocom's four V6 games, the interpreter number will be automatically chosen based on the title and release number. Of course, this can be overridden at the command line.</p>
<p>Infocom used the following interpreter numbers:</p>
<dl> 
 
<dd><b>1  DECSystem 20</b> <br/> <b>2  Apple IIe</b> <br/> <b>3  Macintosh</b> <br/> <b>4  Amiga</b> <br/> <b>5  Atari ST</b> <br/> <b>6  IBM PC</b> <br/> <b>7  Commodore 128</b> <br/> <b>8  Commodore 64</b> <br/> <b>9  Apple IIc</b> <br/> <b>10 Apple IIgs</b> <br/> <b>11 Tandy Color</b>  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Unlike it's curses-using or SDL-using siblings, <b>dfrotz</b> does not use configuration files. All configuration is done on the command line or while <b>dfrotz</b> is running.</p> <h3>General Commands</h3>
<dl> 
<dt><b>\help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>\set</b></dt> 
<dd>Show the current values of runtime settings.</dd> 
<dt><b>\s</b></dt> 
<dd>Show the current contents of the whole screen.</dd> 
<dt><b>\d</b></dt> 
<dd>Discard the part of the input before the cursor.</dd> 
<dt><b>\wN</b></dt> 
<dd>Advance clock N/10 seconds, possibly causing the current and subsequent inputs to timeout.</dd> 
<dt><b>\w</b></dt> 
<dd>Advance clock by the amount of real time since this input started (times the current speed factor).</dd> 
<dt><b>\t</b></dt> 
<dd>Advance clock just enough to timeout the current input  </dd>
</dl> <h3>Reverse-Video Display Method Settings</h3>
<dl> 
<dt><b>\rn</b></dt> 
<dd>none</dd> 
<dt><b>\rc</b></dt> 
<dd>CAPS</dd> 
<dt><b>\rd</b></dt> 
<dd>doublestrike</dd> 
<dt><b>\ru</b></dt> 
<dd>underline  </dd>
</dl> <h3>Output Compression Settings</h3>
<dl> 
<dt><b>\cn</b></dt> 
<dd>none: show whole screen before every input.</dd> 
<dt><b>\cm</b></dt> 
<dd>max: show only lines that have new nonblank characters.</dd> 
<dt><b>\cs</b></dt> 
<dd>spans: like max, but emit a blank line between each span of screen lines shown.</dd> 
<dt><b>\chN</b></dt> 
<dd>Hide top N lines (orthogonal to above modes).  </dd>
</dl> <h3>Misc Settings</h3>
<dl> 
<dt><b>\sfX</b></dt> 
<dd>Set speed factor to X. (0 = never timeout automatically).</dd> 
<dt><b>\mp</b></dt> 
<dd>Toggle use of MORE prompts</dd> 
<dt><b>\ln</b></dt> 
<dd>Toggle display of line numbers.</dd> 
<dt><b>\lt</b></dt> 
<dd>Toggle display of the line type identification chars.</dd> 
<dt><b>\vb</b></dt> 
<dd>Toggle visual bell.</dd> 
<dt><b>\pb</b></dt> 
<dd>Toggle display of picture outline boxes.</dd> 
<dt>(Toggle commands can be followed by a 1 or 0 to set value ON or OFF.)</dt> 

</dl> <h3>Character Escapes</h3>
<dl> 
<dt><b>\\</b></dt> 
<dd>backslash</dd> 
<dt><b>\#</b></dt> 
<dd>backspace</dd> 
<dt><b>\[</b></dt> 
<dd>escape</dd> 
<dt><b>\_</b></dt> 
<dd>return</dd> 
<dt><b>\&lt;</b></dt> 
<dd>cursor-left</dd> 
<dt><b>\&gt;</b></dt> 
<dd>cursor-right</dd> 
<dt><b>\^</b></dt> 
<dd>cursor-up</dd> 
<dt><b>\.</b></dt> 
<dd>cursor-down</dd> 
<dt><b>\1..\0</b></dt> 
<dd>f1..f10</dd> 
<dt><b>\D..\X</b></dt> 
<dd>Standard Frotz hotkeys.</dd> 
<dt>use \H (help) to see the list of hotkeys.</dt> 

</dl> <h3>Line Type Identification Characters</h3> <h3>Input lines (untimed)</h3>
<dl> 
<dt><b>&gt;</b></dt> 
<dd>A regular line-oriented input</dd> 
<dt><b>)</b></dt> 
<dd>A single-character input</dd> 
<dt><b>}</b></dt> 
<dd>A line input with some input before the cursor. Use \d to discard it.</dd>
</dl> <h3>Input lines (timed)</h3>
<dl> 
<dt><b>T</b></dt> 
<dd>A regular line-oriented input</dd> 
<dt><b>t</b></dt> 
<dd>A single-character input</dd> 
<dt><b>D</b></dt> 
<dd>A line input with some input before the cursor. Use \d to discard it.</dd>
</dl> <h3>Output lines</h3>
<dl> 
<dt><b>]</b></dt> 
<dd>Output line that contains the cursor.</dd> 
<dt><b>.</b></dt> 
<dd>A blank line emitted as part of span compression.</dd> 
<dt><b> </b></dt> 
<dd>(blank) Any other output line.  </dd>
</dl> <h2>UNICODE</h2>
<p><b>Dumb Frotz</b> supports Unicode glyphs by way of UTF-8 if the terminal used supports UTF-8. If you prefer using xterm, start it as uxterm. This is a wrapper script that sets up xterm with UTF-8 locale. You can also manually tell an xterm to switch into UTF-8 mode by holding CTRL and the right mouse button to bring up the VT FONTS menu. Depending on how xterm was installed, you may see an option for &quot;UTF-8 Fonts&quot; which will allow Unicode to be properly displayed.</p>
<p>Getting normal xterm to behave like this all the time can vary from system to system. Other terminal emulators have their own ways of being set to use UTF-8 character encoding.</p>
<p>If you are using some sort of wrapper around <b>dfrotz,</b> and want to make use of Unicode, it is the responsibility of the wrapper to make sense of characters passed back and forth.</p>
 <h2>NON ASCII CHARACTERS</h2>
<p>Non-ASCII glyphs can be displayed without the use of UTF-8 by way of the ISO-8859-1 or ISO-8859-15 (Latin-1 or Latin-9) character sets. ISO-8859-15 is more or less identical to ISO-8859-1 except that the OE/oe dipthongs are supported, replacing the seldom-used 1/2 and 1/4 glyphs. See also <b><a href="/docs/linux/man/1-luit/">luit</a></b>(1) <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7) <b><a href="/docs/linux/man/7-iso_8859-1/">iso_8859-1</a></b>(7) and <b><a href="/docs/linux/man/7-iso_8859-15/">iso_8859-15</a></b>(7) for more information.</p>
 <h3>LOCALE</h3>
<p>An important means of ensuring the system knows to use UTF-8 is to make sure the locale is set appropriately. This is valid only when <b>Dumb Frotz</b> runs under Unix-ish systems.</p>
<p>Using the command <b>locale</b> will tell you what is currently in use. Using <b>locale -a</b> will show you what's available. Then set your LANG evironmental variable to something appropriate by using one of these commands:</p>
<dl> 
 
<dd>export LANG=C.UTF-8 <br/> export LANG=en_US.utf8</dd>
</dl>
<p>This can be put in your shell configuration file, be it <b>.profile,</b> <b>.bash_profile,</b> <b>.login,</b> <b>.bashrc,</b> or whatever. It can also be set system-wide in the equivalent files in <b>/etc.</b></p>
 <h3>SEE ALSO</h3>
<p><b>ash</b>(1) <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1) <b><a href="/docs/linux/man/1-ksh/">ksh</a></b>(1) <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1)</p>
 <h2>Z-MACHINE STANDARDS</h2>
<p><b>Frotz</b> complies with the Z-Machine Standard 1.1 of May 2006, revised February 2014. The authoritative version is found here: <br/> http://inform-fiction.org/zmachine/standards/z1point1/index.html</p>
<p>As of 1.1, an additional optional parameter <b>prompt</b> is allowed on Version 5 extended save/restore. This parameter allows a game to read or write an auxiliary (aux) file without prompting the player. See section 15 of the Standard for details. <b>Frotz</b> restricts such files to having an &quot;.aux&quot; filename extension. When the <b>-R</b> (restricted read/write) option is active, reads and writes through this mechanism are restricted to the provided path the same as all other file accesses.</p>
 <h2>ENVIRONMENT</h2>
<p>Unlike it's curses-using or SDL-using siblings, <b>dfrotz</b> does not search any path for game files.</p>
 <h2>FURTHER INFORMATION</h2>
<p>The <b>Frotz</b> homepage is at https://661.org/proj/if/frotz/.</p>
<p>A <b><a href="/docs/linux/man/1-git/">git</a></b>(1) repository of all versions of Unix Frotz from 2.32 to the bleeding edge is available for public perusal at <br/> <b>https://gitlab.com/DavidGriffith/frotz/.</b></p>
<p>The Interactive Fiction Archive, at <b>https://www.ifarchive.org/</b>, is a good place to find games to play with <b>Frotz.</b> To play Infocom's games that use graphics or sound, you'll need to get corresponding Blorb files from there. Various ports and builds for <b>Frotz</b> may also be found at the IF Archive.</p>
<p>Most distributions of Linux and BSD include <b>Frotz</b> in their package repositories.</p>
<p>It is distributed under the GNU General Public License version 2 or (at your option) any later version. <br/> <b>https://www.gnu.org/licenses/gpl-2.0.en.html</b></p>
<p>This software is offered as-is with no warranty or liability. If you find a bug or would like <b>Frotz</b> to do something it doesn't currently do, please visit the above Gitlab website and report your concerns.</p>
 <h2>CAVEATS</h2>
<p>The Z Machine itself has trouble with the concept of resizing a terminal. It assumes that once the text height and width are set, they will never change; even across saves. This made sense when 24x80 terminals were the norm and graphical user interfaces were mostly unknown. I'm fairly sure there's a way around this problem, but for now, don't resize an xterm in which <b>Frotz</b> is running. Also, you should try to make sure the terminal on which you restore a saved game has the same dimensions as the one on which you saved the game.</p>
<p>This manpage is not intended to tell users HOW to play interactive fiction. Refer to the file HOW_TO_PLAY included in the <b>Unix Frotz</b> documentation or visit one of the following sites:</p>
<dl> 
 
<dd>http://www.microheaven.com/ifguide/ <br/> http://www.brasslantern.org/beginners/ <br/> http://www.musicwords.net/if/how_to_play.htm <br/> http://ifarchive.org/  </dd>
</dl> <h2>BUGS</h2>
<p>This program has no bugs. no bugs. no bugs. no *WHAP* thank you. If you find one, please report it to the Gitlab site referenced above in <b>FURTHER INFORMATION.</b></p>
 <h2>AUTHORS</h2>
<p><b>Frotz</b> was written by Stefan Jokisch for MSDOS in 1995-7. <br/> The Unix port was done by Galen Hazelwood. <br/> The Unix port is currently maintained by David Griffith &lt;dave@661.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>frotz</b>(6) <b>sfrotz</b>(6) <b>nitfol</b>(6) <b>rezrov</b>(6) <b>jzip</b>(6) <b>xzip</b>(6) <b>inform</b>(1)</p>
