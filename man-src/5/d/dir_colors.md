---
title: "dir_colors(5)"
name: "dir_colors"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dir_colors/"
description: "dir_colors – configuration file for dircolors(1)"
---

<p>dir_colors – configuration file for <a href="/docs/linux/man/1-dircolors/">dircolors</a>(1)</p> <h2>DESCRIPTION</h2>
<p>The program <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) uses the environment variable <b>LS_COLORS</b> to determine the colors in which the filenames are to be displayed. This environment variable is usually set by a command like</p>

<p>eval `dircolors some_path/dir_colors`</p>
<p>found in a system default shell initialization file, like <i>/etc/profile</i> or <i>/etc/csh.cshrc</i>. (See also <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1).) Usually, the file used here is <i>/etc/DIR_COLORS</i> and can be overridden by a <i>.dir_colors</i> file in one's home directory.</p>
<p>This configuration file consists of several statements, one per line. Anything right of a hash mark (#) is treated as a comment, if the hash mark is at the beginning of a line or is preceded by at least one whitespace. Blank lines are ignored.</p>
<p>The <i>global</i> section of the file consists of any statement before the first <b>TERM</b> statement. Any statement in the global section of the file is considered valid for all terminal types. Following the global section is one or more <i>terminal-specific</i> sections, preceded by one or more <b>TERM</b> statements which specify the terminal types (as given by the <b>TERM</b> environment variable) the following declarations apply to. It is always possible to override a global declaration by a subsequent terminal-specific one.</p>
<p>The following statements are recognized; case is insignificant:</p>
<dl> 
<dt><b>TERM </b><i>terminal-type</i></dt> 
<dd>Starts a terminal-specific section and specifies which terminal it applies to. Multiple <b>TERM</b> statements can be used to create a section which applies for several terminal types.</dd> 
<dt><b>COLOR yes|all|no|none|tty</b></dt> 
<dd>(Slackware only; ignored by GNU <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1).) Specifies that colorization should always be enabled (<i>yes</i> or <i>all</i>), never enabled <i>(</i>no or <i>none</i>), or enabled only if the output is a terminal (<i>tty</i>). The default is <i>no</i>.</dd> 
<dt><b>EIGHTBIT yes|no</b></dt> 
<dd>(Slackware only; ignored by GNU <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1).) Specifies that eight-bit ISO/IEC 8859 characters should be enabled by default. For compatibility reasons, this can also be specified as 1 for <i>yes</i> or 0 for <i>no</i>. The default is <i>no</i>.</dd> 
<dt><b>OPTIONS </b><i>options</i></dt> 
<dd>(Slackware only; ignored by GNU <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1).) Adds command-line options to the default <b>ls</b> command line. The options can be any valid <b>ls</b> command-line options, and should include the leading minus sign. Note that <b>dircolors</b> does not verify the validity of these options.</dd> 
<dt><b>NORMAL </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for normal (nonfilename) text.</dd>
<dd>Synonym: <b>NORM</b>.</dd></dl>
<dl> 
<dt><b>FILE </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a regular file.</dd> 
<dt><b>DIR </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for directories.</dd> 
<dt><b>LINK </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a symbolic link.</dd>
<dd>Synonyms: <b>LNK</b>, <b>SYMLINK</b>.</dd></dl>
<dl> 
<dt><b>ORPHAN </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for an orphaned symbolic link (one which points to a nonexistent file). If this is unspecified, <b>ls</b> will use the <b>LINK</b> color instead.</dd> 
<dt><b>MISSING </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a missing file (a nonexistent file which nevertheless has a symbolic link pointing to it). If this is unspecified, <b>ls</b> will use the <b>FILE</b> color instead.</dd> 
<dt><b>FIFO </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a FIFO (named pipe).</dd>
<dd>Synonym: <b>PIPE</b>.</dd></dl>
<dl> 
<dt><b>SOCK </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a socket.</dd> 
<dt><b>DOOR </b><i>color-sequence</i></dt> 
<dd>(Supported since fileutils 4.1) Specifies the color used for a door (Solaris 2.5 and later).</dd> 
<dt><b>BLK </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a block device special file.</dd>
<dd>Synonym: <b>BLOCK</b>.</dd></dl>
<dl> 
<dt><b>CHR </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a character device special file.</dd>
<dd>Synonym: <b>CHAR</b>.</dd></dl>
<dl> 
<dt><b>EXEC </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a file with the executable attribute set.</dd> 
<dt><b>SUID </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a file with the set-user-ID attribute set.</dd>
<dd>Synonym: <b>SETUID</b>.</dd></dl>
<dl> 
<dt><b>SGID </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a file with the set-group-ID attribute set.</dd>
<dd>Synonym: <b>SETGID</b>.</dd></dl>
<dl> 
<dt><b>STICKY </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for a directory with the sticky attribute set.</dd> 
<dt><b>STICKY_OTHER_WRITABLE </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for an other-writable directory with the executable attribute set.</dd>
<dd>Synonym: <b>OWT</b>.</dd></dl>
<dl> 
<dt><b>OTHER_WRITABLE </b><i>color-sequence</i></dt> 
<dd>Specifies the color used for an other-writable directory without the executable attribute set.</dd>
<dd>Synonym: <b>OWR</b>.</dd></dl>
<dl> 
<dt><b>LEFTCODE </b><i>color-sequence</i></dt> 
<dd>Specifies the <i>left code</i> for non-ISO/IEC 6429 terminals (see below).</dd>
<dd>Synonym: <b>LEFT</b>.</dd></dl>
<dl> 
<dt><b>RIGHTCODE </b><i>color-sequence</i></dt> 
<dd>Specifies the <i>right code</i> for non-ISO/IEC 6429 terminals (see below).</dd>
<dd>Synonym: <b>RIGHT</b>.</dd></dl>
<dl> 
<dt><b>ENDCODE </b><i>color-sequence</i></dt> 
<dd>Specifies the <i>end code</i> for non-ISO/IEC 6429 terminals (see below).</dd>
<dd>Synonym: <b>END</b>.</dd></dl>
<dl> 
<dt><b>*</b><i>extension color-sequence</i></dt> 
<dd>Specifies the color used for any file that ends in <i>extension</i>.</dd> 
<dt><b>.</b><i>extension color-sequence</i></dt> 
<dd>Same as <b>*</b>.<i>extension</i>. Specifies the color used for any file that ends in .<i>extension</i>. Note that the period is included in the extension, which makes it impossible to specify an extension not starting with a period, such as <b>~</b> for <b>emacs</b> backup files. This form should be considered obsolete.</dd>
</dl> <h3>ISO/IEC 6429 (ANSI) color sequences</h3>
<p>Most color-capable ASCII terminals today use ISO/IEC 6429 (ANSI) color sequences, and many common terminals without color capability, including <b>xterm</b> and the widely used and cloned DEC VT100, will recognize ISO/IEC 6429 color codes and harmlessly eliminate them from the output or emulate them. <b>ls</b> uses ISO/IEC 6429 codes by default, assuming colorization is enabled.</p>
<p>ISO/IEC 6429 color sequences are composed of sequences of numbers separated by semicolons. The most common codes are:</p> <table> <tr> <td> 0</td> <td>to restore default color</td> </tr> <tr> <td> 1</td> <td>for brighter colors</td> </tr> <tr> <td> 4</td> <td>for underlined text</td> </tr> <tr> <td> 5</td> <td>for flashing text</td> </tr> <tr> <td>30</td> <td>for black foreground</td> </tr> <tr> <td>31</td> <td>for red foreground</td> </tr> <tr> <td>32</td> <td>for green foreground</td> </tr> <tr> <td>33</td> <td>for yellow (or brown) foreground</td> </tr> <tr> <td>34</td> <td>for blue foreground</td> </tr> <tr> <td>35</td> <td>for purple foreground</td> </tr> <tr> <td>36</td> <td>for cyan foreground</td> </tr> <tr> <td>37</td> <td>for white (or gray) foreground</td> </tr> <tr> <td>40</td> <td>for black background</td> </tr> <tr> <td>41</td> <td>for red background</td> </tr> <tr> <td>42</td> <td>for green background</td> </tr> <tr> <td>43</td> <td>for yellow (or brown) background</td> </tr> <tr> <td>44</td> <td>for blue background</td> </tr> <tr> <td>45</td> <td>for purple background</td> </tr> <tr> <td>46</td> <td>for cyan background</td> </tr> <tr> <td>47</td> <td>for white (or gray) background</td> </tr>
</table> <p>Not all commands will work on all systems or display devices.</p>
<p><b>ls</b> uses the following defaults:</p>
<table> <tr> <td><b>NORMAL</b></td> <td>0</td> <td>Normal (nonfilename) text</td> </tr> <tr> <td><b>FILE</b></td> <td>0</td> <td>Regular file</td> </tr> <tr> <td><b>DIR</b></td> <td>32</td> <td>Directory</td> </tr> <tr> <td><b>LINK</b></td> <td>36</td> <td>Symbolic link</td> </tr> <tr> <td><b>ORPHAN</b></td> <td>undefined</td> <td>Orphaned symbolic link</td> </tr> <tr> <td><b>MISSING</b></td> <td>undefined</td> <td>Missing file</td> </tr> <tr> <td><b>FIFO</b></td> <td>31</td> <td>Named pipe (FIFO)</td> </tr> <tr> <td><b>SOCK</b></td> <td>33</td> <td>Socket</td> </tr> <tr> <td><b>BLK</b></td> <td>44;37</td> <td>Block device</td> </tr> <tr> <td><b>CHR</b></td> <td>44;37</td> <td>Character device</td> </tr> <tr> <td><b>EXEC</b></td> <td>35</td> <td>Executable file</td> </tr>
</table>
<p>A few terminal programs do not recognize the default properly. If all text gets colorized after you do a directory listing, change the <b>NORMAL</b> and <b>FILE</b> codes to the numerical codes for your normal foreground and background colors.</p> <h3>Other terminal types (advanced configuration)</h3>
<p>If you have a color-capable (or otherwise highlighting) terminal (or printer!) which uses a different set of codes, you can still generate a suitable setup. To do so, you will have to use the <b>LEFTCODE</b>, <b>RIGHTCODE</b>, and <b>ENDCODE</b> definitions.</p>
<p>When writing out a filename, <b>ls</b> generates the following output sequence: <b>LEFTCODE</b> <i>typecode</i> <b>RIGHTCODE</b> <i>filename</i> <b>ENDCODE</b>, where the <i>typecode</i> is the color sequence that depends on the type or name of file. If the <b>ENDCODE</b> is undefined, the sequence <b>LEFTCODE NORMAL RIGHTCODE</b> will be used instead. The purpose of the left- and rightcodes is merely to reduce the amount of typing necessary (and to hide ugly escape codes away from the user). If they are not appropriate for your terminal, you can eliminate them by specifying the respective keyword on a line by itself.</p>
<p><b>NOTE:</b> If the <b>ENDCODE</b> is defined in the global section of the setup file, it <i>cannot</i> be undefined in a terminal-specific section of the file. This means any <b>NORMAL</b> definition will have no effect. A different <b>ENDCODE</b> can, however, be specified, which would have the same effect.</p> <h3>Escape sequences</h3>
<p>To specify control- or blank characters in the color sequences or filename extensions, either C-style \-escaped notation or <b>stty</b>-style ^-notation can be used. The C-style notation includes the following characters:</p> <table> <tr> <td><b>\a</b></td> <td>Bell (ASCII 7)</td> </tr> <tr> <td><b>\b</b></td> <td>Backspace (ASCII 8)</td> </tr> <tr> <td><b>\e</b></td> <td>Escape (ASCII 27)</td> </tr> <tr> <td><b>\f</b></td> <td>Form feed (ASCII 12)</td> </tr> <tr> <td><b>\n</b></td> <td>Newline (ASCII 10)</td> </tr> <tr> <td><b>\r</b></td> <td>Carriage Return (ASCII 13)</td> </tr> <tr> <td><b>\t</b></td> <td>Tab (ASCII 9)</td> </tr> <tr> <td><b>\v</b></td> <td>Vertical Tab (ASCII 11)</td> </tr> <tr> <td><b>\?</b></td> <td>Delete (ASCII 127)</td> </tr> <tr> <td><b>\</b><i>nnn</i><b></b></td> <td>Any character (octal notation)</td> </tr> <tr> <td><b>\x</b><i>nnn</i><b></b></td> <td>Any character (hexadecimal notation)</td> </tr> <tr> <td><b>\_</b></td> <td>Space</td> </tr> <tr> <td><b>\\</b></td> <td>Backslash (\)</td> </tr> <tr> <td><b>\^</b></td> <td>Caret (^)</td> </tr> <tr> <td><b>\#</b></td> <td>Hash mark (#)</td> </tr>
</table> <p>Note that escapes are necessary to enter a space, backslash, caret, or any control character anywhere in the string, as well as a hash mark as the first character.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/DIR_COLORS</i></dt> 
<dd>System-wide configuration file. (Slackware, SuSE and RedHat only; ignored by GNU <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1) and thus Debian.)</dd> 
<dt><i>~/.dir_colors</i></dt> 
<dd>(Slackware, SuSE and RedHat only; ignored by GNU <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1) and thus Debian.) Per-user configuration file.</dd>
</dl>
<p>This page describes the <b>dir_colors</b> file format as used in the fileutils-4.1 package; other versions may differ slightly.</p> <h2>NOTES</h2>
<p>The default <b>LEFTCODE</b> and <b>RIGHTCODE</b> definitions, which are used by ISO/IEC 6429 terminals are:</p> <table> <tr> <td><b>LEFTCODE</b></td> <td>\e[</td> </tr> <tr> <td><b>RIGHTCODE</b></td> <td>m</td> </tr>
</table> <p>The default <b>ENDCODE</b> is undefined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1)</p>
