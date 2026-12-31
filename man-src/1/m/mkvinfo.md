---

title: "mkvinfo(1)"
name: "mkvinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkvinfo/"
description: "mkvinfo – Print information about elements in Matroska files"
---

<p>mkvinfo – Print information about elements in Matroska files</p> <h2>SYNOPSIS</h2>
<pre><code>mkvinfo [options] {source-filename}</code></pre><h2>DESCRIPTION</h2>
<p>This program lists all elements contained in a Matroska. The output can be limited to a list of tracks in the file including information about the codecs used.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>By default <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) stops when it encounters the first cluster. Additionally it doesn't show certain often occurring elements. With this option <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will continue processing regardless of the verbosity level and show all elements.</p>
<p><b>-c</b>, <b>--checksums</b></p>
<p>Calculates and display the <b>Adler-32</b> checksum for each frame. Useful for debugging only.</p>
<p><b>-o</b>, <b>--continue</b></p>
<p>By default <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) stops when it encounters the first cluster. With this option <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will continue processing regardless of the verbosity level.</p>
<p><b>-p</b>, <b>--hex-positions</b></p>
<p>Show the positions of all elements in hexadecimal regardless of the verbosity level.</p>
<p><b>-P</b>, <b>--positions</b></p>
<p>Show the positions of all elements in decimal regardless of the verbosity level.</p>
<p><b>-s</b>, <b>--summary</b></p>
<p>Only show a terse summary of what <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) finds and not each element.</p>
<p><b>-t</b>, <b>--track-info</b></p>
<p>Show statistics for each track in verbose mode. Also sets verbosity to 1 if it was at level 0 before.</p>
<p><b>-x</b>, <b>--hexdump</b></p>
<p>Show the first 16 bytes of each frame as a hex dump.</p>
<p><b>-X</b>, <b>--full-hexdump</b></p>
<p>Show all bytes of each frame as a hex dump.</p>
<p><b>-z</b>, <b>--size</b></p>
<p>Show the size of each element including its header.</p>
<p><b>--command-line-charset</b> <i>character-set</i></p>
<p>Sets the character set to convert strings given on the command line from. It defaults to the character set given by system's current locale.</p>
<p><b>--output-charset</b> <i>character-set</i></p>
<p>Sets the character set to which strings are converted that are to be output. It defaults to the character set given by system's current locale.</p>
<p><b>-r</b>, <b>--redirect-output</b> <i>file-name</i></p>
<p>Writes all messages to the file <i>file-name</i> instead of to the console. While this can be done easily with output redirection there are cases in which this option is needed: when the terminal reinterprets the output before writing it to a file. The character set set with <b>--output-charset</b> is honored.</p>
<p><b>--no-bom</b></p>
<p>Normally text files that are created &amp; encoded in one of the UTF variants will start with a byte order marker (BOM). Using this option disables writing that byte order marker.</p>
<p><b>--ui-language</b> <i>code</i></p>
<p>Forces the translations for the language <i>code</i> to be used (e.g. 'de_DE' for the German translations). Entering 'list' as the <i>code</i> will cause the program to output a list of available translations.</p>
<p><b>--abort-on-warnings</b></p>
<p>Tells the program to abort after the first warning is emitted. The program's exit code will be 1.</p>
<p><b>--debug</b> <i>topic</i></p>
<p>Turn on debugging for a specific feature. This option is only useful for developers.</p>
<p><b>--engage</b> <i>feature</i></p>
<p>Turn on experimental features. A list of available features can be requested with <b>mkvinfo --engage list</b>. These features are not meant to be used in normal situations.</p>
<p><b>--gui-mode</b></p>
<p>Turns on GUI mode. In this mode specially-formatted lines may be output that can tell a controlling GUI what's happening. These messages follow the format '#GUI#message'. The message may be followed by key/value pairs as in '#GUI#message#key1=value1#key2=value2...'. Neither the messages nor the keys are ever translated and always output in English.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be more verbose. See the section about verbosity levels for a description which information will be output at which level.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show usage information and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version information and exit.</p>
<p><b>@</b><i>options-file.json</i></p>
<p>Reads additional command line arguments from the file <i>options-file</i>. For a full explanation on the supported formats for such files see the section called &quot;Option files&quot; in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h2>VERBOSITY LEVELS</h2>
<p>The <b>-v</b> option can be used to increase <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1)'s verbosity level and print more information about the current file.</p>
<p>At level 0 <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will print only the track headers it finds and their types. <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will exit as soon as the headers are parsed completely (more technical: as soon as the first cluster is encountered). In this level the seek head entries and the cues will not be displayed -- even if they're located in front of the track information.</p>
<p>At level 1 <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will also print all Matroska elements encountered for the complete file but the seek head entries and the cue entries. If the summary mode is enabled then <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will output the frame position as well.</p>
<p>The same effect can be achieved with the option <b>--continue</b>.</p>
<p>At level 2 <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will also print the seek head entries, the cue entries and the file position at which each Matroska element can be found at.</p>
<p>The same effect can be achieved with the options <b>--all --positions</b>.</p>
<p>At level 3 and above <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) will print some information that is not directly connected to a Matroska element. All other elements only print stuff about the elements that were just found. Level 3 adds meta information to ease debugging (read: it's intended for developers only). All lines written by level 3 are enclosed in square brackets to make filtering them out easy.</p> <h2>TEXT FILES AND CHARACTER SET CONVERSIONS</h2>
<p>For an in-depth discussion about how all tools in the MKVToolNix suite handle character set conversions, input/output encoding, command line encoding and console encoding please see the identically-named section in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h2>EXIT CODES</h2>
<p><b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) exits with one of three exit codes:</p>

<p>•<b>0</b> -- This exit code means that the run has completed successfully.</p>

<p>•<b>1</b> -- In this case <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) has output at least one warning, but the run did continue. A warning is prefixed with the text 'Warning:'.</p>

<p>•<b>2</b> -- This exit code is used after an error occurred. <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) aborts right after outputting the error message. Error messages range from wrong command line arguments over read/write errors to broken files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) uses the default variables that determine the system's locale (e.g. <i>LANG</i> and the <i>LC_*</i> family). Additional variables:</p>
<p><i>MKVINFO_DEBUG</i>, <i>MKVTOOLNIX_DEBUG</i> and its short form <i>MTX_DEBUG</i></p>
<p>The content is treated as if it had been passed via the <b>--debug</b> option.</p>
<p><i>MKVINFO_ENGAGE</i>, <i>MKVTOOLNIX_ENGAGE</i> and its short form <i>MTX_ENGAGE</i></p>
<p>The content is treated as if it had been passed via the <b>--engage</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1), <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1), <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1), <b>mkvtoolnix-gui</b>(1)</p> <h2>WWW</h2>
<p>The latest version can always be found at <b>the MKVToolNix homepage</b>[1].</p> <h2>AUTHOR</h2>
<p><b>Moritz Bunkus</b> &lt;moritz@bunkus.org&gt;</p>
<p>Developer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the MKVToolNix homepage</dd>
</dl>
<p>https://mkvtoolnix.download/</p>
