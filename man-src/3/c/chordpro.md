---
title: "ChordPro(3)"
name: "chordpro"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chordpro/"
description: "ChordPro – A lyrics and chords formatting program"
---

<p>ChordPro – A lyrics and chords formatting program</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MChordpro -e run -- [ options ] [ file ... ]</code></pre><p>When the associated chordpro program has been installed correctly:</p><pre><code>  chordpro [ options ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chordpro</b> will read one or more text files containing the lyrics of one or many songs plus chord information. <b>chordpro</b> will then generate a photo-ready, professional looking, impress-your-friends sheet-music suitable for printing on your nearest printer.</p>
<p>Typical ChordPro input:</p>

<pre>    {title: Swing Low Sweet Chariot}
    {subtitle: Traditional}
    {start_of_chorus}
    Swing [D]low, sweet [G]chari[D]ot,
    Comin' for to carry me [A7]home.
    Swing [D7]low, sweet [G]chari[D]ot,
    Comin' for to [A7]carry me [D]home.
    {end_of_chorus}
    # Verse
    I [D]looked over Jordan, and [G]what did I [D]see,
    Comin' for to carry me [A7]home.
    A [D]band of angels [G]comin' after [D]me,
    Comin' for to [A7]carry me [D]home.
    {c: Chorus}
</pre>
<p><b>chordpro</b> is a rewrite of the Chordii program.</p>
<p>For more information about the ChordPro file format, see &lt;https://www.chordpro.org&gt;.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>--about</b> (short: <b>-A</b>)</dt> 
<dd>Prints version information about the ChordPro program. No other processing will be done.</dd> 
<dt><b>--back-matter=</b><i>FILE</i></dt> 
<dd>Appends the contents of the named PDF document to the output. This can be used to produce documents with back matter pages.</dd> 
<dt><b>--config=</b><i>JSON</i> (shorter: <b>--cfg</b>)</dt> 
<dd>A JSON file that defines the behaviour of the program and the layout of the output. See ChordPro::Config for details. <p>This option may be specified more than once. Each additional config file overrides the corresponding definitions that are currently active.</p> </dd> 
<dt><b>--cover=</b><i>FILE</i></dt> 
<dd>Prepends the contents of the named PDF document to the output. This can be used to add cover pages. <p>See also <b>--title</b>.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>When generating PDF output, also write a CSV file with titles and page numbers. Some tools, e.g., MobileSheets, can use the CSV to process the PDF as a collection of independent songs. <p>The CSV has the same name as the PDF, with extension &quot;.pdf&quot; replaced by &quot;.csv&quot;.</p> </dd> 
<dt><b>--decapo</b></dt> 
<dd>Eliminate capo settings by transposing the song.</dd> 
<dt><b>--diagrams=</b><i>WHICH</i></dt> 
<dd>Prints diagrams of chords used in a song. <p><i>WHICH</i> can be &quot;all&quot; to print all chords used, &quot;user&quot; to only print the user-defined chords, and &quot;none&quot; to suppress printing of chord diagrams.</p> </dd> 
<dt><b>--encoding=</b><i>ENC</i></dt> 
<dd>Specify the encoding for input files. Default is UTF-8. ISO-8859.1 (Latin-1) encoding is automatically sensed.</dd> 
<dt><b>--filelist=</b><i>FILE</i></dt> 
<dd>Read the names of the files to be processed from the named file. <p>This option may be specified multiple times.</p> <p>Song file names listed on the command line are processed <i>after</i> the files from the filelist arguments.</p> </dd> 
<dt><b>--front-matter=</b><i>FILE</i></dt> 
<dd>Prepends the contents of the named PDF document to the output. This can be used to produce documents with front matter pages.</dd> 
<dt><b>--lyrics-only</b> (short: <b>-l</b>)</dt> 
<dd>Only prints lyrics. All chords are suppressed. <p>Useful to make prints for singers and other musicians that do not require chords.</p> </dd> 
<dt><b>--no-csv</b></dt> 
<dd>Suppresses generating the CSV file. See <b>--toc</b>.</dd> 
<dt><b>--no-strict</b></dt> 
<dd>Enables liberal interpretation of the input with regard to the ChordPro standard. Most notably, unknown directives will not not flagged as warnings but silently ignored. <p>This makes it more convenient to process ChordPro files have custom directives.</p> </dd> 
<dt><b>--no-toc</b></dt> 
<dd>Suppresses the table of contents. See <b>--toc</b>.</dd> 
<dt><b>--output=</b><i>FILE</i> (short: <b>-o</b>)</dt> 
<dd>Designates the name of the output file where the results are written to. <p>The filename extension determines the type of the output. It should correspond to one of the backends that are currently supported:</p> </dd>
</dl> <dl> 
<dt>pdf</dt> 
<dd>Portable document format (PDF).</dd> 
<dt>txt</dt> 
<dd>A textual representation of the input, mostly for visual inspection.</dd> 
<dt>cho</dt> 
<dd>A functional equivalent version of the ChordPro input.</dd>
</dl> 
<dl> 
<dt><b>--start-page-number=</b><i>N</i> (short: <b>-p</b>)</dt> 
<dd>Sets the starting page number for the output.</dd> 
<dt><b>--strict</b></dt> 
<dd>Requires the input to be strictly compliant to the ChordPro standard. <p>This is enabled by default. See also <b>--nostrict</b>.</p> </dd> 
<dt><b>--subtitle=</b><i>XXX</i></dt> 
<dd>Subtitle (for songbooks).</dd> 
<dt><b>--title=</b><i>XXX</i></dt> 
<dd>Title (for songbooks). <p>If specified and a table of contents is requested, a nice coverpage will be added.</p> <p>Note that <b>--title</b> overrides <b>--cover</b>.</p> </dd> 
<dt><b>--toc</b> (short: <b>-i</b>)</dt> 
<dd>Includes a table of contents. <p>By default a table of contents is included in the PDF output when it contains more than one song.</p> </dd> 
<dt><b>--transpose=</b><i>XX</i> (short: -x)</dt> 
<dd><i>XX</i> must be a number in the range -24 .. +24, optionally followed by one of &quot;s&quot;, or &quot;f&quot;. <p>Transposes all songs by the given number of semi-tones. A positive number transposes up, a negative number transposes down.</p> <p>If the resultant key requires accidentals the postfix controls whether sharps or flats are used. See the docs.</p> </dd> 
<dt><b>--version</b> (short: <b>-V</b>)</dt> 
<dd>Prints the program version and exits.</dd>
</dl> <h3>Chordii compatibility options</h3>
<p>The following Chordii command line options are recognized. Note that not all of them actually do something.</p>
<p>Options marked with * are better specified in the config file.</p>
<p><b>Note:</b> Chordii used the term _grid_ for chord diagrams. It should not be confused with ChordPro grids.</p>
<dl> 
<dt><b>--text-font=</b><i>FONT</i> (short: <b>-T</b>) *</dt> 
<dd>Sets the font used to print lyrics and comments. <p><i>FONT</i> can be either a full path name to a TrueType font file, or the name of one of the standard fonts. See section &quot;FONTS&quot; for more details.</p> </dd> 
<dt><b>--text-size=</b><i>N</i> (short: <b>-t</b>) *</dt> 
<dd>Sets the font size for lyrics and comments.</dd> 
<dt><b>--chord-font=</b><i>FONT</i> (short: <b>-C</b>) *</dt> 
<dd>Sets the font used to print the chord names. <p><i>FONT</i> can be either a full path name to a TrueType font file, or the name of one of the standard fonts. See section &quot;FONTS&quot; for more details.</p> </dd> 
<dt><b>--chord-size=</b><i>N</i> (short: <b>-c</b>) *</dt> 
<dd>Sets the font size for the chord names.</dd> 
<dt><b>--chord-grid-size=</b><i>N</i> (short: <b>-s</b>) *</dt> 
<dd>Sets the total width of a chord diagram.</dd> 
<dt><b>--chord-grids</b></dt> 
<dd>Prints chord diagrams of all chords used in a song.</dd> 
<dt><b>--no-chord-grids</b> (short: <b>-G</b>) *</dt> 
<dd>Disables printing of chord diagrams of the chords used in a song.</dd> 
<dt><b>--easy-chord-grids</b></dt> 
<dd>Not supported.</dd> 
<dt><b>--no-easy-chord-grids</b> (short: <b>-g</b>)</dt> 
<dd>Not supported.</dd> 
<dt><b>--chord-grids-sorted</b> (short: <b>-S</b>) *</dt> 
<dd>Prints chord diagrams of the chords used in a song, ordered by key and type.</dd> 
<dt><b>--no-chord-grids-sorted</b> *</dt> 
<dd>Prints chord diagrams in the order they appear in the song.</dd> 
<dt><b>--user-chord-grids</b> *</dt> 
<dd>Prints chord diagrams of all user defined chords used in a song.</dd> 
<dt><b>--even-pages-number-left</b> (short <b>-L</b>)</dt> 
<dd>Not supported. Use &quot;pdf.even-odd-pages&quot; in the config instead.</dd> 
<dt><b>--odd-pages-number-left</b></dt> 
<dd>Not supported. Use &quot;pdf.even-odd-pages&quot; in the config instead.</dd> 
<dt><b>--page-size=</b><i>FMT</i> (short: <b>-P</b>) *</dt> 
<dd>Specifies the page size for the PDF output, e.g. &quot;a4&quot; (default), &quot;letter&quot;.</dd> 
<dt><b>--single-space</b> (short <b>-a</b>)) *</dt> 
<dd>When a lyrics line has no chords associated, suppresses the vertical space normally occupied by the chords.</dd> 
<dt><b>--vertical-space=</b><i>N</i> (short: <b>-w</b>) *</dt> 
<dd>Adds some extra vertical space between the lines.</dd> 
<dt><b>--2-up</b> (short: <b>-2</b>)</dt> 
<dd>Not supported.</dd> 
<dt><b>--4-up</b> (short: <b>-4</b>)</dt> 
<dd>Not supported.</dd> 
<dt><b>--page-number-logical</b> (short: <b>-n</b>)</dt> 
<dd>Not supported.</dd> 
<dt><b>--dump-chords</b> (short: <b>-D</b>)</dt> 
<dd>Dumps a list of built-in chords in a form dependent of the backend used. The PDF backend will produce neat pages of chord diagrams. The ChordPro backend will produce a list of &quot;define&quot; directives.</dd> 
<dt><b>--dump-chords-text</b> (short: <b>-d</b>)</dt> 
<dd>Dumps a list of built-in chords in the form of &quot;define&quot; directives, and exits.</dd>
</dl> <h3>Configuration options</h3>
<p>See ChordPro::Config for details about the configuration files.</p>
<p>Note that missing default configuration files are silently ignored. Also, <b>chordpro</b> will never create nor write configuration files.</p>
<dl> 
<dt><b>--nosongconfig</b></dt> 
<dd>Don't use song specific config files, even if they exist.</dd> 
<dt><b>--sysconfig=</b><i>CFG</i></dt> 
<dd>Designates a system specific config file. <p>The default system config file depends on the operating system and user environment. A common value is &quot;/etc/chordpro.json&quot; on Linux systems.</p> <p>This is the place where the system manager can put settings like the paper size, assuming that all printers use the same size.</p> </dd> 
<dt><b>--nosysconfig</b></dt> 
<dd>Don't use the system specific config file, even if it exists.</dd> 
<dt><b>--userconfig=</b><i>CFG</i></dt> 
<dd>Designates the config file for the user. <p>The default user config file depends on the operating system and user environment. Common values are &quot;$HOME/.config/chordpro/chordpro.json&quot; and &quot;$HOME/.chordpro/chordpro.json&quot;, where $HOME indicates the user home directory.</p> <p>Here you can put settings for your preferred fonts and other layout parameters that you want to apply to all <b>chordpro</b> runs.</p> </dd> 
<dt><b>--nouserconfig</b></dt> 
<dd>Don't use the user specific config file, even if it exists.</dd> 
<dt><b>--config=</b><i>CFG</i> (shorter: <b>--cfg</b>)</dt> 
<dd>Designates the config file specific for this run. <p>Default is a file named &quot;chordpro.json&quot; in the current directory.</p> <p>Here you can put settings that apply to the files in this directory only.</p> <p>You can specify multiple config files. The settings are accumulated.</p> </dd> 
<dt><b>--noconfig</b></dt> 
<dd>Don't use the specific config file, even if it exists.</dd> 
<dt><b>--define=</b><i>item</i></dt> 
<dd>Sets a configuration item. <i>item</i> must be in the format of colon-separated configuration keys, an equal sign, and the value. For example, the equivalent of <b>--diagrams=none</b> is <b>--define=diagrams.show=0</b>. <p><b>--define</b> may be used multiple times to set multiple items.</p> </dd> 
<dt><b>--no-default-configs</b> (short: <b>-X</b>)</dt> 
<dd>Do not use any config files except the ones mentioned explicitly on the command line. <p>This guarantees that the program is running with the default configuration.</p> </dd> 
<dt><b>--print-template-config</b></dt> 
<dd>Prints a simplified template configuration to standard output, and exits. The configuration is commented to explain its contents. <p>The config contains most of the ChordPro configuration items, all commented out. It is easy to get started with configuring ChordPro by enabling and modifyng just a few items at a time.</p> </dd> 
<dt><b>--print-default-config</b></dt> 
<dd>If used once, behaves like `--print-template-config`. This is to avoid confusing novice users. <p>To get the full default configuration, repeat this option.</p> </dd> 
<dt><b>--print-final-config</b></dt> 
<dd>Prints the final configuration (after processing all system, user and other config files) to standard output, and exits.</dd> 
<dt><b>--convert-config=</b><i>file</i></dt> 
<dd>This option requires a single file name argument. <p>The specified config file is loaded and immedeately written out in standard format, including schema comments. After this, the program exits. <b>No songs are processed.</b></p> <p>Output goes to standard output unless `--output` is used to specify an alternative.</p> <p>All other options are ignored.</p> </dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt><b>--help</b> (short: -h)</dt> 
<dd>Prints a help message. No other output is produced.</dd> 
<dt><b>--manual</b></dt> 
<dd>Prints the manual page. No other output is produced.</dd> 
<dt><b>--ident</b></dt> 
<dd>Shows the program name and version.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Provides more verbose information of what is going on.</dd>
</dl> <h2>FONTS</h2>
<p>There are two ways to specify fonts: with a font filename, and a built-in font name.</p>
<p>A font filename must be either and absolute filename, or a relative filename which is interpreted relative to the <i>font path</i>, which consists of configuration setting &quot;fontdir&quot;, the &quot;fonts&quot; resource dir, and the contents of environment variable &quot;FONTDIR&quot;. In any case, the filename should point to a valid TrueType (&quot;.ttf&quot;) or OpenType (&quot;.otf&quot;) font.</p>
<p>If it is not a filename, it must be the name one of the built-in PDF core fonts:</p>

<pre>  Courier                             Symbol
  Courier-Bold                        Times-Bold
  Courier-BoldOblique                 Times-BoldItalic
  Courier-Oblique                     Times-Italic
  Helvetica                           Times-Roman
  Helvetica-Bold                      ZapfDingbats
  Helvetica-BoldOblique
  Helvetica-Oblique
</pre> <h2>MOTIVATION</h2>
<p>Why a rewrite of Chordii?</p>
<p>Chordii is the de facto reference implementation of the ChordPro file format standard. It implements ChordPro version 4.</p>
<p>ChordPro version 5 adds a number of new features, and this was pushing the limits of the very old program. Unicode support would have been very hard to add, and the whole program centered around PostScript generation, while nowadays PDF would be a much better alternative.</p>
<p>So I decided to create a new reference implementation from the ground up. I chose a programming language that is flexible and very good at handling Unicode data. And that is fun to program in.</p> <h2>CURRENT STATUS</h2>
<p>This program implements ChordPro version 5. It supports most of the features of Chordii, and a lot more:</p>
<p>* Native PDF generation</p>
<p>* Unicode support (all input is UTF8)</p>
<p>* User defined chords and tuning, not limited to 6 strings.</p>
<p>* Support for Nashville Numbering and Roman Numbering.</p>
<p>* Support for external TrueType and OpenType fonts</p>
<p>* Font kerning (with external TrueType fonts)</p>
<p>* Fully customizable layout, fonts and sizes</p>
<p>* Customizable backends for PDF, ChordPro, LilyPond*, LaTeX* and HTML*.</p>
<p>(* = under development)</p> <h2>AUTHOR</h2>
<p>Johan Vromans &quot;&lt;jv at CPAN dot org &gt;&quot;</p> <h2>SUPPORT</h2>
<p>ChordPro (the program) development is hosted on GitHub, repository &lt;https://github.com/ChordPro/chordpro&gt;.</p>
<p>Please report any bugs or feature requests to the GitHub issue tracker, &lt;https://github.com/ChordPro/chordpro/issues&gt;.</p>
<p>A user community discussing ChordPro can be found at &lt;https://groups.google.com/forum/#!forum/chordpro&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2010,2018 Johan Vromans,</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
