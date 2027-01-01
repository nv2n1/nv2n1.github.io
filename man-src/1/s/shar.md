---
title: "shar(1)"
name: "shar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shar/"
description: "shar – create a shell archive"
---

<p><b>shar</b> - create a shell archive</p> <h2>SYNOPSIS</h2>
<p>shar [-flags] [-flag [value]] [--option-name[[=| ]value]] [&lt;file&gt;...]</p><p>If no files are specified, the list of input files is read from standard input. Standard input must not be a terminal.</p><h2>DESCRIPTION</h2>
<p><b>shar</b> creates &quot;shell archives&quot; (or shar files) which are in text format and can be emailed. These files may be unpacked later by executing them with <i>/bin/sh</i>. The resulting archive is sent to standard out unless the <b>-o</b> option is given. A wide range of features provide extensive flexibility in manufacturing shars and in specifying <b>shar</b> &quot;smartness&quot;. Archives may be fairly simple (<b>--vanilla-operation</b>) or essentially a mailable <b>tar</b> archive.</p>
<p>Options may be specified in any order until a <b>file</b> argument is recognized. If the <b>--intermix-type</b> option has been specified, more compression and encoding options will be recognized between the <i>file</i> arguments.</p>
<p>Though this program supports <b>uuencode</b>-d files, they are deprecated. If you are emailing files, please consider mime-encoded files. If you do <b>uuencode</b>, base64 is the preferred encoding method.</p> <h2>OPTIONS</h2> <h3>Specifying compression</h3>
<dl> 
<dt><b>-p</b>, <b>--intermix-type</b></dt> 
<dd>specify compression for input files. This option must not appear in combination with any of the following options: vanilla-operation. <p>Allow positional parameter options. The compression method and encoding method options may be intermixed with file names. Files named after these options will be processed in the specified way.</p> </dd> 
<dt><b>-C</b> <i>program</i>, <b>--compactor</b>=<i>program</i></dt> 
<dd>specify compaction (compression) program. This option may appear an unlimited number of times. This option must not appear in combination with any of the following options: vanilla-operation. <p>The <b>gzip</b>, <b>bzip2</b> and <b>compress</b> compactor commands may be specified by the program name as the option name, e.g. <b>--gzip</b>. Those options, however, are being deprecated. There is also the <b>xz</b> compactor now. Specify <b>xz</b> with <b>-C xz</b> or <b>--compactor=xz</b>.</p> <p> <br/> Specifying the compactor &quot;<b>none</b>&quot; will disable file compression. Compressed files are never processed as plain text. They are always uuencoded and the recipient must have <b>uudecode</b> to unpack them.</p> <p>Specifying the compactor <b>compress</b> is deprecated.</p> </dd> 
<dt><b>-g</b> <i>level</i>, <b>--level-of-compression</b>=<i>level</i></dt> 
<dd>pass <i>LEVEL</i> for compression. This option takes an integer number as its argument. The value of <i>level</i> is constrained to being: <br/> <pre>in the range  1 through 9</pre> The default <i>level</i> for this option is: <br/> 9 <p>Some compression programs allow for a level of compression. The default is <b>9</b>, but this option allows you to specify something else. This value is used by <b>gzip</b>, <b>bzip2</b> and <b>xz</b>, but not <b>compress</b>.</p> </dd> 
<dt><b>-j</b>, <b>--bzip2</b></dt> 
<dd><b>bzip2</b> and <b>uuencode</b> files. This option may appear an unlimited number of times. <p><b>bzip2</b> compress and <b>uuencode</b> all files prior to packing. The recipient must have <b>uudecode</b> <b>bzip2</b> in order to unpack.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>-z</b>, <b>--gzip</b></dt> 
<dd><b>gzip</b> and <b>uuencode</b> files. This option may appear an unlimited number of times. <p><b>gzip</b> compress and <b>uuencode</b> all files prior to packing. The recipient must have <b>uudecode</b> and <b>gzip</b> in order to unpack.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>-Z</b>, <b>--compress</b></dt> 
<dd><b>compress</b> and <b>uuencode</b> files. This option may appear an unlimited number of times. <p><b>compress</b> and <b>uuencode</b> all files prior to packing. The recipient must have <b>uudecode</b> and <b>compress</b> in order to unpack.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--level-for-gzip</b></dt> 
<dd>This is an alias for the <i>--level-of-compression</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>-b</b> <i>bits</i>, <b>--bits-per-code</b>=<i>bits</i></dt> 
<dd>pass <i>bits</i> (default 12) to compress. The default <i>bits</i> for this option is: <br/> 12 <p>This is the compression factor used by the <b>compress</b> program.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd>
</dl> <h3>Specifying file encoding methodology</h3>
<p>Files may be stored in the shar either as plain text or uuencoded. By default, the program selects which by examining the file. You may force the selection for all files. In intermixed option/file mode, this setting may be changed during processing.</p>
<dl> 
<dt><b>-M</b>, <b>--mixed-uuencode</b></dt> 
<dd>decide uuencoding for each file. This option is a member of the mixed-uuencode class of options. <p>Automatically determine if the files are text or binary and archive correctly. Files found to be binary are uuencoded prior to packing. This is the default behavior for <b>shar</b>.</p> <p>For a file to be considered a text file instead of a binary file, all the following should be true:</p> <p>The file does not contain any ASCII control character besides <i>BS</i> (backspace), <i>HT</i> (horizontal tab), <i>LF</i> (new line) or <i>FF</i> (form feed).</p> <p>The file contains no character with its eighth-bit set.</p> <p>The file contains no line beginning with the five letters &quot;<b>from </b>&quot;, capitalized or not. (Mail handling programs will often gratuitously insert a <b>&gt;</b> character before it.)</p> <p>The file is either empty or ends with a <i>LF</i> (newline) byte.</p> <p>No line in the file contains more than 200 characters. For counting purpose, lines are separated by a <i>LF</i> (newline).</p> </dd> 
<dt><b>-B</b>, <b>--uuencode</b></dt> 
<dd>treat all files as binary. This option is a member of the mixed-uuencode class of options. <p>Use <b>uuencode</b> prior to packing all files. This increases the size of the archive. The recipient must have <b>uudecode</b> in order to unpack. Compressed files are always encoded.</p> </dd> 
<dt><b>-T</b>, <b>--text-files</b></dt> 
<dd>treat all files as text. This option is a member of the mixed-uuencode class of options. <p>If you have files with non-ascii bytes or text that some mail handling programs do not like, you may find difficulties. However, if you are using FTP or SSH/SCP, the non-conforming text files should be okay.</p> </dd>
</dl> <h3>Specifying file selection and output modes</h3>
<dl> 
<dt><b>-o</b> <i>prefix</i>, <b>--output-prefix</b>=<i>prefix</i></dt> 
<dd>print output to file PREFIX.nn. <p>Save the archive to files <i>prefix.01</i> thru <i>prefix.nn</i> instead of sending all output to standard out. Must be specified when the <b>--whole-size-limit</b> or <b>--split-size-limit</b> options are specified.</p> <p>When <b>prefix</b> contains a <b>%</b> character, <b>prefix</b> is then interpreted as a <b>sprintf</b> format, which should be able to display a single decimal number. When <b>prefix</b> does not contain such a <b>%</b> character, the string <b>.%02d</b> is internally appended.</p> </dd> 
<dt><b>-l</b> <i>size</i>, <b>--whole-size-limit</b>=<i>size</i></dt> 
<dd>split archive, not files, to <i>size</i>. This option is a member of the whole-size-limit class of options. This option must appear in combination with the following options: output-prefix. This option takes an integer number as its argument. The value of <i>size</i> is constrained to being: <br/> <pre>in the range  8 through 1023, or
in the range  8192 through 4194304</pre> <p>Limit the output file size to <i>size</i> bytes, but don't split input files. If <i>size</i> is less than 1024, then it will be multiplied by 1024. The value may also be specified with a k, K, m or M suffix. The number is then multiplied by 1000, 1024, 1000000, or 1048576, respectively. 4M (4194304) is the maximum allowed.</p> <p>Unlike the <b>split-size-limit</b> option, this allows the recipient of the shar files to unpack them in any order.</p> </dd> 
<dt><b>-L</b> <i>size</i>, <b>--split-size-limit</b>=<i>size</i></dt> 
<dd>split archive or files to <i>size</i>. This option is a member of the whole-size-limit class of options. This option must appear in combination with the following options: output-prefix. This option takes an integer number as its argument. The value of <i>size</i> is constrained to being: <br/> <pre>in the range  8 through 1023, or
in the range  8192 through 4194304</pre> <p>Limit output file size to <i>size</i> bytes, splitting files if necessary. The allowed values are specified as with the <b>--whole-size-limit</b> option.</p> <p>The archive parts created with this option must be unpacked in the correct order. If the recipient of the shell archives wants to put all of them in a single email folder (file), they will have to be saved in the correct order for <b>unshar</b> to unpack them all at once (using one of the split archive options). see: unshar Invocation.</p> </dd> 
<dt><b>-I</b> <i>file</i>, <b>--input-file-list</b>=<i>file</i></dt> 
<dd>read file list from a file. <p>This option causes <i>file</i> to be reopened as standard input. If no files are found on the input line, then standard input is read for input file names. Use of this option will prohibit input files from being listed on the command line.</p> <p>Input must be in a form similar to that generated by <b>find</b>, one filename per line. This switch is especially useful when the command line will not hold the list of files to be archived.</p> <p>If the <b>--intermix-type</b> option is specified on the command line, then the compression options may be included in the standard input on lines by themselves and no file name may begin with a hyphen.</p> <p>For example:</p> <pre>    { echo --compact xz
       find . -type f -print | sort
    } | shar -S -p -L50K -o /somewhere/big</pre> </dd> 
<dt><b>-S</b>, <b>--stdin-file-list</b></dt> 
<dd>read file list from standard input. <p>This option is actually a no-op. It is a wrapper for <b>--input-file-list=-</b>.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd>
</dl> <h3>Controlling the shar headers</h3>
<dl> 
<dt><b>-n</b> <i>name</i>, <b>--archive-name</b>=<i>name</i></dt> 
<dd>use <i>name</i> to document the archive. <p>Name of archive to be included in the subject header of the shar files. See the <b>--net-headers</b> option.</p> </dd> 
<dt><b>-s</b> <i>who@where</i>, <b>--submitter</b>=<i>who@where</i></dt> 
<dd>override the submitter name. <p><b>shar</b> will normally determine the submitter name by querying the system. Use this option if it is being done on behalf of another.</p> </dd> 
<dt><b>-a</b>, <b>--net-headers</b></dt> 
<dd>output Submitted-by: &amp; Archive-name: headers. This option must appear in combination with the following options: archive-name. <p>Adds specialized email headers:</p> <pre>    Submitted-by: <i>who@@where</i>
    Archive-name: <i>name</i>/part##</pre> The <i>who@@where</i> is normally derived, but can be specified with the <b>--submitter</b> option. The <i>name</i> must be provided with the <b>--archive-name</b> option. If the archive name includes a slash (<b>/</b>) character, then the <b>/part##</b> is omitted. Thus <b>-n xyzzy</b> produces: <pre>    xyzzy/part01
    xyzzy/part02</pre> <p>while <b>-n xyzzy/patch</b> produces:</p> <pre>    xyzzy/patch01
    xyzzy/patch02</pre> <p>and <b>-n xyzzy/patch01.</b> produces:</p> <pre>    xyzzy/patch01.01
    xyzzy/patch01.02</pre> </dd> 
<dt><b>-c</b>, <b>--cut-mark</b></dt> 
<dd>start the shar with a cut line. <p>A line saying 'Cut here' is placed at the start of each output file.</p> </dd> 
<dt><b>-t</b>, <b>--translate</b></dt> 
<dd>translate messages in the script. <p>Translate messages in the script. If you have set the <b>LANG</b> environment variable, messages printed by <b>shar</b> will be in the specified language. The produced script will still be emitted using messages in the lingua franca of the computer world: English. This option will cause the script messages to appear in the languages specified by the <b>LANG</b> environment variable set when the script is produced.</p> </dd>
</dl> <h3>Protecting against transmission issues</h3>
<dl> 
<dt><b>--no-character-count</b></dt> 
<dd>do not use `wc -c' to check size. <p>Do NOT check each file with 'wc -c' after unpack. The default is to check.</p> </dd> 
<dt><b>-D</b>, <b>--no-md5-digest</b></dt> 
<dd>do not use <b>md5sum</b> digest to verify. <p>Do <i>not</i> use <b>md5sum</b> digest to verify the unpacked files. The default is to check.</p> </dd> 
<dt><b>-F</b>, <b>--force-prefix</b></dt> 
<dd>apply the prefix character on every line. <p>Forces the prefix character to be prepended to every line, even if not required. This option may slightly increase the size of the archive, especially if <b>--uuencode</b> or a compression option is used.</p> </dd> 
<dt><b>-d</b> <i>delim</i>, <b>--here-delimiter</b>=<i>delim</i></dt> 
<dd>use <i>delim</i> to delimit the files. The default <i>delim</i> for this option is: <br/> SHAR_EOF <p>Use DELIM to delimit the files in the shar instead of SHAR_EOF. This is for those who want to personalize their shar files. The delimiter will always be prefixed and suffixed with underscores.</p> </dd>
</dl> <h3>Producing different kinds of shars</h3>
<dl> 
<dt><b>-V</b>, <b>--vanilla-operation</b></dt> 
<dd>produce very simple shars. <p>This option produces <b>vanilla</b> shars which rely only upon the existence of <b>echo</b>, <b>test</b> and <b>sed</b> in the unpacking environment.</p> <p>It changes the default behavior from mixed mode (<b>--mixed-uuencode</b>) to text mode (<b>--text-files</b>). Warnings are produced if options are specified that will require decompression or decoding in the unpacking environment.</p> </dd> 
<dt><b>-P</b>, <b>--no-piping</b></dt> 
<dd>use temporary files between programs. <p>In the <i>shar</i> file, use a temporary file to hold file contents between unpacking stages instead of using pipes. This option is mandatory when you know the unpacking will happen on systems that do not support pipes.</p> </dd> 
<dt><b>-x</b>, <b>--no-check-existing</b></dt> 
<dd>blindly overwrite existing files. <p>Create the archive so that when processed it will overwrite existing files without checking first. If neither this option nor the <b>--query-user</b> option is specified, the unpack will not overwrite pre-existing files. In all cases, however, if <b>--cut-mark</b> is passed as a parameter to the script when unpacking, then existing files will be overwritten unconditionally.</p>  <pre>    sh shar-archive-file -c</pre> </dd> 
<dt><b>-X</b>, <b>--query-user</b></dt> 
<dd>ask user before overwriting files. This option must not appear in combination with any of the following options: vanilla-operation. <p>When unpacking, interactively ask the user if files should be overwritten. Do not use for shars submitted to the net.</p> <p>Use of this option produces shars which <i>will</i> cause problems with some unshar-style procedures, particularly when used together with vanilla mode (<b>--vanilla-operation</b>). Use this feature mainly for archives to be passed among agreeable parties. Certainly, <b>-X</b> is <i>not</i> for shell archives which are to be submitted to Usenet or other public networks.</p> <p>The problem is that <b>unshar</b> programs or procedures often feed <i>/bin/sh</i> from its standard input, thus putting <i>/bin/sh</i> and the shell archive script in competition for input lines. As an attempt to alleviate this problem, <b>shar</b> will try to detect if <i>/dev/tty</i> exists at the receiving site and will use it to read user replies. But this does not work in all cases, it may happen that the receiving user will have to avoid using <b>unshar</b> programs or procedures, and call <i>/bin/sh</i> directly. In vanilla mode, using <i>/dev/tty</i> is not even attempted.</p> </dd> 
<dt><b>-m</b>, <b>--no-timestamp</b></dt> 
<dd>do not restore modification times. <p>Avoid generating 'touch' commands to restore the file modification dates when unpacking files from the archive.</p> <p>When file modification times are not preserved, project build programs like &quot;make&quot; will see built files older than the files they get built from. This is why, when this option is not used, a special effort is made to restore timestamps.</p> </dd> 
<dt><b>-Q</b>, <b>--quiet-unshar</b></dt> 
<dd>avoid verbose messages at unshar time. <p>Verbose OFF. Disables the inclusion of comments to be output when the archive is unpacked.</p> </dd> 
<dt><b>-f</b>, <b>--basename</b></dt> 
<dd>restore in one directory, despite hierarchy. <p>Restore by the base file name only, rather than path. This option causes only file names to be used, which is useful when building a shar from several directories, or another directory. Note that if a directory name is passed to shar, the substructure of that directory will be restored whether this option is specified or not.</p> </dd>
</dl> <h3>Internationalization options</h3>
<dl> 
<dt><b>--no-i18n</b></dt> 
<dd>do not internationalize. <p>Do not produce internationalized shell archives, use default English messages. By default, shar produces archives that will try to output messages in the unpackers preferred language (as determined by the LANG/LC_MESSAGES environmental variables) when they are unpacked. If no message file for the unpackers language is found at unpack time, messages will be in English.</p> </dd> 
<dt><b>--print-text-domain-dir</b></dt> 
<dd>print directory with shar messages. <p>Prints the directory shar looks in to find messages files for different languages, then immediately exits.</p> </dd>
</dl> <h3>User feedback/entertainment</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>do not output verbose messages. <p>omit progress messages.</p> </dd> 
<dt><b>--silent</b></dt> 
<dd>This is an alias for the <i>--quiet</i> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>-R</b> [<i>cfgfile</i>], <b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>-r</b> <i>cfgfile</i>, <b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd> 
<dt><b>-v</b> [{<i>v|c|n</i> <b>--version</b> [{<i>v|c|n</i>}]}]</dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The file &quot;<i>$HOME/.sharrc</i>&quot; will be used, if present.</p> <h2>WARNINGS</h2>
<p>No attempt is made to restore the protection and modification dates for directories, even if this is done by default for files. Thus, if a directory is given to <b>shar</b>, the protection and modification dates of corresponding unpacked directory may not match those of the original.</p>
<p>If a directory is passed to shar, it may be scanned more than once, to conserve memory. Therefore, do not change the directory contents while shar is running.</p>
<p>Be careful that the output file(s) are not included in the inputs or shar may loop until the disk fills up. Be particularly careful when a directory is passed to shar that the output files are not in that directory or a subdirectory of it.</p>
<p>Use of the compression and encoding options will slow the archive process, perhaps considerably.</p>
<p>Use of the <b>--query-user</b> produces shars which <i>will</i> cause problems with many unshar procedures. Use this feature only for archives to be passed among agreeable parties. Certainly, <b>query-user</b> is NOT for shell archives which are to be distributed across the net. The use of compression in net shars will cause you to be flamed off the earth. Not using the <b>--no-timestamp</b> or <b>--force-prefix</b> options may also get you occasional complaints. Put these options into your <i>~/.sharrc</i> file.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXAMPLES</h2>
<p>The first shows how to make a shell archive out of all C program sources. The second produces a shell archive with all <i>.c</i> and <i>.h</i> files, which unpacks silently. The third gives a shell archive of all uuencoded <i>.arc</i> files, into numbered files starting from <i>arc.sh.01</i>. The last example gives a shell archive which will use only the file names at unpack time.</p>

<pre>shar *.c &gt; cprog.shar
shar -Q *.[ch] &gt; cprog.shar
shar -B -l28 -oarc.sh *.arc
shar -f /lcl/src/u*.c &gt; u.sh
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_OPTION_ERROR)</dt> 
<dd>The command options were misconfigured.</dd> 
<dt>2 (EXIT_FILE_NOT_FOUND)</dt> 
<dd>a specified input could not be found</dd> 
<dt>3 (EXIT_CANNOT_OPENDIR)</dt> 
<dd>open/close of specified directory failed</dd> 
<dt>4 (EXIT_FAILED)</dt> 
<dd>Resource limit/miscelleaneous shar command failure</dd> 
<dt>63 (EXIT_BUG)</dt> 
<dd>There is a shar command bug. Please report it.</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>SEE ALSO</h2>
<p>unshar(1)</p> <h2>AUTHORS</h2>
<p>The <i>shar</i> and <i>unshar</i> programs is the collective work of many authors. Many people contributed by reporting problems, suggesting various improvements or submitting actual code. A list of these people is in the <i>THANKS</i> file in the sharutils distribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1994-2015 Free Software Foundation, Inc. all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please put <b>sharutils</b> in the subject line for emailed bug reports. It helps to spot the message.</p>

<p>Please send bug reports to: bug-gnu-utils@gnu.org</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>shar</b> option definitions.</p>
