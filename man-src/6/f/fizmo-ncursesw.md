---
title: "fizmo-ncursesw(6)"
name: "fizmo-ncursesw"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fizmo-ncursesw/"
description: "fizmo-ncursesw – wide-character-ncurses implementation of the fizmo Z-Machine Interpreter."
---

<p>fizmo-ncursesw – wide-character-ncurses implementation of the fizmo Z-Machine Interpreter.</p>
 <h2>SYNOPSIS</h2>
<pre><code>fizmo-ncursesw [ options ] [ storyfile [ blorbfile ] | storytitle | quetzal-save-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fizmo-ncursesw</b> is a frontend for the fizmo Z-Machine interpreter—“<b>F</b>imzo <b>i</b>nterprets <b>Z</b>-<b>m</b>achine <b>o</b>pcodes”—based on the ncurses library, and supporting wide characters. It runs most of the interactive fiction games aka text adventures written by Infocom or other games which are based on the Z-Machine. Currently all versions except version 6 are supported. It also supports sound via the SDL media library—see subsection “Sound Support”—and implements basic Blorb support.</p> <h3>Starting a new game by providing a filename</h3>
<p>This is the most direct way to get a game running. Just give the filename of the story file at the end of the command line.</p> <h3>Starting a new game by providing its title</h3>
<p>If the game you want to play is stored in the list of known games, you can simply start it by providing the title instead of the full filename. Example: &quot;fizmo sorcerer&quot; will run the game “Sorcerer”, no matter if it is stored in the current directory or somewhere else.</p> <h3>Starting a game from the list of story files</h3>
<p>Without any filename given, fizmo will display the list of the currently known story files it has indexed so far. Everytime fizmo is started and no story-name is provided, fizmo will update the list of stories by indexing the directories listed in ZCODE_PATH<b> or INFOCOM_PATH</b>.</p> <h3>Restoring a game from the command line</h3>
<p>If you give the name of a quetzal save-game file at the end of the command line, fizmo will use its story file list to locate the story file the saved game originates from to directly restore the game.</p>
 <h3>Sound Support</h3>
<p>fizmo-ncursesw supports sound via the SDL multimedia library which is available for most unix flavors and Windows. Sound files are either read from a blorb file, or, old-infocom-style-wise, from separate *.snd files which have to be stored in the same directory as the game file. At the moment, only AIFF sounds can be read from a blorb file. When the game requests a sound, fizmo uses the sound from the current blorb file. If no blorb file is given or the sound cannot be found in it, fizmo tries to locate a file with the format “GAMFIL00.SND” where GAMEFIL symbolizes the game filename shortened to a maximum of six characters, the sound number—eventually padded by a leading zero so it has always a length of two characters—and a “.SND” suffix. Both upper- and lowercase filenames are attempted. That means you can directly use the sounds from the IF-archive at “/if-archive/infocom/media/sound”<b>.</b></p>
 <h3>Story-Metadata / IF Bibliography</h3>
<p>fizmo-ncursesw is able to read metadata-files as defined in the “Treaty of Babel”. It will try to read the metadata from all files ending in .iFiction<b> which are found in the $HOME/.config/fizmo</b> directory. Fizmo will re-build the story list once the metadata files have been changed. For this purpose, the timestamps for the metadata-files are stored in the file $HOME/.config/fizmo/babel-timestamps<b>.</b> <b>For more information about the treaty, see</b> <b>http://babel.ifarchive.org/</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>-b, --background-color <i>&lt;color-name&gt;</i></b></dt> 
<dd>Set background color. Valid color names are <i>black</i>, <i>red</i>, <i>green</i>, <i>yellow</i>, <i>blue</i>, <i>magenta</i>, <i>cyan</i> and <i>white</i>.</dd> 
<dt><b>-dh, --disable-hyphenation</b></dt> 
<dd>Disable word hyphenation. Useful for languages other than the supported ones.</dd> 
<dt><b>-ds, --disable-sound</b></dt> 
<dd>Disable sound altogether. May be useful when playing on remote machines.</dd> 
<dt><b>-ec, --enable-colors</b></dt> 
<dd>Enable colors.</dd> 
<dt><b>-f, --foreground-color <i>&lt;color-name&gt;</i></b></dt> 
<dd>Set foreground color. Valid color names are <i>black</i>, <i>red</i>, <i>green</i>, <i>yellow</i>, <i>blue</i>, <i>magenta</i>, <i>cyan</i> and <i>white</i>.</dd> 
<dt><b>-fi, --start-file-input</b></dt> 
<dd>Start game with input from file.</dd> 
<dt><b>-if, --input-file</b></dt> 
<dd>Filename to read commands from.</dd> 
<dt><b>-l, --set-locale <i>&lt;locale-code&gt;</i></b></dt> 
<dd>Set locale name for interpreter messages. Currently valid locale codes are <i>en_GB</i>, <i>de_DE</i> and <i>fr_FR</i>.</dd> 
<dt><b>-lm, --left-margin <i>&lt;width&gt;</i></b></dt> 
<dd>Set left margin width, requires a numeric argument.</dd> 
<dt><b>-nc, --dont-use-colors</b></dt> 
<dd>Don't use colors.</dd> 
<dt><b>-nu, --dont-update-story-list</b></dt> 
<dd>Don't update story-list on startup. Useful in case you've got a large number of story files in your repository.</dd> 
<dt><b>-nx, --disable-x11-graphics</b></dt> 
<dd>Disable X11 graphics.</dd> 
<dt><b>-pr, --predictable</b></dt> 
<dd>Start with random generator in predictable mode.</dd> 
<dt><b>-ra, --random</b></dt> 
<dd>Start with random generator in standard random mode.</dd> 
<dt><b>-rc, --record-commands</b></dt> 
<dd>Activate recording of commands as soon as the game starts.</dd> 
<dt><b>-rf, --record-filename</b></dt> 
<dd>Filename to record input to.</dd> 
<dt><b>-rm, --right-margin <i>&lt;width&gt;</i></b></dt> 
<dd>Set right margin width, requires a numeric argument.</dd> 
<dt><b>-rs, --recursively-search <i>&lt;directory-name&gt;</i></b></dt> 
<dd>Search a directory recursively, meaning including subdirectories, for Z-Machine files.</dd> 
<dt><b>-s, --search <i>&lt;directory-name&gt;</i></b></dt> 
<dd>Search a single directory for Z-Machine files.</dd> 
<dt><b>-s8, --force-8bit-sound</b></dt> 
<dd>Never use 16-bit resolution, always convert to 8bit (some systems may not be capable of 16-bit sound output).</dd> 
<dt><b>-st, --start-transcript</b></dt> 
<dd>Start game with scripting already enabled.</dd> 
<dt><b>-sy, --sync-transcript</b></dt> 
<dd>When a transcript is active, write data directly into the file as soon as possible.</dd> 
<dt><b>-t, --set-tandy-flag</b></dt> 
<dd>Sets the tandy flag, which emulates a game sold by the Tandy Corporation and slightly alters the game behaviour. See http://www.ifarchive.org/if-archive/infocom/info/tandy_bits.html<i></i> <i>for detailed information on what the tandy flag does.</i></dd> 
<dt><b>-tf, --transcript-filename</b></dt> 
<dd>Set transcript filename for the current session.</dd> 
<dt><b>-u, --update-story-list</b></dt> 
<dd>In case you have disabled automatic updates for your story list, this option will allow you to run the re-indexing manually.</dd> 
<dt><b>-um, --umem</b></dt> 
<dd>Use UMem instead of CMem for saving.</dd> 
<dt><b>-mu, --maximum-undo-steps</b></dt> 
<dd>Set number of maximum undo steps.</dd> 
<dt><b>-xi, -enable-x11-inline-graphics</b></dt> 
<dd>Enable XTerm graphics. This will make fizmo try to display graphics into a X-Terminal. Since this represents a rather ugly hack—and may not work at all for some installations—it is not enabled by default.</dd> 
<dt><b>-xt, --enable-xterm-title</b></dt> 
<dd>Use the XTerminal title bar to display the game name.  </dd>
</dl> <h2>IN-GAME COMMANDS</h2>
<dl> 
<dt><b>/help</b></dt> 
<dd>Displays the list of available in-game commands.</dd> 
<dt><b>/info</b></dt> 
<dd>Displays general version about the interpreter and its status, such as the version number, story release and serial number, stack, memory and random generator status.</dd> 
<dt><b>/config</b></dt> 
<dd>Displays current configuration values.</dd> 
<dt><b>/predictable</b></dt> 
<dd>Switches the random generator from “random” in “predictable” state and vice-versa.</dd> 
<dt><b>/recstart</b></dt> 
<dd>Records all user input in a command-file.</dd> 
<dt><b>/recstop</b></dt> 
<dd>Stop recording user input.</dd> 
<dt><b>/fileinput</b></dt> 
<dd>Start reading commands from a file.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt> ZCODE_PATH</dt> 
<dd>Default list of path names—separated by colons—to search for Z-Machine games.</dd> 
<dt> INFOCOM_PATH</dt> 
<dd>Alternate list of pathnames which is used when ZCODE_PATH<i> is not set.</i></dd> 
<dt> ZCODE_ROOT_PATH</dt> 
<dd>List of colon-separated path names which are recursively searched for Z-Machine games.  </dd>
</dl> <h2>FILES</h2> <h3>List of files</h3>
<dl> 
<dt>$HOME/.config/fizmo/config<i></i></dt> 
<dd>May contain user configuration parameters. In case $XDG_CONFIG_HOME<i> is</i> <i>defined and contains an absolute path, $XDG_CONFIG_HOME/fizmo/config</i> is used, in case of a relative path $HOME/$XDG_CONFIG_HOME/fizmo/confg<i> is</i> <i>read.</i></dd> 
<dt>($XDG_CONFIG_DIRS)/fizmo/config<i></i></dt> 
<dd>$XDG_CONFIG_DIRS may contain a colon separated list of config directories to search. In case $XDG_CONFIG_DIRS is not set or empty /etc/xdg<i> is</i> <i>used instead. Every directory is searched for a subdirectory named fizmo</i> containing a file config<i>, which will be searched for configuration</i> <i>parameters.</i></dd> 
<dt>/etc/fizmo.conf<i></i></dt> 
<dd>Global configuration parameters.</dd> 
<dt>$HOME/.config/fizmo/story-list.txt<i></i></dt> 
<dd>Contains the current list of story files known. In case $XDG_CONFIG_HOME is set the path is altered as described above.</dd> 
<dt>$HOME/.config/fizmo/*.iFiction<i></i></dt> 
<dd>Fizmo treats all files with a suffix of .iFiction<i> in the</i> <i>$HOME/.config/fizmo</i> directory as sources for story metadata. For more info, see section “Story-Metadata / IF Bibliography” above. In case $XDG_CONFIG_HOME is defined, see above.</dd> 
<dt>$HOME/.config/fizmo/babel-timestamps<i></i></dt> 
<dd>A list of .iFiction-files and their respective timestamps as they were found when the story list was last built (knowing if the babel info has changed speeds up the update process). $XDG_CONFIG_HOME will alter the directory as described before.</dd>
</dl> <h3>Option names for config files</h3>
<p>The following section lists the config-file's equivalents for the command lines options. For a detailed description of these options, see the “Options” section. Options have to start at the beginning of the line without any leading whitespace. Comments start with a '#' at the beginning of the line.</p>
<p>background-color = &lt;color-name&gt; <br/> foreground-color = &lt;color-name&gt; <br/> transcript-filename = &lt;filename&gt; <br/> command-filename = &lt;filename&gt; <br/> i18n-search-path = &lt;colon-separated-directory-names&gt; <br/> locale = &lt;language-code&gt; <br/> savegame-path = &lt;directory-name&gt; <br/> random-mode = &lt;random or predictable&gt; <br/> save-text-history-paragraphs = &lt;number of paragraphs to store in savegames&gt; <br/> z-code-path = &lt;colon-separated-directory-names&gt; <br/> z-code-root-path = &lt;colon-separated-directory-names&gt; <br/> disable-sound = &lt;no value or “true” means yes, otherwise no&gt; <br/> quetzal-umem = &lt;no value or “true” means yes, otherwise no&gt; <br/> set-tandy-flag = &lt;no value or “true” means yes, otherwise no&gt; <br/> start-command-recording-when-story-starts = &lt;no value or “true” means yes, otherwise no&gt; <br/> start-file-input-when-story-starts = &lt;no value or “true” means yes, otherwise no&gt; <br/> start-script-when-story-starts = &lt;no value or “true” means yes, otherwise no&gt; <br/> disable-stream-2-hyphenation = &lt;no value or “true” means yes, otherwise no&gt; <br/> disable-stream-2-wrap = &lt;no value or “true” means yes, otherwise no&gt; <br/> stream-2-line-width = &lt;line-width&gt; <br/> stream-2-left-margin = &lt;margin-size&gt; <br/> sync-transcript = &lt;no value or “true” means yes, otherwise no&gt; <br/> left-margin = &lt;number-of-columns&gt; <br/> right-margin = &lt;number-of-columns&gt; <br/> disable-hyphenation = &lt;no value or “true” means yes, otherwise no&gt; <br/> disable-color = &lt;any value means yes, empty no&gt; <br/> force-8bit-sound = &lt;any value means yes, empty no&gt; <br/> enable-xterm-title = &lt;no value or “true” means yes, otherwise no&gt; <br/> dont-udpate-story-list = &lt;no value or “true” means yes, otherwise no&gt; <br/> max-undo-steps = &lt;maximum number of stored undo steps as numerical value&gt; <br/> enable-xterm-graphics = &lt;no value or “true” means yes, otherwise no&gt; <br/> display-x11-inline-image = &lt;no value or “true” means yes, otherwise no&gt;</p>
 <h2>MISCELLANEOUS</h2> <h3>Scrolling back</h3>
<p>You can use the PageUp<i> and PageDown</i> keys (some terminals may require holding down shift) anytime to review text which was scrolled above the current window border.</p> <h3>Refreshing the screen</h3>
<p>CTRL-L<i> will refresh the current display.</i></p> <h3>Redrawing the screen</h3>
<p>CTRL-R<i> will redraw the current display. Contrary to CTRL-L, which</i> <i>refreshes the screen based on the current layout, CTRL-R will reconstruct the</i> <i>latest output based on the output history. This will help to display output</i> <i>which is hidden in case a game clears the screen, writes some text into the</i> <i>top line and then turns on the score line which then overlays the topmost line.</i></p> <h3>Resizing the screen</h3>
<p>In general, resizing the screen works best for game versions 3 and before, which is unfortunate since this encompasses only a part of the old Infocom games and none of the modern ones. For all others—including Seastalker—the upper window (which means mostly the status bar) cannot be resized and will remain fixed.</p> <h3>Undocumented Infocom commands</h3>
<p>Here is a list of commands that some of Infocom's games seem to support, although I never saw them menitioned in a manual or reference card.</p>
<dl> 
<dt>$verify, $ve, $ver<i></i></dt> 
<dd>Verifies if the game file is correct (essentially executes the “verify” opcode). “$ve” works in almost all original Infocom games, “$ver” works in AMFV, Beyond Zork, Bureaucracy, Nord and Bert, Sherlock, Trinity and Zork Zero.</dd> 
<dt>$refre<i></i></dt> 
<dd>Refreshes the screen. Works in AMFV, Arthur, Bureaucracy, Nord and Bert, Sherlock, Shogun, Trinity and Zork Zero.</dd> 
<dt>$id<i></i></dt> 
<dd>The “$id” command gives information about the interpreter. Works in Border Zone, Bureaucracy and Trinity.</dd> 
<dt>$credi<i></i></dt> 
<dd>Shows a credit screen in Trinity and Beyond Zork.</dd> 
<dt>#comm, #command<i></i></dt> 
<dd>This will read your input from a file. Works in AMFV, Ballyhoo, Bureaucracy, Enchanter, Hollywood Hjinx, Leather Goddesses, Lurking Horror, Plundered Hearts, Shogun, Sorcerer, Spellbreaker, Stationfall, Trinity and Zork Zero.</dd> 
<dt>#rand &lt;int&gt;<i></i></dt> 
<dd>Seeds the random generator with the given value. May be used in AMFV, Ballyhoo, Border Zone, Bureaucracy, Enchanter, Hollywood Hijinx, Leather Goddesses, Lurking Horror, Plundered Hearts, Shogun, Sorcerer, Spellbreaker, Stationfall and Zork Zero.</dd> 
<dt>#reco, #record<i></i></dt> 
<dd>This will record your commands into a file. Works in AMFV, Ballyhoo, Bureaucracy, Enchanter, Hollywood Hjinx, Leather Goddesses, Lurking Horror, Plundered Hearts, Shogun, Sorcerer, Spellbreaker, Stationfall and Zork Zero.</dd> 
<dt>#unre, #unrecord<i></i></dt> 
<dd>Stops recording commands into a file. Used in AMFV, Ballyhoo, Bureaucracy, Enchanter, Hollywood Hijinx, Leather Goddesses, Lurking Horror, Plundered Hearts, Shogun, Sorcerer, Spellbreaker, Stationfall and Zork Zero.  </dd>
</dl> <h2>CREDITS</h2> <h3>ITF — The InfoTaskForce</h3>
<p>All the people who worked on the Z-Machine Specification, in alphabetical order: Chris Tham, David Beazley, George Janczuk, David Fillmore, Graham Nelson, Mark Howell, Matthias Pfaller, Mike Threepoint, Paul David Doherty, Peter Lisle, Russell Hoare and Stefan Jokisch. See http://en.wikipedia.org/wiki/InfoTaskForce<i> for more information.</i></p> <h3>The Frotz authors</h3>
<p>When I got stuck I peeked into the frotz source. Thanks to Stefan Jokisch, Galen Hazelwood and David Griffith.</p> <h3>Mark Howell</h3>
<p>For the pix2gif code which is used in libdrilbo to parse the infocom .mg1 image files.</p> <h3>People helping with bug fixes, extensions, packaging, translations and more</h3>
<p>in alphabetical order: Andrew Plotkin, B. Watson, Michael Baltes, David Batchelder, David Leverton, Eric Forgeot, Jared Reisinger, irb, Lewis Gentry, Michael Dunlap, Mikko Torvinen, Nikos Chantziaras, Patrick Matthäi, Samuel Verschelde, Stephen Gutknecht, Zachary Kline and the people at MacPorts.</p>

 <h2>SEE ALSO</h2>
<p><b>fizmo-sdl2(6),</b> <b>fizmo-console(6),</b> <b>frotz(6),</b> <b>xzip(6),</b> <b>jzip(6),</b> <b>inform(1)</b></p>
 <h2>AUTHOR</h2>
<p>Fizmo was written in 2005–2017 by Christoph Ender.</p>
 <h2>BUGS</h2>
<p>Fizmo is in beta stage and will probably still have some bugs. If you stumble upon one, please send an e-mail to fizmo@spellbreaker.org.</p>
