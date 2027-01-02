---
title: "mu-extract(1)"
name: "mu-extract"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-extract/"
description: "mu-extract – display and save message parts (attachments), and open them with other tools."
---

<p>mu-extract – display and save message parts (attachments), and open them with other tools.</p> <h2>SYNOPSIS</h2>
<p>mu [COMMON-OPTIONS] extract [OPTIONS] [FILE]</p><p>mu [COMMON-OPTIONS] extract [OPTIONS] FILE PATTERN</p><h2>DESCRIPTION</h2>
<p><b>mu extract</b> is the <b>mu</b> sub-command for extracting MIME-parts (e.g., attachments) from mail messages. The sub-command works on message files, and does not require the message to be indexed in the database.</p>

<p>For attachments, the file name used when saving it is the name of the attachment in the message. If there is no such name, or when saving non-attachment MIME-parts, a name is derived from the message-id of the message.</p>

<p>If you specify a regular express pattern as the second argument, all attachments with filenames matching that pattern will be extracted. The regular expressions are basic PCRE, and are case-sensitive by default; see <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) for more details.</p>

<p>Without any options, <b>mu extract</b> simply outputs the list of leaf MIME-parts in the message. Only `leaf' MIME-parts (including RFC822 attachments) are considered, <b>multipart/*</b> etc. are ignored.</p>

<p>Without a filename parameter, <b>mu extract</b> reads a message from standard-input. In that case, you cannot use the second, <i>PATTERN</i> parameter as this would be ambiguous; instead, use the <b>--matches</b> option.</p> <h2>EXTRACT OPTIONS</h2> <h3>-a, --save-attachments</h3>
<p>Save all MIME-parts that look like attachments.</p> <h3>--save-all</h3>
<p>Save all non-multipart MIME-parts.</p> <h3>--parts <i>parts</i></h3>
<p>Only consider the following numbered <i>parts</i> (comma-separated list). The numbers for the parts can be seen from running <b>mu extract</b> without any options but only the message file.</p> <h3>--target-dir <i>dir</i></h3>
<p>Save the parts in <i>dir</i> rather than the current working directory.</p> <h3>--overwrite</h3>
<p>Overwrite existing files with the same name; by default overwriting is not allowed.</p> <h3>-u,--uncooked</h3>
<p>By default, <b>mu</b> transforms the attachment filenames a bit (such as by replacing spaces by dashes); with this option, leave that to the minimum for creating a legal filename in the target directory.</p> <h3>--matches <i>pattern</i></h3>
<p>Attachments with filenames matching <i>pattern</i> will be extracted. The regular expressions are basic PCRE, and are case-sensitive by default; see <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) for more details.</p> <h3>--play</h3>
<p>Try to `play' (open) the attachment with the default application for the particular file type. On MacOS, this uses the <b>open</b> program, on other platforms it uses <b>xdg-open</b>. You can choose a different program by setting the <b>MU_PLAY_PROGRAM</b> environment variable.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>EXAMPLES</h2>
<p>To display information about all the MIME-parts in a message file:</p> <pre>$ mu extract msgfile
</pre> 
<p>To extract MIME-part 3 and 4 from this message, overwriting existing files with the same name:</p> <pre>$ mu extract --parts=3,4 --overwrite msgfile
</pre> 
<p>To extract all files ending in `.jpg' (case-insensitive):</p> <pre>$ mu extract msgfile '.*\.jpg'
</pre> 
<p>To extract an mp3-file, and play it in the default mp3-playing application:</p> <pre>$ mu extract --play msgfile 'whoopsididitagain.mp3'
</pre> 
<p>when reading from standard-input, you need <b>--matches</b>, so:</p> <pre>$ cat msgfile | mu extract --play --matches 'whoopsididitagain.mp3'
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1)</p>
