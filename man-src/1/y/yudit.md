---
title: "yudit(1)"
name: "yudit"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yudit/"
description: "yudit – Unicode Editor for The X Window System"
---

<p>yudit – Unicode Editor for The X Window System</p> <h2>SYNOPSIS</h2>
<pre><code>yudit [ -e encoding ] [[ file-name [ file-name... ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>yudit</b> is a Unicode text editor.</p>
<p>When a user runs yudit for the first time <b>$HOME/.yudit, $HOME/.yudit/data,</b> <b>$HOME/.yudit/fonts,</b> and <b>$HOME/.yudit/syntax</b> are created.</p>
<p>The configuration file can be edited inside yudit. For the detailed description of usage and configuration take a look at the on-line manual.</p>
<p>If you are planning to save files with yudit please note that the format preferred encoding format for Unicode files is utf-8.</p>
<p>Yudit can convert between different encoding methods, but if you do not need a GUI consider <b>uniconv.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e </b><i>encoding</i></dt> 
<dd>Encoding determines how yudit interacts with character streams: file input, file output, cut and paste. XInput encoding is set up to use an independent, fixed encoder. <p>If you received yudit through the yudit distribution, the following encoding methods are inclusively supported:</p> <p>utf-8, utf-7, utf-16, utf-16-le, utf-16-be, euc-jp, iso-2022-jp, shift-jis, big-5, gb-2312 and java.</p> <p>For a detailed description of these refer to <b>uniconv</b> man page.</p> <p>Yudit can also use the keyboard input files as a transliterating text converters.</p> </dd> 
<dt><b>file-name </b></dt> 
<dd>is the file yudit should read into its editor buffer at start-up. When multiple files are specified, they become available in the history of the command area. The history can be viewed there by pressing the up and down arrow keys.</dd>
</dl> <h2>COMMANDS</h2>
<p>Yudit has an editor area and a command area.</p>
<p>Some of the commands need the documentation files to be available uncompressed. They may come in a separate yudit-doc package.</p>
<p>Some of the commands require confirmation to execute. One example is when we want to replace an unsaved editor buffer with a new file. If the editor buffer was not saved, the command will abort unless -yes option is given.</p>
<dl> 
<dt><b>help</b></dt> 
<dd>Load a help file, which is a FAQ.TXT document in your language. For language settings refer to yudit.default.language topic of a <b>howto configure</b> document.</dd> 
<dt><b>test</b></dt> 
<dd>Load a test page.</dd> 
<dt><b>configure | config</b></dt> 
<dd>The configuration file $HOME/.yudit/yudit.properties will be loaded into the editor buffer. <p>After editing and saving the configuration file yudit should be restarted for the changes to take effect.</p> </dd> 
<dt><b>howto </b><i>configure</i></dt> 
<dd>Load the HOWTO-configure.txt document if it exists. That document contains information about editing the configuration file. <p>Various other topics are also available. These howto documents can be viewed on yudit website too.</p> </dd> 
<dt><b>find </b><i>string</i></dt> 
<dd>Find a string in the document. <p>If the string contains spaces, double or single quotes can be used around it.</p> </dd> 
<dt><b>replace </b><i>string replacement</i></dt> 
<dd>Find a Unicode string and replace it with another string interactively. <p>If the string or replacement contains spaces, double or single quotes can be used around them.</p> </dd> 
<dt><b>go | goto </b><i>line [column]</i></dt> 
<dd>Move the caret to the line and (optionally) to the column.</dd> 
<dt><b>sedy</b></dt> 
<dd>Display the location of the encryption module add-on. Refer to yudit.syntaxpath section of the <b>howto configure</b> document for details.</dd> 
<dt><b>print </b><i>[options]</i></dt> 
<dd>Print the document, create a postscript file, or send the postscript file to a program. For a full list of options, type <b>print </b><i>-h</i> on the command area. <p>For instance <b>print </b><i>-e </i><b>evince</b> will send the postscript file to the program <b>evince.</b></p> <p><b>print </b><i>-o </i><b>out.ps</b> will create a postscript file called <b>out.ps.</b></p> <p>When printing from inside the editor, the current font is used. Bitmap fonts are also converted into postscript, but yudit will complain in the status area about bad printing quality in such a case.</p> </dd> 
<dt><b>syntax </b></dt> 
<dd>Yudit provides a user interface to switch dictionaries and add a different highlighting type. This can also be done in the command area. Type <b>syntax </b><i>-h</i> for help. <p>If the command is issued without an argument, the location of the spell-checker add-on is displayed.</p> </dd> 
<dt><b>save </b><i>[-yes] -e </i><b>encoding </b><i>filename</i></dt> 
<dd>Save the current buffer. The preferred <b>encoding</b> is utf-8. If a keymap name is used as an encoding, a transliterated text is written to the file. <p>Use the <i>-yes</i> option if you are sure you want to overwrite an existing file.</p> <p>For a list of available encoding methods use the the command line tool: <i>uniconv -h</i></p> </dd> 
<dt><b>open | load </b><i>[-yes] -e </i><b>encoding </b><i>filename</i></dt> 
<dd>Load a file to the editor buffer. The preferred <b>encoding</b> is utf-8. If a keymap name is used as an encoding, the input file will be parsed by that keymap. <p>Use the <i>-yes</i> option if you do not mind losing unsaved changes of the current editor buffer.</p> <p>For a list of available encoding methods use the the command line tool: <i>uniconv -h</i></p> </dd>
</dl> <h2>SHORTCUTS</h2>
<p>A variety of key shortcuts are available to make editing more convenient. Arrow-keys, page-down, page-up, home and end work as expected. There is only insert mode in yudit.</p>
<p>Holding down the shift key while moving the caret selects the text.</p>
<p>In the command area the up and down keys serve as command history browser keys.</p>
<p>Some of the icons have tool-tips which can be used to check the shortcut.</p>
<p>The line-break button does not have a shortcut. It can be used to change the line-break character to Unix/DOS/MAC(obsolete)/PS(a rarely used Paragraph Separator). Pressing this button will modify the document in the buffer.</p>
<dl> 
<dt><b>Function Keys</b></dt> 
<dd>F1..F12 are used to switch between input methods. The assignment of the keys are defined in the configuration property <i>yudit.editor.inputs</i> which can be changed directly from inside yudit by the input assignment dialog. <p>Shift F1..F12 are used to switch between fonts. The assignment of the keys are defined in the configuration property <i>yudit.editor.fonts</i> which can be changed via editing yudit.properties. See <b>howto configure</b> command.</p> </dd> 
<dt><b>esc</b></dt> 
<dd>The escape key can be used to switch between editing and command mode.</dd> 
<dt><b>ctrl|meta O</b></dt> 
<dd>This shortcut copies an open-file command to the command area.</dd> 
<dt><b>ctrl|meta S</b></dt> 
<dd>This shortcut copies a save command to the command area.</dd> 
<dt><b>ctrl|meta P</b></dt> 
<dd>This shortcut copies a print command to the command area.</dd> 
<dt><b>ctrl|meta W</b></dt> 
<dd>This shortcut copies a print-preview command to the command area. <p>The default preview commend can be set via the configuration property <i>yudit.default.preview.command.</i></p> </dd> 
<dt><b>ctrl|meta Q</b></dt> 
<dd>This shortcut copies a find command to the command area.</dd> 
<dt><b>ctrl|meta U</b></dt> 
<dd>Undo the last change to the document. There are cases where the change is broken down into smaller changes, so you may need to press this more than once.</dd> 
<dt><b>ctrl|meta R</b></dt> 
<dd>Redo the changes that were undone by the Undo shortcut.</dd> 
<dt><b>ctrl|meta T</b></dt> 
<dd>Change the embedding of the document. Document embedding can be right-left, neutral, and left-right. This is only a visual change, the document itself will not be modified.</dd> 
<dt><b>ctrl|meta D</b></dt> 
<dd>Override the directionality of the input and the selected text. <p>The following markers are used: <b>RLO </b><i>(Right-Left Override),</i> <b>LRO </b><i>(Left-Right Override),</i> <b>PDF </b><i>(Pop Directional Formatting).</i></p> <p>Text under RL cursor for instance will be enclosed between RLO-PDF markers.</p> <p>Note that yudit uses Unicode BiDi algorithm. Characters have inherent directionality properties, so normally override is not needed.</p> <p>It is useful if the script can be written both ways.</p> <p>In case of Old Hungarian and Old Italic yudit provides software glyph mirroring depending on inherent directionality of the character, the font directionality and the directionality override.</p> <p>See <i>yudit.font.&lt;fontname&gt;</i> in <b>howto configure</b> document to set up such a font.</p> </dd> 
<dt><b>ctrl|meta E</b></dt> 
<dd>Override the embedding of the input and the selected text. <p>The following markers are used: <b>RLE</b><i>(Right-Left Embedding),</i> <b>LRE</b><i>(Left-Right Embedding),</i> <b>PDF</b><i>(Pop Directional Formatting).</i></p> <p>Text under RL-embedded cursor will be enclosed between RLE-PDF markers.</p> <p>Embedding can be used to change the embedding level of a region of a text.</p> </dd> 
<dt><b>ctrl|meta Y</b></dt> 
<dd>Give up embedding and directionality. The RLO-LRO/RLE-LRE and PDF markers will be removed from the selected text.</dd> 
<dt><b>ctrl|meta A</b></dt> 
<dd>Make the font size smaller. Available font sizes are defined by the configuration property <i>yudit.editor.fontsizes</i> which can be edited by hand.</dd> 
<dt><b>ctrl|meta Z</b></dt> 
<dd>Make the font size bigger. Available font sizes are defined by the configuration property <i>yudit.editor.fontsizes</i> which can be edited by hand.</dd> 
<dt><b>ctrl|meta N</b></dt> 
<dd>This command copies the current highlighting mode into the command area.</dd> 
<dt><b>ctrl|meta C</b></dt> 
<dd>Copy selected text to CLIPBOARD. The X Window System has 2 clipboards. This clipboard is the one that can be accessed only via keyboard shortcuts.</dd> 
<dt><b>ctrl|meta X</b></dt> 
<dd>Copy selected text to CLIPBOARD and delete it from the editor. In X Window System there are 2 clipboards. This clipboard is the one that can be accessed only via keyboard shortcuts.</dd> 
<dt><b>ctrl|meta V</b></dt> 
<dd>Paste the selected text from CLIPBOARD into the editor. In X Window System there are 2 clipboards. This clipboard is the one that can be accessed only via keyboard shortcuts. <p>If there is selected text in the editor, it will be replaced by the contents of the CLIPBOARD.</p> <p>The behavior of the other (XA_PRIMARY) X11 clipboard is different. The selected text automatically goes to XA_PRIMARY clipboard and can be pasted by the middle mouse button.</p> <p>When editing encrypted sedy files XA_PRIMARY clipboard is read-only.</p> </dd> 
<dt><b>ctrl|meta H</b></dt> 
<dd>Move the caret to the left.</dd> 
<dt><b>ctrl|meta L</b></dt> 
<dd>Move the caret to the right.</dd> 
<dt><b>ctrl|meta J</b></dt> 
<dd>Move the caret down.</dd> 
<dt><b>ctrl|meta K</b></dt> 
<dd>Move the caret up.</dd> 
<dt><b>ctrl|meta B</b></dt> 
<dd>Move to the previous page.</dd> 
<dt><b>ctrl|meta F</b></dt> 
<dd>Move to the next page.</dd> 
<dt><b>ctrl|meta M</b></dt> 
<dd>Erase the whole line.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>HOME</b> should point to the user's home directory, where the yudit configuration file (~/.yudit/yudit.properties) is kept.</p>
<p>Removing ~/.yudit/yudit.properties forces yudit to recreare the configuration file with default properties.</p> <h2>SEE ALSO</h2>
<p>mytool, uniconv, uniprint</p> <h2>AUTHOR</h2>
<p>This program was written by gaspar@yudit.org (Gaspar Sinai), in Tokyo, and released on 10 November, 1997 as yutex. It was renamed to yudit on 8 December 1997.</p>
<p>Version 2.0 was released in January 2001. It came with internal font processing in an effort to make it work in any environment. It was ported to Windows also.</p>
<p>Many thanks to Andrew Weeks at University of Bath for releasing his TrueType to postscript (ttf2pfa) program which gave the inspiration of font conversion, rasterization and printing in the 2.0 series.</p>
<p>When Linux started to support Unicode Yudit project became inactive.</p>
<p>In 2020 the project was revisited and a Macintosh port was added. In 2023 yudit.scale property was introduced to upscale the GUI on high-resolution monitors.</p>
