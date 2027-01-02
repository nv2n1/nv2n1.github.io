---
title: "figlet-figlet(6)"
name: "figlet-figlet"
section: "6"
letter: "f"
url: "/docs/linux/man/6-figlet-figlet/"
description: "FIGlet – display large characters made up of ordinary screen characters"
---

<p>FIGlet – display large characters made up of ordinary screen characters</p>
 <h2>SYNOPSIS</h2>
<p>figlet [ -cklnoprstvxDELNRSWX ] [ -d fontdirectory ]</p><dl> 
 
<dd>[ <b>-f</b> <i>fontfile</i> ] [ <b>-m</b> <i>layoutmode</i> ]</dd> 
 
<dd>[ <b>-w</b> <i>outputwidth</i> ] [ <b>-C</b> <i>controlfile</i> ]</dd> 
 
<dd>[ <b>-I</b> <i>infocode</i> ] [ <i>message</i> ]  </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>FIGlet</b> prints its input using large characters (called ``FIGcharacters'') made up of ordinary screen characters (called ``sub-characters''). <b>FIGlet</b> output is generally reminiscent of the sort of ``signatures'' many people like to put at the end of e-mail and UseNet messages. It is also reminiscent of the output of some banner programs, although it is oriented normally, not sideways.</p>
<p><b>FIGlet</b> can print in a variety of fonts, both left-to-right and right-to-left, with adjacent FIGcharacters kerned and ``smushed'' together in various ways. <b>FIGlet</b> fonts are stored in separate files, which can be identified by the suffix ``<b>.flf</b>''. In systems with UTF-8 support <b>FIGlet</b> may also support TOIlet ``<b>.tlf</b>'' fonts. Most <b>FIGlet</b> font files will be stored in <b>FIGlet's</b> default font directory.</p>
<p><b>FIGlet</b> can also use ``control files'', which tell it to map certain input characters to certain other characters, similar to the Unix <b>tr</b> command. Control files can be identified by the suffix ``<b>.flc</b>''. Most <b>FIGlet</b> control files will be stored in <b>FIGlet's</b> default font directory.</p>
<p>You can store <b>FIGlet</b> fonts and control files in compressed form. See <b>COMPRESSED FONTS</b>.</p>
 <h2>USAGE</h2>
<p>Just start up <b>FIGlet</b> (type ``<b>figlet</b>'') and then type whatever you want. Alternatively, pipe a file or the output of another command through <b>FIGlet</b>, or put input on the command line after the options. See <b>EXAMPLES</b> for other things to do.</p>
 <h2>OPTIONS</h2>
<p><b>FIGlet</b> reads command line options from left to right, and only the last option that affects a parameter has any effect. Almost every option has an inverse, so that, for example, if <b>FIGlet</b> is customized with a shell <b>alias</b>, all the options are usually still available.</p>
<p>Commonly-used options are <b>-f</b>, <b>-c</b>, <b>-k</b>, <b>-t</b>, <b>-p</b> and <b>-v</b>.</p>

<dl> 
<dt><b>-f</b><i> fontfile</i></dt> 
<dd>Select the font. The <b>.flf</b> suffix may be left off of <i>fontfile</i>, in which case <b>FIGlet</b> automatically appends it. <b>FIGlet</b> looks for the file first in the default font directory and then in the current directory, or, if <i>fontfile</i> was given as a full pathname, in the given directory. If the <b>-f</b> option is not specified, <b>FIGlet</b> uses the font that was specified when it was compiled. To find out which font this is, use the <b>-I3</b> option.  </dd> 
<dt><b>-d</b><i> fontdirectory</i></dt> 
<dd>Change the default font directory. <b>FIGlet</b> looks for fonts first in the default directory and then in the current directory. If the <b>-d</b> option is not specified, <b>FIGlet</b> uses the directory that was specified when it was compiled. To find out which directory this is, use the <b>-I2</b> option.  </dd> 
<dt><b>-c</b></dt> 
 
<dt><b>-l</b></dt> 
 
<dt><b>-r</b></dt> 
 
<dt><b>-x</b></dt> 
<dd>These options handle the justification of <b>FIGlet</b> output. <b>-c</b> centers the output horizontally. <b>-l</b> makes the output flush-left. <b>-r</b> makes it flush-right. <b>-x</b> (default) sets the justification according to whether left-to-right or right-to-left text is selected. Left-to-right text will be flush-left, while right-to-left text will be flush-right. (Left-to-right versus right-to-left text is controlled by <b>-L</b>, <b>-R</b> and <b>-X</b>.)  </dd> 
<dt><b>-t</b></dt> 
 
<dt><b>-w</b><i> outputwidth</i></dt> 
<dd>These options control the <i>outputwidth</i>, or the screen width <b>FIGlet</b> assumes when formatting its output. <b>FIGlet</b> uses the <i>outputwidth</i> to determine when to break lines and how to center the output. Normally, <b>FIGlet</b> assumes 80 columns so that people with wide terminals won't annoy the people they e-mail <b>FIGlet</b> output to. <b>-t</b> sets the <i>outputwidth</i> to the terminal width. If the terminal width cannot be determined, the previous <i>outputwidth</i> is retained. <b>-w</b> sets the <i>outputwidth</i> to the given integer. An <i>outputwidth</i> of 1 is a special value that tells <b>FIGlet</b> to print each non-space FIGcharacter, in its entirety, on a separate line, no matter how wide it is.  </dd> 
<dt><b>-p</b></dt> 
 
<dt><b>-n</b></dt> 
<dd>These options control how <b>FIGlet</b> handles newlines. <b>-p</b> puts <b>FIGlet</b> into ``paragraph mode'', which eliminates some unnecessary line breaks when piping a multi-line file through <b>FIGlet</b>. In paragraph mode, <b>FIGlet</b> treats line breaks within a paragraph as if they were merely blanks between words. (Specifically, <b>-p</b> causes <b>FIGlet</b> to convert any newline which is not preceded by a newline and not followed by a space character into a blank.) <b>-n</b> (default) puts <b>FIGlet</b> back to normal, in which every newline <b>FIGlet</b> reads causes it to produce a line break.  </dd> 
<dt><b>-D</b></dt> 
 
<dt><b>-E</b></dt> 
<dd><b>-D</b> switches to the German (ISO 646-DE) character set. Turns `[', `\' and `]' into umlauted A, O and U, respectively. `{', `|' and `}' turn into the respective lower case versions of these. `~' turns into s-z. <b>-E</b> turns off <b>-D</b> processing. These options are deprecated, which means they probably will not appear in the next version of <b>FIGlet</b>.  </dd> 
<dt><b>-C</b><i> controlfile</i></dt> 
 
<dt><b>-N</b></dt> 
<dd>These options deal with <b>FIGlet</b> <i>controlfiles</i>. A <i>controlfile</i> is a file containing a list of commands that <b>FIGlet</b> executes each time it reads a character. These commands can map certain input characters to other characters, similar to the Unix <b>tr</b> command or the <b>FIGlet</b> <b>-D</b> option. <b>FIGlet</b> maintains a list of <i>controlfiles</i>, which is empty when <b>FIGlet</b> starts up. <b>-C</b> adds the given <i>controlfile</i> to the list. <b>-N</b> clears the <i>controlfile</i> list, cancelling the effect of any previous <b>-C</b>. <b>FIGlet</b> executes the commands in all <i>controlfiles</i> in the list. See the file <i>figfont.txt</i>, provided with FIGlet, for details on how to write a <i>controlfile</i>.  </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>-S</b></dt> 
 
<dt><b>-k</b></dt> 
 
<dt><b>-W</b></dt> 
 
<dt><b>-o</b></dt> 
<dd>These options control how <b>FIGlet</b> spaces the FIGcharacters that it outputs. <b>-s</b> (default) and <b>-S</b> cause ``smushing''. The FIGcharacters are displayed as close together as possible, and overlapping sub-characters are removed. Exactly which sub-characters count as ``overlapping'' depends on the font's <i>layoutmode</i>, which is defined by the font's author. <b>-k</b> causes ``kerning''. As many blanks as possible are removed between FIGcharacters, so that they touch, but the FIGcharacters are not smushed. <b>-W</b> makes <b>FIGlet</b> display all FIGcharacters at their full width, which may be fixed or variable, depending on the font. <p>The difference between <b>-s</b> and <b>-S</b> is that <b>-s</b> will not smush a font whose author specified kerning or full width as the default <i>layoutmode</i>, whereas <b>-S</b> will attempt to do so.</p> <p>If there is no information in the font about how to smush, or if the <b>-o</b> option is specified, then the FIGcharacters are ``overlapped''. This means that after kerning, the first subcharacter of each FIGcharacter is removed. (This is not done if a FIGcharacter contains only one subcharacter.)</p>  </dd> 
<dt><b>-m</b><i> layoutmode</i></dt> 
<dd>Specifies an explicit <i>layoutmode</i> between <b>1</b> and <b>63</b>. <i>Smushmodes</i> are explained in <i>figfont.txt</i>, which also provides complete information on the format of a <b>FIGlet</b> font. For the sake of backward compatibility with versions of <b>FIGlet</b> before 2.2, <b>-m0</b> is equivalent to <b>-k</b>, <b>-m-1</b> is equivalent to <b>-W</b>, and <b>-m-2</b> is equivalent to <b>-s</b>. The <b>-m</b> switch is normally used only by font designers testing the various <i>layoutmodes</i> with a new font.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>-I</b><i> infocode</i></dt> 
<dd>These options print various information about <b>FIGlet</b>, then exit. If several of these options are given on the command line, only the last is executed, and only after all other command-line options have been dealt with. <p><b>-v</b> prints version and copyright information, as well as a ``Usage: ...'' line. <b>-I</b> prints the information corresponding to the given <i>infocode</i> in a consistent, reliable (i.e., guaranteed to be the same in future releases) format. <b>-I</b> is primarily intended to be used by programs that use <b>FIGlet</b>. <i>infocode</i> can be any of the following.</p> </dd>
</dl> <dl> 
<dt><b>-1</b> Normal operation (default).</dt> 
<dd>This <i>infocode</i> indicates that <b>FIGlet</b> should operate normally, not giving any informational printout, printing its input in the selected font.</dd> 
<dt><b>0</b> Version and copyright.</dt> 
<dd>This is identical to <b>-v</b>.</dd> 
<dt><b>1</b> Version (integer).</dt> 
<dd>This will print the version of your copy of <b>FIGlet</b> as a decimal integer. The main version number is multiplied by 10000, the sub-version number is multiplied by 100, and the sub-sub-version number is multiplied by 1. These are added together, and the result is printed out. For example, <b>FIGlet</b> 2.2 will print ``<b>20200</b>'' , version 2.2.1 will print ``<b>20201</b>''. Similarly, version 3.7.2 would print ``<b>30702</b>''. These numbers are guaranteed to be ascending, with later versions having higher numbers. Note that the first major release of <b>FIGlet</b>, version 2.0, did not have the <b>-I</b> option.</dd> 
<dt><b>2</b> Default font directory.</dt> 
<dd>This will print the default font directory. It is affected by the <b>-d</b> option.</dd> 
<dt><b>3</b> Font.</dt> 
<dd>This will print the name of the font <b>FIGlet</b> would use. It is affected by the <b>-f</b> option. This is not a filename; the ``<b>.flf</b>'' suffix is not printed.</dd> 
<dt><b>4</b> Output width.</dt> 
<dd>This will print the value <b>FIGlet</b> would use for <i>outputwidth</i>, the number of columns wide <b>FIGlet</b> assumes the screen is. It is affected by the <b>-w</b> and <b>-t</b> options.</dd> 
<dt><b>5</b> Supported font formats.</dt> 
<dd>This will list font formats supported by <b>FIGlet .</b> Possible formats are ``<b>flf2</b>'' for FIGfont Version 2 <b>.flf</b> files and ``<b>tlf2</b>'' for TOIlet <b>.tlf</b> files.</dd>
<dd>If <i>infocode</i> is any other positive value, <b>FIGlet</b> will simply exit without printing anything.  </dd></dl>
<dl> 
<dt><b>-L</b></dt> 
 
<dt><b>-R</b></dt> 
 
<dt><b>-X</b></dt> 
<dd>These options control whether <b>FIGlet</b> prints left-to-right or right-to-left. <b>-L</b> selects left-to-right printing. <b>-R</b> selects right-to-left printing. <b>-X</b> (default) makes <b>FIGlet</b> use whichever is specified in the font file. <p>Once the options are read, if there are any remaining words on the command line, they are used instead of standard input as the source of text. This feature allows shell scripts to generate large letters without having to dummy up standard input files.</p> <p>An empty argument, obtained by two sequential quotes, results in a line break.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To use <b>FIGlet</b> with its default settings, simply type</p> <pre><b>example% figlet</b>
</pre><p>and then type whatever you like.</p><p>To change the font, use the <b>-f</b> option, for example,</p> <pre><b>example% figlet -f script</b>
</pre> <p>Use the <b>-c</b> option if you would prefer centered output:</p> <pre><b>example% figlet -c</b>
</pre> <p>We have found that the most common use of <b>FIGlet</b> is making up large text to be placed in e-mail messages. For this reason, <b>FIGlet</b> defaults to 80 column output. If you are using a wider terminal, and would like <b>FIGlet</b> to use the full width of your terminal, use the <b>-t</b> option:</p> <pre><b>example% figlet -t</b>
</pre> <p>If you don't want <b>FIGlet</b> to smush FIGcharacters into each other, use the <b>-k</b> option:</p> <pre><b>example% figlet -k</b>
</pre> <p>If <b>figlet</b> gets its input from a file, it is often a good idea to use <b>-p</b>:</p> <pre><b>example% figlet -p &lt; myfile</b>
</pre> <p>Of course, the above can be combined:</p> <pre><b>example% figlet -ptk -f shadow &lt; anotherfile</b>
<b>example% figlet -cf slant</b>
</pre> <p>Finally, if you want to have <b>FIGlet</b> take the input from the command line instead of a file:</p> <pre><b>example% figlet Hello world</b>
</pre>  <h3>Other Things to Try</h3>
<p>On many systems nice effects can be obtained from the <b>lean</b> font by piping it through <b>tr</b>. Some you might want to try are the following:</p>
 <pre><b>example% figlet -f lean | tr ' _/' ' ()'</b>
<b>example% figlet -f lean | tr ' _/' './\\'</b>
<b>example% figlet -f lean | tr ' _/' ' //'</b>
<b>example% figlet -f lean | tr ' _/' '/  '</b>
</pre> <p>Similar things can be done with the <b>block</b> font and many of the other <b>FIGlet</b> fonts.</p>
 <h2>COMPRESSED FONTS</h2>
<p>You can compress the fonts and controlfiles using the <b>zip</b> archiving program. Place only one font or controlfile in each archive, and rename the archive file (which will have a name ending in <b>.zip</b>) back to <b>.flf</b> or <b>.flc</b> as the case may be. If you don't rename the file appropriately, <b>FIGlet</b> won't be able to find it.</p>
<p><b>FIGlet</b> does not care what the filename within the <b>.zip</b> archive is, and will process only the first file.</p>
<p>The <b>.zip</b> format was chosen because tools to create and manipulate it are widely available for free on many platforms.</p>
 <h2>THE STANDARD FONTS</h2>
<p>Here are a few notes about some of the fonts provided with <i>FIGlet</i>. You can get many other font from the Web site <br/> http://www.figlet.org/ This location should also contain the latest version of <b>FIGlet</b> and other related utilities.</p>
<p>The font <i>standard</i> is the basic <b>FIGlet</b> font, used when no other font is specified. (This default can be changed when <b>FIGlet</b> is compiled on your system.) The <i>controlfiles</i> <i>8859-2</i>, <i>8859-3</i>, <i>8859-4</i>, and <i>8859-9</i> are provided for interpreting those character sets, also known as ISO Latin-2 through Latin-5 respectively. The character set 8859-1 (ISO Latin-1) is <b>FIGlet's</b> default and requires no special <i>controlfile</i>.</p>
<p>Closely related are the fonts <i>slant</i>, <i>shadow</i>, <i>small</i>, <i>smslant</i> (both small and slanted), <i>smshadow</i>, (both small and shadowed), and <i>big</i>. These fonts support only Latin-1, except that <i>big</i> supports Greek FIGcharacters as well; the <i>controlfiles</i> <i>frango</i> (for Greek text written in Latin characters, so-called ``<i>frangovlakhika</i>''), and <i>8859-7</i> (for mixed Latin/Greek text) are provided.</p>
<p>The <i>ivrit</i> font is a right-to-left font including both Latin and Hebrew FIGcharacters; the Latin characters are those of the <i>standard</i> font. The available <i>controlfiles</i> are <i>ilhebrew</i>, which maps the letters you get by typing on a U.S. keyboard as if it were a Hebrew keyboard; <i>ushebrew</i>, which makes a reasonable mapping from Latin letters to Hebrew ones; and <i>8859-8</i>, which supports mixed Latin/Hebrew text. <b>Warning:</b> <b>FIGlet</b> doesn't support bidirectional text, so everything will come out right-to-left, even Latin letters.</p>
<p>The fonts <i>terminal</i>, <i>digital</i>, and <i>bubble</i> output the input character with some decoration around it (or no decoration, in the case of <i>terminal</i>). The characters coded 128 to 159, which have varying interpretations, are output as-is. You can use the appropriate <i>controlfiles</i> to process Latin-2, Latin-3, or Latin-4 (but not Latin-5) text, provided your output device has screen or printer fonts that are appropriate for these character sets.</p>
<p>Two script fonts are available: <i>script</i>, which is larger than <i>standard</i>, and <i>smscript</i>, which is smaller.</p>
<p>The font <i>lean</i> is made up solely of `/' and `_' sub-characters; <i>block</i> is a straight (non-leaning) version of it.</p>
<p>The font <i>mini</i> is very small, and especially suitable for e-mail signatures.</p>
<p>The font <i>banner</i> looks like the output of the <b>banner</b> program; it is a capitals and small capitals font that doesn't support the ISO Latin-1 extensions to plain ASCII. It does, however, support the Japanese <i>katakana</i> syllabary; the <i>controlfile</i> <i>uskata</i> maps the upper-case and lower-case Latin letters into the 48 basic <i>katakana</i> characters, and the <i>controlfile</i> <i>jis0201</i> handles JIS 0201X (JIS-Roman) mixed Latin and <i>katakana</i> text. Furthermore, the <i>banner</i> font also supports Cyrillic (Russian) FIGcharacters; the <i>controlfile</i> <i>8859-5</i> supports mixed Latin and Cyrillic text, the <i>controlfile</i> <i>koi8r</i> supports the popular KOI8-R mapping of mixed text, and the <i>controlfile</i> <i>moscow</i> supports a sensible mapping from Latin to Cyrillic, compatible with the <i>moscow</i> font (not supplied).</p>
<p>The fonts <i>mnemonic</i> and <i>safemnem</i> support the mnemonic character set documented in RFC 1345. They implement a large subset of Unicode (over 1800 characters) very crudely, using ASCII-based mnemonic sequences, and are good for getting a quick look at UTF-8 unicode files, using the controlfile <i>utf8</i>.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FIGLET_FONTDIR</b></dt> 
<dd>If $<b>FIGLET_FONTDIR</b> is set, its value is used as a path to search for font files.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>file</i><b>.flf</b></dt> 
<dd><b>FIGlet</b> font file</dd> 
<dt><i>file</i><b>.flc</b></dt> 
<dd><b>FIGlet</b> control file  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>FIGlet's</b> diagnostics are intended to be self-explanatory. Possible messages are</p>
 <pre><b>Usage: ...</b>
<b>Out of memory</b>
<b>Unable to open font file</b>
<b>Not a FIGlet 2 font file</b>
<b>Unable to open control file</b>
<b>Not a FIGlet 2 control file</b>
<b>&quot;-t&quot; is disabled, since ioctl is not fully implemented.</b>
</pre> <p>This last message is printed when the <b>-t</b> option is given, but the operating system in use does not include the system call <b>FIGlet</b> uses to determine the terminal width.</p>
<p><b>FIGlet</b> also prints an explanatory message if the <b>-F</b> option is given on the command line. The earlier version of <b>FIGlet</b>, version 2.0, listed the available fonts when the <b>-F</b> option was given. This option has been removed from <b>FIGlet</b> 2.1. It has been replaced by the <b>figlist</b> script, which is part of the standard <b>FIGlet</b> package.</p>
 <h2>ORIGIN</h2>
<p>``<b>FIGlet</b>'' stands for ``Frank, Ian and Glenn's LETters''. Inspired by Frank's .sig, Glenn wrote (most of) it, and Ian helped.</p>
<p>Most of the standard <b>FIGlet</b> fonts were inspired by signatures on various UseNet articles. Since typically hundreds of people use the same style of letters in their signatures, it was often not deemed necessary to give credit to any one font designer.</p>
 <h2>BUGS</h2>
<p>Very little error checking is done on font and control files. While <b>FIGlet</b> tries to be forgiving of errors, and should (hopefully) never actually crash, using an improperly-formatted file with <b>FIGlet</b> will produce unpredictable output.</p>
<p><b>FIGlet</b> does not handle format characters in a very intelligent way. A tab character is converted to a blank, and vertical-tab, form-feed and carriage-return are each converted to a newline. On many systems, tabs can be handled better by piping files through <b>expand</b> before piping through <b>FIGlet</b>.</p>
<p><b>FIGlet</b> output is quite ugly if it is displayed in a proportionally-spaced font. I suppose this is to be expected.</p>
<p>Please report any errors you find in this man page or the program to &lt;info@figlet.org&gt;</p> <h2>WEBSITE AND MAILING LIST</h2>
<p>You can get many fonts which are not in the basic <b>FIGlet</b> package from the Web site http://www.figlet.org/ It should also contain the latest version of <b>FIGlet</b> and other utilities related to <b>FIGlet</b>.</p>
<p>There is a mailing list for <b>FIGlet</b> for general discussions about <b>FIGlet</b> and a place where you can ask questions or share ideas with other <b>FIGlet</b> users. It is also the place where we will publish news about new fonts, new software updates etc.</p>
<p>To subscribe or unsubscribe from the <b>FIGlet</b> mailing list, please send email to figlet-subscribe@figlet.org or figlet-unsubscribe@figlet.org or visit the following web page: http://www.figlet.org/mailman/listinfo/figlet</p>
 <h2>AUTHORS</h2>
<p>Glenn Chappell did most of the work. You can e-mail him but he is not an e-mail fanatic; people who e-mail Glenn will probably get answers, but if you e-mail his best friend:</p>
<p>Ian Chai, who <i>is</i> an e-mail fanatic, you'll get answers, endless conversation about the mysteries of life, invitations to join some 473 mailing lists and a free toaster. (Well, ok, maybe not the free toaster.)</p>
<p>Frank inspired this whole project with his .sig, but don't e-mail him; he's decidedly an un-e-mail-fanatic.</p>
<p>Gilbert &quot;The Mad Programmer&quot; Healton added the <b>-A</b> option for version 2.1.1. This option specified input from the command line; it is still allowed, but has no effect.</p>
<p>John Cowan added the <b>-o</b>, <b>-s</b>, <b>-k</b>, <b>-S</b>, and <b>-W</b> options, and the support for Unicode mapping tables, ISO 2022/HZ/Shift-JIS/UTF-8 input, and compressed fonts and control files. He also revised this documentation, with a lot of input from Paul Burton.</p>
<p>Claudio Matsuoka added the support for <b>.tlf</b> files for version 2.2.4 and performs random hacks and bugfixes.</p>
<p>As a fan of FIGlet, Christiaan Keet revised the official FIGlet documentation and set up the new FIGlet website at http://www.figlet.org/ (and the corresponding ftp://ftp.figlet.org/pub/figlet/)</p>
 <h2>SEE ALSO</h2>
<p><b>figlist</b>(6), <b>chkfont</b>(6), <b>showfigfonts</b>(6), <b>toilet</b>(1)</p>
