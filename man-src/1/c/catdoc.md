---

title: "catdoc(1)"
name: "catdoc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catdoc/"
description: "catdoc – reads MS-Word file and puts its content as plain text on standard output"
---

<p>catdoc – reads MS-Word file and puts its content as plain text on standard output</p> <h2>SYNOPSIS</h2>
<pre><code>catdoc [-vlu8btawxV] [-m number] [ -s charset] [ -d charset] [ -f output-format] file</code></pre><h2>DESCRIPTION</h2>
<p><b>catdoc</b> behaves much like <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) but it reads MS-Word file and produces human-readable text on standard output. Optionally it can use <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) escape sequences for characters which have special meaning for LaTeX. It also makes some effort to recognize MS-Word tables, although it never tries to write correct headers for LaTeX tabular environment. Additional output formats, such is HTML can be easily defined.</p>
<p><b>catdoc</b> doesn't attempt to extract formatting information other than tables from MS-Word document, so different output modes means mainly that different characters should be escaped and different ways used to represent characters, missing from output charset. See CHARACTER SUBSTITUTION below</p>

<p><b>catdoc</b> uses internal <b>unicode</b>(4) representation of text, so it is able to convert texts when charset in source document doesn't match charset on target system. See CHARACTER SETS below.</p>
<p>If no file names supplied, <b>catdoc</b> processes its standard input unless it is terminal. It is unlikely that somebody could type Word document from keyboard, so if <b>catdoc</b> invoked without arguments and stdin is not redirected, it prints brief usage message and exits. Processing of standard input (even among other files) can be forced using dash '-' as file name.</p>
<p>By default, <b>catdoc</b> wraps lines which are more than 72 chars long and separates paragraphs by blank lines. This behavior can be turned of by <b>-w</b> switch. In <i>wide</i> mode <b>catdoc prints each paragraph as one long line, suitable for import into</b> word processors that perform word wrapping.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>- shortcut for -f ascii. Produces ASCII text as output. Separates table columns with TAB</dd> 
<dt><b>-b</b></dt> 
<dd>- process broken MS-Word file. Normally, <b>catdoc checks if first 8 bytes</b> of file is Microsoft OLE signature. If so, it processes file, otherwise it just copies it to stdin. It is intended to use <b>catdoc</b> as filter for viewing all files with <i>.doc</i> extension.</dd> 
<dt><b>-d</b><i>charset</i></dt> 
<dd>- specifies destination charset name. Charset file has format described in CHARACTER SETS below and should have <b>.txt</b> extension and reside in <b>catdoc library directory ( ${prefix}/lib/aarch64-linux-gnu/catdoc). By default, current</b> locale charset is used if langinfo support compiled in.</dd> 
<dt><b>-f</b><i>format</i></dt> 
<dd>- specifies output format as described in CHARACTER SUBSTITUTION below. <b>catdoc</b> comes with two output formats - ascii and tex. You can add your own if you wish.</dd> 
<dt><b>-l</b></dt> 
<dd>Causes <b>catdoc</b> to list names of available charsets to the stdout and exit successfully.</dd> 
<dt><b>-m</b><i>number</i></dt> 
<dd>Specifies right margin for text (default 72). <b>-m 0</b> is equivalent to <b>-w</b></dd> 
<dt><b>-s</b><i>charset</i></dt> 
<dd>Specifies source charset. (one used in Word document), if Word document doesn't contain UTF-16 text. When reading rtf documents, it is typically not necessary, because rtf documents contain ansicpg specification. But it can be set wrong by Word (I've seen RTF documents on Russian, where cp1252 was specified). In this case this option would take precedence over charset, specified in the document. But source_charset statement in the configuration file have less priority than charset in the document.</dd> 
<dt><b>-t</b></dt> 
<dd>- shortcut for <b>-f tex</b> <br/> converts all printable chars, which have special meaning for <b><a href="/docs/linux/man/1-latex/">LaTeX</a></b>(1) into appropriate control sequences. Separates table columns by <b>&amp;.</b></dd> 
<dt><b>-u</b></dt> 
<dd>- declares that Word document contain UNICODE (UTF-16) representation of text (as some Word-97 documents). If catdoc fails to correct Word document with default charset, try this option.</dd> 
<dt><b>-8</b></dt> 
<dd>- declares is Word document is 8 bit. Just in case that catdoc <br/> recognizes file format incorrectly.</dd> 
<dt><b>-w</b></dt> 
<dd>disables word wrapping. By default <b>catdoc</b> output is split into lines not longer than 72 (or number, specified by -m option) characters and paragraphs are separated by blank line. With this option each paragraph is one long line.</dd> 
<dt><b>-x</b></dt> 
<dd>causes catdoc to output unknown UNICODE character as \xNNNN, instead of question marks.</dd> 
<dt><b>-v</b></dt> 
<dd>causes catdoc to print some useless information about word document structure to stdout before actual start of text.</dd> 
<dt><b>-V</b></dt> 
<dd>outputs catdoc version  </dd>
</dl> <h2>CHARACTER SETS</h2>
<p>When processing MS-Word file <b>catdoc</b> uses information about two character sets, typically different <br/> - input and output. They are stored in plain text files in <b>catdoc</b> library directory. Character set files should contain two whitespace-separated hexadecimal numbers - 8-bit code in character set and 16-bit Unicode code. Anything from hash mark to end of line is ignored, as well as blank lines.</p>
<p><b>catdoc</b> distribution includes some of these character sets. Additional character set definitions, directly usable by <b>catdoc</b> can be obtained from ftp.unicode.org. Charset files have <b>.txt</b> suffix, which shouldn't be specified in command-line or configuration files.</p>
<p>Note that <b>catdoc</b> is distributed with Cyrillic charsets as default. If you are not Russian, you probably don't want it, an should reconfigure catdoc at compile time or in runtime configuration file.</p>
<p>When dealing with documents with charsets other than default, remember that Microsoft never uses ISO charsets. While letters in, say cp1252 are at the same position as in ISO-8859-1, some punctuation signs would be lost, if you specify ISO-8859-1 as input charset. If you use cp1252, catdoc would deal with those signs as described in CHARACTER SUBSTITUTION below.</p>
 <h2>CHARACTER SUBSTITUTION</h2>
<p><b>catdoc</b> converts MS-Word file into following internal Unicode representation:</p>
<dl> 
<dt>1. Paragraphs are separated by ASCII Line Feed symbol (0x000A)</dt> 
 
<dt>2. Table cells within row are separated by ASCII Field Separator symbol</dt> 
<dd>(0x001C)</dd> 
<dt>3. Table rows are separated by ASCII Record Separator (0x001E)</dt> 
 
<dt>4. All printable characters, including whitespace are represented with their</dt> 
<dd>respective UNICODE codes.</dd>
</dl>
<p>This UNICODE representation is subsequently converted into 8-bit text in target character set using following four-step algorithm:</p>
<dl> 
<dt>1. List of special characters is searched for given Unicode character.</dt> 
<dd>If found, then appropriate multi-character sequence is output instead of character.</dd> 
<dt>2. If there is an equivalent in target character set, it is output.</dt> 
 
<dt>3. Otherwise, replacement list is searched and, if there is multi-character</dt> 
<dd>substitution for this UNICODE char, it is output.</dd> 
<dt>4. If all above fails, &quot;Unknown char&quot; symbol (question mark) is output.</dt> 

</dl>
<p>Lists of special characters and list of substitution are character set-independent, because special chars should be escaped regardless of their existence in target character set (usually, they are parts of US-ASCII, and therefore exist in any character set) and replacement list is searched only for those characters, which are not found in target character set.</p>
<p>These lists are stored in <b>catdoc</b> library directory in files with prefix of format name. These files have following format:</p>
<p>Each line can be either comment (starting with hash mark) or contain hexadecimal UNICODE value, separated by whitespace from string, which would be substituted instead of it. If string contain no whitespace it can be used as is, otherwise it should be enclosed in single or double quotes. Usual backslash sequences like <i>'\n'</i>,<i>'\t'</i> can be used in these string.</p>

 <h2>RUNTIME CONFIGURATION</h2>
<p>Upon startup catdoc reads its system-wide configuration file ( <b>catdocrc in</b> <b>catdoc</b> library directory) and then user-specific configuration file <b>${HOME}/.catdocrc.</b></p>
<p>These files can contain following directives:</p>
<dl> 
<dt><b>source_charset = </b><i>charset-name</i></dt> 
<dd>Sets default source charset, which would be used if no <b>-s</b> option specified. Consult configuration of nearby windows workstation to find one you need.</dd> 
<dt><b>target_charset = </b><i>charset-name</i></dt> 
<dd>Sets default output charset. You probably know, which one you use.</dd> 
<dt><b>charset_path = </b><i>directory-list</i></dt> 
<dd>colon-separated list of directories, which are searched for charset files. This allows you to install additional charsets in your home directory. If first directory component of path is ~ it is replaced by contents of <b>HOME</b> environment variable. On MS-DOS platform, if directory name starts with %s, it is replaced with directory of executable file. Empty element in list (i.e. two consequitve colons) is considered current directory.</dd> 
<dt><b>map_path = </b><i>directory-list</i></dt> 
<dd>colon-separated list of directories, which are searched for special character map and replacement map. Same substitution rules as in <b>charset_path</b> are applied.</dd> 
<dt><b>format = </b><i>format name</i></dt> 
<dd>Output format which would be used by default. <b>catdoc</b> comes with two formats - <b>ascii</b> and <b>tex</b> but nothing prevents you from writing your own format (set two map files - special character map and replacement map).</dd> 
<dt><b>unknown_char = </b><i>character specification</i></dt> 
<dd>sets character to output instead of unknown Unicode character (default '?') Character specification can have one of two form - character enclosed in single quotes or hexadecimal code.</dd> 
<dt><b>use_locale =</b><i>(yes|no)</i></dt> 
<dd>Enables or disables automatic selection of output charset (default <b>yes</b>), <br/> based on system locale settings (if enabled at compile time). If automatic detection is enabled, than output charset settings in the configuration files (but not in the command line) are ignored, and current system locale charset is used instead. There are no automatic choice of input charset, based of locale language, because most modern Word files (since Word 97) are Unicode anyway  </dd>
</dl> <h2>BUGS</h2>
<p>Doesn't handle fast-saves properly. Prints footnotes as separate paragraphs at the end of file, instead of producing correct LaTeX commands. Cannot distinguish between empty table cell and end of table row.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xls2csv/">xls2csv</a></b>(1), <b><a href="/docs/linux/man/1-catppt/">catppt</a></b>(1), <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1), <b>utf</b>(4), <b>unicode</b>(4)</p>
 <h2>AUTHOR</h2>
<p>V.B.Wagner &lt;vitus@45.free.net&gt;</p>
