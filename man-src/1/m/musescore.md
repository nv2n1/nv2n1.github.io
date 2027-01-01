---
title: "musescore(1)"
name: "musescore"
section: "1"
letter: "m"
url: "/docs/linux/man/1-musescore/"
description: "mscore, musescore – MuseScore 2 sheet music editor"
---

<p><code>mscore</code>, <code>musescore</code> – MuseScore 2 sheet music editor</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mscore</code></td> <td>[<code>-deFfhIiLmnOPRstvw</code>] [<code>-a</code> | <code>--use-audio</code> <var>driver</var>] [<code>-b</code> | <code>--bitrate</code> <var>bitrate</var>] [<code>-c</code> | <code>--config-folder</code> <var>pathname</var>] [<code>-D</code> | <code>--monitor-resolution</code> <var>DPI</var>] [<code>-E</code> | <code>--install-extension</code> <var>extension file</var>] [<code>-j</code> | <code>--job</code> <var>file.json</var>] [<code>-M</code> | <code>--midi-operations</code> <var>file</var>] [<code>-o</code> | <code>--export-to</code> <var>file</var>] [<code>-p</code> | <code>--plugin</code> <var>name</var>] [<code>-r</code> | <code>--image-resolution</code> <var>DPI</var>] [<code>-S</code> | <code>--style</code> <var>style</var>] [<code>-T</code> | <code>--trim-image</code> <var>margin</var>] [<code>-x</code> | <code>--gui-scaling</code> <var>factor</var>] [<code>--debug</code>] [<code>--dump-midi-in</code>] [<code>--dump-midi-out</code>] [<code>--experimental</code>] [<code>--export-score-parts</code>] [<code>--factory-settings</code>] [<code>--force</code>] [<code>--help</code>] [<code>--layout-debug</code>] [<code>--load-icons</code>] [<code>--long-version</code>] [<code>--new-score</code>] [<code>--no-midi</code>] [<code>--no-synthesizer</code>] [<code>--no-webview</code>] [<code>--revert-settings</code>] [<code>--template-mode</code>] [<code>--test-mode</code>] [<code>--version</code>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>MuseScore</code> is a Free and Open Source WYSIWYG cross-platform multi-lingual music composition and notation software, released under the GNU General Public Licence (GPLv2).</p>
<p>Running <code>mscore</code> without any extra options launches the full graphical MuseScore program and opens any files specified on the command line.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> | <code>--use-audio</code> <var>driver</var></dt> 
<dd>Use audio driver: one of <code>jack</code>, <code>alsa</code>, <code>portaudio</code>, <code>pulse</code></dd> 
<dt><code>-b</code> | <code>--bitrate</code> <var>bitrate</var></dt> 
<dd>Set MP3 output bitrate in kbit/s</dd> 
<dt><code>-c</code> | <code>--config-folder</code> <var>pathname</var></dt> 
<dd>Override configuration and settings directory</dd> 
<dt><code>-D</code> | <code>--monitor-resolution</code> <var>DPI</var></dt> 
<dd>Specify monitor resolution (override autodetection)</dd> 
<dt><code>-d</code> | <code>--debug</code></dt> 
<dd>Start MuseScore in debug mode</dd> 
<dt><code>-E</code> | <code>--install-extension</code> <var>extension file</var></dt> 
<dd>Install an extension file; soundfonts are loaded by default unless <code>-e</code> is also specified</dd> 
<dt><code>-e</code> | <code>--experimental</code></dt> 
<dd>Enable experimental features, such as layers</dd> 
<dt><code>-F</code> | <code>--factory-settings</code></dt> 
<dd>Use only the standard built-in presets (“factory settings”) and delete user preferences; compare with the <code>-R</code> option</dd> 
<dt><code>-f</code> | <code>--force</code></dt> 
<dd>Ignore score corruption and version mismatch warnings in “converter mode”</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Display an overview of invocation instructions</dd> 
<dt><code>-I</code> | <code>--dump-midi-in</code></dt> 
<dd>Display all MIDI input on the console</dd> 
<dt><code>-i</code> | <code>--load-icons</code></dt> 
<dd>Load icons from the filesystem; useful if you want to edit the MuseScore icons and preview the changes</dd> 
<dt><code>-j</code> | <code>--job</code> <var>file.json</var></dt> 
<dd>Process a conversion job (see EXAMPLES below)</dd> 
<dt><code>-L</code> | <code>--layout-debug</code></dt> 
<dd>Start MuseScore in layout debug mode</dd> 
<dt><code>-M</code> | <code>--midi-operations</code> <var>file</var></dt> 
<dd>Specify MIDI import operations file (see EXAMPLES below)</dd> 
<dt><code>-m</code> | <code>--no-midi</code></dt> 
<dd>Disable MIDI input</dd> 
<dt><code>-n</code> | <code>--new-score</code></dt> 
<dd>Start with the New Score wizard regardless whether it's enabled or disabled in the user preferences</dd> 
<dt><code>-O</code> | <code>--dump-midi-out</code></dt> 
<dd>Display all MIDI output on the console</dd> 
<dt><code>-o</code> | <code>--export-to</code> <var>file</var></dt> 
<dd>Export the given (or currently opened) file to the specified output <var>file</var>. The file type depends on the extension of the filename given. This option switches to “converter mode” and avoids the graphical user interface.</dd> 
<dt><code>-P</code> | <code>--export-score-parts</code></dt> 
<dd>When converting to PDF with the <code>-o</code> option, append each part's pages to the created PDF file. If the score has no parts, all default parts will temporarily be generated automatically.</dd> 
<dt><code>-p</code> | <code>--plugin</code> <var>name</var></dt> 
<dd>Execute the named plugin</dd> 
<dt><code>-R</code> | <code>--revert-settings</code></dt> 
<dd>Use only the standard built-in presets (“factory settings”) but do not delete user preferences; compare with the <code>-F</code> option</dd> 
<dt><code>-r</code> | <code>--image-resolution</code> <var>DPI</var></dt> 
<dd>Set image resolution for conversion to PNG files. <p>Default: 300 DPI (actually, the value of “Resolution” of the PNG option group in the Export tab of the preferences)</p> </dd> 
<dt><code>-S</code> | <code>--style</code> <var>style</var></dt> 
<dd>Load a style file first; useful for use with the <code>-o</code> option</dd> 
<dt><code>-s</code> | <code>--no-synthesizer</code></dt> 
<dd>Disable the integrated software synthesiser</dd> 
<dt><code>-T</code> | <code>--trim-image</code> <var>margin</var></dt> 
<dd>Trim exported PNG and SVG images to remove whitespace surrounding the score. The specified <var>margin</var>, in pixels, will be retained (use 0 for a tightly cropped image). When exporting to SVG, this option only works with single-page scores.</dd> 
<dt><code>-t</code> | <code>--test-mode</code></dt> 
<dd>Set test mode flag for all files</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Display the name and version of the application without starting the graphical user interface</dd> 
<dt><code>-w</code> | <code>--no-webview</code></dt> 
<dd>Disable the web view component in the Start Centre</dd> 
<dt><code>-x</code> | <code>--gui-scaling</code> <var>factor</var></dt> 
<dd>Scale the score display and other GUI elements by the specified <var>factor</var>; intended for use with high-resolution displays</dd> 
<dt><code>--long-version</code></dt> 
<dd>Display the full name, version and git revision of the application without starting the graphical user interface</dd> 
<dt><code>--template-mode</code></dt> 
<dd>Save files in template mode (e.g. without page sizes)</dd>
</dl>
<p>MuseScore supports the automatic Qt command line options (see below).</p> <h3>Batch conversion job JSON format</h3>
<p>The argument to the <code>-j</code> option must be the pathname of a file comprised of a valid JSON document honouring the following specification:</p>
<ul> <li>The top-level element must be a JSONArray, which may be empty.</li> <li>Each array element must be a JSONObject with the following keys: <dl> 
<dt><code>in</code></dt> 
<dd>Value is the name of the input file (score to convert), as JSONString.</dd> 
<dt><code>plugin</code></dt> 
<dd>Value is the filename of a plugin (with the .qml extension), which will be read from either the global or per-user plugin path and executed before the conversion output happens, as JSONString. Optional, but at least one of <code>plugin</code> and <code>out</code> <i>must</i> be given.</dd> 
<dt><code>out</code></dt> 
<dd>Value is the conversion output target, as defined below. Optional, but at least one of <code>plugin</code> and <code>out</code> <i>must</i> be given.</dd> </dl> </li> <li>The conversion output target may be a filename (with extension, which decided the format to convert to), as JSONString.</li> <li>The conversion output target may be a JSONArray of filenames as JSONString, as above, which will cause the score to be written to multiple output files (in multiple output formats) sequentially, without being closed, re-opened and re-processed in between.</li> <li>If the conversion output target is a JSONArray, one or more of its elements may also be, each, a JSONArray of two JSONStrings (called first and second half in the following description). This will cause part extraction: for each such two-tuple, all extant parts of the score will be saved <i>individually</i>, with filenames being composed by concatenating the first half, the name (title) of the part, and the second half. The resulting string must be a valid filename (with extension, determining the output format). If a score has no parts (excerpts) defined, this will be silently ignored without error.</li> <li>Valid file extensions for output are: <dl> 
<dt><code>flac</code></dt> 
<dd>Free Lossless Audio Codec (compressed audio)</dd> 
<dt><code>mid</code></dt> 
<dd>standard MIDI file</dd> 
<dt><code>mlog</code></dt> 
<dd>internal file sanity check log (JSON)</dd> 
<dt><code>mp3</code></dt> 
<dd>MPEG Layer III (lossy compressed audio)</dd> 
<dt><code>mpos</code></dt> 
<dd>measure positions (XML)</dd> 
<dt><code>mscx</code></dt> 
<dd>uncompressed MuseScore file</dd> 
<dt><code>mscz</code></dt> 
<dd>compressed MuseScore file</dd> 
<dt><code>musicxml</code></dt> 
<dd>uncompressed MusicXML file</dd> 
<dt><code>mxl</code></dt> 
<dd>compressed MusicXML file</dd> 
<dt><code>ogg</code></dt> 
<dd>OGG Vorbis (lossy compressed audio)</dd> 
<dt><code>pdf</code></dt> 
<dd>portable document file (print)</dd> 
<dt><code>png</code></dt> 
<dd>portable network graphics (image) <p>Individual files, one per score page, with a hyphen-minus followed by the page number placed before the file extension, will be generated.</p> </dd> 
<dt><code>spos</code></dt> 
<dd>segment positions (XML)</dd> 
<dt><code>svg</code></dt> 
<dd>scalable vector graphics (image)</dd> 
<dt><code>wav</code></dt> 
<dd>RIFF Waveform (uncompressed audio)</dd> 
<dt><code>xml</code></dt> 
<dd>uncompressed MusicXML file</dd> </dl> </li>
</ul>
<p>See below for an example.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MSCORE_ASSERT_ABORT</code></dt> 
<dd>Assertion failures are fatal if set (the value does not matter).</dd> 
<dt><code>SKIP_LIBJACK</code></dt> 
<dd>Set this (the value does not matter) to skip initialisation of the JACK Audio Connection Kit library, in case it causes trouble.</dd> 
<dt><code>XDG_CONFIG_HOME</code></dt> 
<dd>User configuration location; defaults to ~/.config if unset.</dd> 
<dt><code>XDG_DATA_HOME</code></dt> 
<dd>User data location; defaults to ~/.local/share if unset.</dd> 
<dt><code>XDG_DOCUMENTS_DIR</code></dt> 
<dd>Location of works the user created with the application; defaults to ~/Documents (or a localised version) and can be set in $XDG_CONFIG_HOME/user-dirs.dirs.</dd>
</dl>
<p>Note that MuseScore also supports the normal Qt environment variables such as <code>QT_QPA_GENERIC_PLUGINS</code>, <code>QT_QPA_PLATFORM</code>, <code>QT_QPA_PLATFORMTHEME</code>, <code>QT_QPA_PLATFORM_PLUGIN_PATH</code>, <code>QT_STYLE_OVERRIDE</code>, <code>DISPLAY</code>, etc.</p> <h2>FILES</h2>
<p>/usr/share/mscore-2.3/ contains the application support data (demos, instruments, localisation, system-wide plugins, soundfonts, styles, chords, templates and wallpapers). In the Debian packages, system-wide soundfonts are installed into /usr/share/sounds/sf2/, /usr/share/sounds/sf3/ or /usr/share/sounds/sfz/, respectively, instead.</p>
<p>The per-user data (extensions, plugins, soundfonts, styles, templates) and files (images, scores) are normally installed into subdirectories under $XDG_DOCUMENTS_DIR/MuseScore2/ but may be changed in the configuration. Note that snapshot, alpha and beta versions use MuseScore3Development instead of MuseScore2 in all of these paths.</p>
<p>$XDG_CONFIG_HOME/MuseScore/MuseScore2.ini contains the user preferences, list of recently used files and their locations, window sizes and positions, etc. See above for development version paths.</p>
<p>$XDG_DATA_HOME/data/MuseScore/MuseScore2/ contains updated localisation files downloaded from within the program, plugin information, cached scores, credentials for the musescore.com community site, session information, synthesiser settings, custom key and time signatures and shortcuts. See above for development version paths.</p> <h2>EXAMPLES</h2>
<p>Convert a score to PDF from the command line:</p> <pre>QT_QPA_PLATFORM=offscreen; export QT_QPA_PLATFORM  # sh
setenv QT_QPA_PLATFORM offscreen                   # csh
<code></code></pre><p>mscore <code>-o</code> 'My Score.pdf' 'My Score.mscz'</p>
<p>Run a batch job converting multiple documents:</p> <pre>QT_QPA_PLATFORM=offscreen; export QT_QPA_PLATFORM  # sh
setenv QT_QPA_PLATFORM offscreen                   # csh
<code></code></pre><p>mscore <code>-j</code> job.json</p>
<p>This requires the file job.json in the current working directory to have content similar to the following:</p> <pre>[
  {
    &quot;in&quot;: &quot;Reunion.mscz&quot;,
    &quot;out&quot;: &quot;Reunion-coloured.pdf&quot;,
    &quot;plugin&quot;: &quot;colornotes.qml&quot;
  },
  {
    &quot;in&quot;: &quot;Reunion.mscz&quot;,
    &quot;out&quot;: [
      &quot;Reunion.pdf&quot;,
      [ &quot;Reunion (part for &quot;, &quot;).pdf&quot; ],
      &quot;Reunion.musicxml&quot;,
      &quot;Reunion.mid&quot;
    ]
  },
  {
    &quot;in&quot;: &quot;Piece with excerpts.mscz&quot;,
    &quot;out&quot;: [
      &quot;Piece with excerpts (Partitura).pdf&quot;,
      [ &quot;Piece with excerpts (part for &quot;, &quot;).pdf&quot; ],
      &quot;Piece with excerpts.mid&quot;
    ]
  }
]</pre> <p>The last part of the job would, for example, cause files like “Piece with excerpts (part for Violin).pdf” to be generated alongside the conductor's partitura and a MIDI file with the full orchestra sound, whereas the equivalent part of the Reunion conversion will be silently ignored (because the Reunion piece (a MuseScore demo) has no excerpts defined).</p>
<p>https://musescore.org/sites/musescore.org/files/midi_import_options_0.xml is a sample MIDI import operations file for the <code>-M</code> option.</p> <h2>DIAGNOSTICS</h2>
<p>The <code>mscore</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluidsynth/">fluidsynth</a>(1), midicsv(1), <a href="/docs/linux/man/1-timidity/">timidity</a>(1), <a href="/docs/linux/man/7-qtoptions/">qtoptions</a>(7)</p>
<dl> 
<dt>https://musescore.org/handbook</dt> 
<dd>Online Handbook, full user manual</dd> 
<dt>https://musescore.org/forum</dt> 
<dd>Support Forum</dd> 
<dt>https://musescore.org/handbook/command-line-options-0</dt> 
<dd>Further documentation of command line options</dd> 
<dt>https://musescore.org/handbook/revert-factory-settings-0</dt> 
<dd>Reverting to factory settings (troubleshooting)</dd> 
<dt>https://musescore.org/project/issues</dt> 
<dd>Project Issue Tracker <p>Please check first to if the bug you're encountering has already been reported. If you just need help with something, then please use the support forum (see above) instead.</p> </dd> 
<dt>http://doc.qt.io/qt-5/qguiapplication.html#supported-command-line-options</dt> 
<dd>Documentation of automatic Qt command line options</dd>
</dl> <h2>STANDARDS</h2>
<p>MuseScore attempts to implement the following standards:</p>
<ul> <li>MusicXML 3.1 (score interchange format)</li> <li>SF2 (SoundFont 2.01)</li> <li>SF3 (SoundFont with OGG Vorbis-compressed samples)</li> <li>SFZ (Sforzato soundfont)</li> <li>SMuFL (Standard Music Font Layout 1.18)</li>
</ul> <h2>HISTORY</h2>
<p>MuseScore was split off the MusE sequencer in 2002 and has since become the foremost Open Source notation software.</p> <h2>AUTHORS</h2>
<p>MuseScore is developed by Werner Schweer and others.</p>
<p>This manual page was written by mirabilos ⟨tg@debian.org⟩.</p> <h2>CAVEATS</h2>
<p>The automatic Qt command line options are removed from the argument vector before the application has a chance at option processing; this means that an invocation like</p>

<p><code><code>mscore</code> <code>-S</code> <var>-reverse</var></code></p>
<p>has no chance at working because the <code>-reverse</code> is removed by Qt first.</p> <h2>BUGS</h2>
<p>MuseScore does not honour /etc/papersize.</p>
<p>Probably some more; check the project's bug tracker (cf. SEE ALSO).</p>
