---
title: "xjdserver(1)"
name: "xjdserver"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xjdserver/"
description: "XJDIC – an electronic Japanese-English dictionary program (V2.4)"
---

<p>XJDIC – an electronic Japanese-English dictionary program (V2.4)</p>
<p><b>NB:</b> this man page contains a summary of the information in the <b>xjdic24.inf</b> file.</p>
 <h2>SYNOPSIS</h2>
<p>xjdic [ options ]</p><p>- The XJDIC stand-alone program, or client which allows a user to connect to the xjdserver via a network.</p><p>xjdserver [ options ]</p><p>- The XJDIC server, which carries out dictionary searches on behalf of clients.</p><p>xjdxgen [ options ] dictionary_file</p><p>- creates the .xjdx index file for dictionary files.</p><h2>DESCRIPTION</h2>
<p><b>XJDIC</b> is an electronic Japanese-English dictionary program designed to operate in the X11 window environment. In particular, it must run in an &quot;xterm&quot; environment which has Japanese language support such as provided by &quot;kterm&quot; or internationalized xterm, aixterm, etc.</p>
<p>It is based on <b>JDIC</b> and <b>JREADER</b> which were developed to run under MS-DOS on IBM PCs or clones.</p>
<p><b>XJDIC</b> functions as:</p>
<p>(a) an English to Japanese dictionary (eiwa jiten), searching for and displaying entries for key-words entered in English;</p>
<p>(b) a Japanese to English dictionary (waei jiten), searching for and displaying entries for keywords or phrases entered in Japanese (kanji, hiragana or katakana);</p>
<p>(c) a Japanese-English Character dictionary (kanei jiten), capable of selecting kanji characters by JIS code, radical, stroke count, Nelson Index number or reading, and displaying compounds containing that kanji.</p>
<p><b>XJDIC</b> is typically run in a window of its own. The user can then use it as a free-standing on-line dictionary. It can also be used as an accessory when reading or writing text in another window (e.g. reading the &quot;fj&quot; Japanese news groups.) Strings of text, either English or Japanese, can be moved to and from <b>XJDIC</b> using X11's mouse &quot;cut-and-paste&quot; operations.</p>
<p>All the Japanese displayed by XJDIC is in kana and kanji, so if you cannot read at least hiragana and katakana, this is not the program for you. The author has no intention whatsoever of producing a version using romanized Japanese.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<p>Each option begins with a separate &quot;-&quot; identifier. Options are tagged: CL, SA or SV according to whether they are applicable to the Client, Stand-alone or Server versions. Many of the options can also be set in the <b>.xjdicrc</b> file.</p>
<p><b>-h</b> [CL,SV,SA]</p>
<dl> 
 
<dd>display list of options and exit.</dd>
</dl>
<p><b>-E</b> [CL,SA]</p>
<dl> 
 
<dd>instruct the program that it is in EUC mode, and refrain from interpreting the 3-byte kanji of the JIS X 0212 set, which starts with a hex 8F, as Shift-JIS.  </dd>
</dl>
<p><b>-v</b> [CL,SA]</p>
<dl> 
 
<dd>disable the verb de-inflection function.  </dd>
</dl>
<p><b>-V</b> [CL,SA]</p>
<dl> 
 
<dd>disable the use of reverse-video in the display of matches.  </dd>
</dl>
<p><b>-c control_file</b> [CL,SV,SA]</p>
<dl> 
 
<dd>specify the path and name of a control file to be used instead of the default &quot;.xjdicrc&quot; file.  </dd>
</dl>
<p><b>-d dictionary_file</b> [SV,SA]</p>
<dl> 
 
<dd>specify a dictionary file to use (up to 9 may be specified.)  </dd>
</dl>
<p><b>-k kanji_file</b> [SV,SA]</p>
<dl> 
 
<dd>specify a kanji data file to use.  </dd>
</dl>
<p><b>-j j/e/s</b> [CL,SA]</p>
<dl> 
 
<dd>Specify the output coding for Japanese text (j=JIS, e=EUC, s=Shift-JIS)  </dd>
</dl>
<p><b>-P port_no</b> [CL,SV]</p>
<dl> 
 
<dd>instruct the client/server version to use UDP port nnnnn, instead of the default port (47512).  </dd>
</dl>
<p><b>-S server_address</b> [CL]</p>
<dl> 
 
<dd>instruct the client that the server is to be found at the specified network address.  </dd>
</dl>
<p><b>-C clipboard_file</b> [CL,SA]</p>
<dl> 
 
<dd>the name of the file to use as the clipboard.  </dd>
</dl>
<p><b>-K</b> [SV]</p>
<dl> 
 
<dd>prevent the server from establishing itself as a daemon.   </dd>
</dl> <h2>KEYBOARD COMMANDS</h2>
<p><b>XJDIC</b> operates by entering text strings of English or Japanese, upon which the matching dictionary entries are displayed. As well, a range of single-character control commands are available to modify the program operation.</p>
<p>The commands are:</p>
<p><b>?</b></p>
<dl> 
 
<dd>display a summary of the keyboard commands</dd>
</dl>
<p><b>!</b></p>
<dl> 
 
<dd>display the GNU GPL document.</dd>
</dl>
<p><b>#</b></p>
<dl> 
 
<dd>engage the romaji to katakana conversion feature for the subsequent input.</dd>
</dl>
<p><b>@</b></p>
<dl> 
 
<dd>engage the romaji to hiragana conversion feature for the subsequent input.</dd>
</dl>
<p><b>&amp;</b></p>
<dl> 
 
<dd>toggle kana-input mode.</dd>
</dl>
<p><b>/</b></p>
<dl> 
 
<dd>toggle the display jukugo with a kanji in a non-initial position mode.</dd>
</dl>
<p><b>\ </b></p>
<dl> 
 
<dd>go into kanji dictionary mode (see below.)</dd>
</dl>
<p><b>|</b></p>
<dl> 
 
<dd>toggle unedited output mode.</dd>
</dl>
<p><b>=</b></p>
<dl> 
 
<dd>switch the active dictionary to the next in the list.</dd>
</dl>
<p><b>^</b></p>
<dl> 
 
<dd>switch the active dictionary to the previous one in the list.</dd>
</dl>
<p><b>_</b></p>
<dl> 
 
<dd>select an active dictionary by number.</dd>
</dl>
<p><b>$</b></p>
<dl> 
 
<dd>specify a list of dictionary numbers to use in global-search mode.</dd>
</dl>
<p><b>%</b></p>
<dl> 
 
<dd>toggle global search mode.</dd>
</dl>
<p><b>`</b></p>
<dl> 
 
<dd>toggle multiple dictionary display within global search mode.</dd>
</dl>
<p><b>*</b></p>
<dl> 
 
<dd>display buffer-usage statistics (only for the stand-alone version with paged I/O)</dd>
</dl>
<p><b>[</b></p>
<dl> 
 
<dd>toggle exact-match mode.</dd>
</dl>
<p><b>}</b></p>
<dl> 
 
<dd>toggle reverse-video display of matched strings mode.</dd>
</dl>
<p><b>+</b></p>
<dl> 
 
<dd>toggle selection of priority keys in the dictionary.</dd>
</dl>
<p><b>]</b></p>
<dl> 
 
<dd>initiate search of the extension file (none available yet!).</dd>
</dl>
<p><b>'</b></p>
<dl> 
 
<dd>clear the current one-off filter (if any) and prompt for another.</dd>
</dl>
<p><b>;</b></p>
<dl> 
 
<dd>set/clear general filters (as specified in the control file.)</dd>
</dl>
<p><b>{</b></p>
<dl> 
 
<dd>enter clipboard mode (all search keys will now be taken from the clipboard file.)</dd>
</dl>
<p><b>:</b></p>
<dl> 
 
<dd>toggle verb-deinflection mode</dd>
</dl>
<p><b>-</b></p>
<dl> 
 
<dd>toggle long kanji display mode.</dd>
</dl> <h2>Kanji Search Mode</h2>
<p>Kanji Search Mode is entered using the `´ command. In this mode, keys are entered which match against fields in the Kanji database.</p>
<p>The keys are:</p>
<p><b>kana</b></p>
<dl> 
 
<dd>(use the @ or # prefixes to key hiragana or katakana.)</dd>
</dl>
<p><b>jxxxx</b></p>
<dl> 
 
<dd>a hex JIS code for a kanji</dd>
</dl>
<p><b>jhxxxx</b></p>
<dl> 
 
<dd>a hex JIS code for a kanji from the JIS X 212-1990 supplementary kanji.</dd>
</dl>
<p><b>jknnnn</b></p>
<dl> 
 
<dd>a numeric <b>kuten</b> code for a kanji.</dd>
</dl>
<p><b>jknnnn</b></p>
<dl> 
 
<dd>a numeric <b>kuten</b> code for a kanji from the JIS X 212-1990 supplementary kanji.</dd>
</dl>
<p><b>jsxxxx</b></p>
<dl> 
 
<dd>a hex Shift-JIS code for a kanji.</dd>
</dl>
<p>followed by one of the <b>KANJIDIC</b> codes, such as Snn, Bnn, Vnnnn, etc.</p>
<p><b>m</b></p>
<dl> 
 
<dd>followed by the English &quot;sense&quot; or &quot;meaning&quot; of the kanji.</dd>
</dl>
<p><b>r</b></p>
<dl> 
 
<dd>to initiate a display of the radicals and their numbers.</dd>
</dl>
<p><b>l</b></p>
<dl> 
 
<dd>to enter the multi-radical selection mode.</dd>
</dl> <h2>Multi-Radical Mode</h2>
<p>This is a sub-mode with the kanji selection mode. Radical elements are entered, and the kanji which match that combination of elements are either displayed, or their number reported.</p>
<p>The commands in the mode are:</p>
<p><b>r</b></p>
<dl> 
 
<dd>display the table of radical elements</dd>
</dl>
<p><b>radical</b></p>
<dl> 
 
<dd>add this element to the table.</dd>
</dl>
<p><b>dn</b></p>
<dl> 
 
<dd>remove the nth element from the table.</dd>
</dl>
<p><b>sn</b></p>
<dl> 
 
<dd>restrict the selection to kanji with n strokes</dd>
</dl>
<p><b>s-n</b></p>
<dl> 
 
<dd>restrict the selection to kanji with &lt;= n strokes</dd>
</dl>
<p><b>s+n</b></p>
<dl> 
 
<dd>restrict the selection to kanji with &gt;= n strokes</dd>
</dl>
<p><b>s0</b></p>
<dl> 
 
<dd>remove the kanji stroke restriction.</dd>
</dl>
<p><b>c</b></p>
<dl> 
 
<dd>clear the elements in the table</dd>
</dl>
<p><b>l</b></p>
<dl> 
 
<dd>force the display of currently matching kanji</dd>
</dl>
<p><b>v kanji</b></p>
<dl> 
 
<dd>display the elements of the specified kanji</dd>
</dl>
<p><b>x</b></p>
<dl> 
 
<dd>exit this mode.</dd>
</dl> <h2>CONTROL FILE</h2>
<p>Configuration of the XJDIC system is accomplished via the use of the <b>.xjdicrc(1)</b> file, or the file specified in the <b>-c</b> option.</p>
<p>The control-file contains a number of directives which establish the working dictionaries and files, and also set some of the operating modes.</p>
<p>The control file directives are:</p>
<p><b>filt</b> [SA,CL]</p>
<dl> 
 
<dd>set up filter details (see the FILTERS section in the xjdic24.inf file.)</dd>
</dl>
<p><b>omode e/j/s</b> [SA,CL]</p>
<dl> 
 
<dd>set the screen output codes to EUC, JIS or Shift-JIS</dd>
</dl>
<p><b>kanamode</b> [SA,CL]</p>
<dl> 
 
<dd>set the initial default input mode to hiragana</dd>
</dl>
<p><b>exactmatch</b> [SA,CL]</p>
<dl> 
 
<dd>toggles the exact match option</dd>
</dl>
<p><b>dicdir path_name</b> [SA,SV,CL]</p>
<dl> 
 
<dd>set the location of the dictionary and data files. The program will try this directory first, followed by the local operating directory. Affects all files except the clipboard and the control file itself. Note that this line should occur *before* any dicfile, etc. lines.</dd>
</dl>
<p><b>dicfile path_name</b> [SA,SV]</p>
<dl> 
 
<dd>dictionary name (default: edict)</dd>
</dl>
<p><b>kdicfile path_name</b> [SA,SV]</p>
<dl> 
 
<dd>kanji dictionary name (default: kanjidic)</dd>
</dl>
<p><b>romfile path_name</b> [SA,CL]</p>
<dl> 
 
<dd>romaji conversion file (default: romkana.cnv)</dd>
</dl>
<p><b>verbfile path_name</b> [SA,CL]</p>
<dl> 
 
<dd>conjugation file (default: vconj)</dd>
</dl>
<p><b>radfile path_name</b> [SA,CL]</p>
<dl> 
 
<dd>radical/bushu no. file (default: radicals.tm)</dd>
</dl>
<p><b>radkfile path_name</b> [SA,CL]</p>
<dl> 
 
<dd>radical/kanji file for the multi-radical search (default: radkfile)</dd>
</dl>
<p><b>jverb on|off</b> [SA,CL]</p>
<dl> 
 
<dd>enable or disable the verb de-inflection function</dd>
</dl>
<p><b>kdnoshow ABCDE...</b> [SA,CL]</p>
<dl> 
 
<dd>declaration of the KANJIDIC fields to be suppressed from the display. For example, &quot;kdnoshow YMQ&quot; will prevent the display of the Pin-Yin information and the Four-Corner and Morohashi indices.</dd>
</dl>
<p><b>exlist and from but .... ....</b></p>
<dl> 
 
<dd>declaration of common words of 3 or more letters to be excluded from the XJDXGEN generation of an .xjdx file. There can be more than one &quot;exlist&quot; line in the file.</dd>
</dl>
<p><b>clipfile</b> [SA,CL]</p>
<dl> 
 
<dd>specify the name of a clipboard file to use.</dd>
</dl>
<p><b>gnufile</b> [SA,CL]</p>
<dl> 
 
<dd>specify the name of GNU Public Licence file (default is &quot;gnu_licence&quot;.)</dd>
</dl>
<p><b>rvdisplay on | off</b> [SA,CL]</p>
<dl> 
 
<dd>specify the initial setting of the reverse video display of matches. (Default is ON)</dd>
</dl>
<p>Note that some of these are also command-line options. If both are used, the control-file request takes precedence.</p>
 <h2>FILES</h2>
<p>Apart from the .xjdicrc control file, <b>XJDIC</b> requires five other files:</p>
<p><b>radicals.tm</b></p>
<dl> 
 
<dd>the list of bushu numbers and descriptive kanji</dd>
</dl>
<p><b>romkana.cnv</b></p>
<dl> 
 
<dd>the list of romaji to kana mappings used in the input conversion routines.</dd>
</dl>
<p><b>vconj</b></p>
<dl> 
 
<dd>the verb/adjective inflections used to identify the dictionary forms of words prior to lookup.</dd>
</dl>
<p><b>radkfile</b></p>
<dl> 
 
<dd>the file of radicals used in the multi-radical kanji search function, and the kanji matching each radical.</dd>
</dl>
<p><b>kanjstroke</b></p>
<dl> 
 
<dd>file of kanji and their stroke-counts, extracted from the kanjidic file.</dd>
</dl>

 <h2>ENVIRONMENT</h2>
<p>The file <b>.xjdicrc(1)</b> defines the locations of the files above. The programs all seek this file in the current working directory, the HOME directory, or in the directory specified by the XJDIC environment variable.</p>
 <h2>INPUT METHOD</h2>
<p>As well as having its own romaji conversion facility, <b>XJDIC</b> can receive Japanese input from IM systems such as <b>kinput2.</b></p>
 <h2>BUGS</h2>
<p>Any spotted should be sent to the author.</p>
 <h2>AUTHOR</h2>
<p>Jim Breen &lt;jwb@dgs.monash.edu.au&gt;. This man page initially created by William F. Maton &lt;wmaton@enterprise.ic.gc.ca&gt; with material taken from xjdic24.inf, and extended by Jim.</p>
 <h2>ACKNOWLEDGMENTS</h2>
<p>Many, many people have assisted with <b>xjdic</b> since it first appeared as 1.0 in 1992. They are mentioned in the <b>xjdic24.inf</b> file.</p>
