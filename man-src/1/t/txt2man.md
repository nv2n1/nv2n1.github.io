---

title: "txt2man(1)"
name: "txt2man"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txt2man/"
description: "txt2man – convert flat ASCII text to man page format"
---

<p><b>txt2man </b>- convert flat ASCII text to man page format</p> <h2>SYNOPSIS</h2>
<pre><code>txt2man [-hpTX] [-t mytitle] [-P pname] [-r rel] [-s sect]
        [-v vol] [-I txt] [-B txt] [-d date] [ifile]</code></pre><h2>DESCRIPTION</h2>
<p><b>txt2man</b> converts the input text into nroff/troff standard <b><a href="/docs/linux/man/7-man/">man</a></b>(7) macros used to format Unix manual pages. Nice pages can be generated specially for commands (section 1 or 8) or for C functions reference (sections 2, 3), with the ability to recognize and format command and function names, flags, types and arguments.</p>
<p><b>txt2man</b> is also able to recognize and format sections, paragraphs, lists (standard, numbered, description, nested), cross references and literal display blocks.</p>
<p>If input file <i>ifile</i> is omitted, standard input is used. Result is displayed on standard output.</p>
<p>Here is how text patterns are recognized and processed:</p>
<dl> 
<dt><b>Sections</b></dt> 
<dd>These headers are defined by a line in upper case, starting column 1. If there is one or more leading spaces, a sub-section will be generated instead. Optionally, the Section name can be preceded by a blank line. This is useful for a better visualization of the source text to be used to generate the manpage.</dd> 
<dt><b>Paragraphs</b></dt> 
<dd>They must be separated by a blank line, and left aligned. Alternatively two blank spaces can be used to produce the same result. This option will provide a better visualization of the source text to be used to generate the manpage.</dd> 
<dt><b>Tag list</b></dt> 
<dd>The item definition is separated from the item description by at least 2 blank spaces, even before a new line, if definition is too long. Definition will be emphasized by default.</dd> 
<dt><b>Bullet list</b></dt> 
<dd>Bullet list items are defined by the first word being &quot;-&quot; or &quot;*&quot; or &quot;o&quot;.</dd> 
<dt><b>Enumerated list</b></dt> 
<dd>The first word must be a number followed by a dot.</dd> 
<dt><b>Literal display blocks</b></dt> 
<dd>This paragraph type is used to display unmodified text, for example source code. It must be separated by a blank line and be indented by a TAB. It is primarily used to format unmodified source code. It will be printed using fixed font whenever possible (troff).</dd> 
<dt><b>Cross references</b></dt> 
<dd>A cross reference (another man page) is defined by a word followed by a number in parenthesis.</dd>
</dl>
<p>Special sections:</p>
<dl> 
<dt><b>NAME</b></dt> 
<dd>The function or command name and short description are set in this section.</dd> 
<dt><b>SYNOPSIS</b></dt> 
<dd>This section receives a special treatment to identify command name, flags and arguments, and propagate corresponding attributes later in the text. If a C like function is recognized (word immediately followed by an open parenthesis), <b>txt2man</b> will print function name in bold font, types in normal font, and variables in italic font. The whole section will be printed using a fixed font family (courier) whenever possible (troff).</dd>
</dl>
<p>It is a good practice to embed documentation into source code, by using comments or constant text variables. <b>txt2man</b> allows one to do that, keeping the document source readable, usable even without further formatting (i.e. for online help) and easy to write. The result is high quality and standard complying document.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>The option <b>-h</b> displays help.</dd> 
<dt><b><b>-d</b> <i>date</i></b></dt> 
<dd>Set <i>date</i> in header. Defaults to current <i>date</i>.</dd> 
<dt><b><b>-P</b> <i>pname</i></b></dt> 
<dd>Set <i>pname</i> as project name in header. Default to uname <b>-s</b>.</dd> 
<dt><b><b>-p</b></b></dt> 
<dd>Probe title, section name and volume.</dd> 
<dt><b><b>-t</b> <i>mytitle</i></b></dt> 
<dd>Set <i>mytitle</i> as title of generated man page.</dd> 
<dt><b><b>-r</b> <i>rel</i></b></dt> 
<dd>Set <i>rel</i> as project name and release.</dd> 
<dt><b><b>-s</b> <i>sect</i></b></dt> 
<dd>Set <i>sect</i> as section in heading, usually a value from 1 to 8.</dd> 
<dt><b><b>-v</b> <i>vol</i></b></dt> 
<dd>Set <i>vol</i> as volume name, i.e. &quot;Unix user 's manual&quot;.</dd> 
<dt><b><b>-I</b> <i>txt</i></b></dt> 
<dd>Italicize <i>txt</i> in output. Can be specified more than once.</dd> 
<dt><b><b>-B</b> <i>txt</i></b></dt> 
<dd>Emphasize (bold) <i>txt</i> in output. Can be specified more than once.</dd> 
<dt><b><b>-T</b></b></dt> 
<dd>Text result previewing using PAGER, usually <b><a href="/docs/linux/man/1-more/">more</a></b>(1).</dd> 
<dt><b><b>-X</b></b></dt> 
<dd>X11 result previewing using <b><a href="/docs/linux/man/1-gxditview/">gxditview</a></b>(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PAGER</b></dt> 
<dd>name of paging command, usually <b><a href="/docs/linux/man/1-more/">more</a></b>(1), or <b><a href="/docs/linux/man/1-less/">less</a></b>(1). If not set falls back to <b><a href="/docs/linux/man/1-more/">more</a></b>(1).</dd> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>Unix timestamp that is used for <i>date</i> in header instead of current <i>date</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Try this command to format this text itself:</p>

<pre>    $ txt2man -h 2&gt;&amp;1 | txt2man -T
</pre><p>The following command will generate a manpage level 1 to foo-1.1.0 program, from foo.txt file, used as source code to previously mentioned manpage:</p>
<pre>    $ txt2man -d &quot;15 May 2016&quot; -t foo -r foo-1.1.0 -s 1 -v &quot;show stars on screen&quot; foo.txt &gt; foo.1</pre> <h2>HINTS</h2>
<p>To obtain an overall good formatting of output document, keep paragraphs indented correctly. If you have unwanted bold sections, search for multiple spaces between words, which are used to identify a tag list (term followed by a description). Choose also carefully the name of command line or function parameters, as they will be emphasized each time they are encountered in the document.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b>mandoc</b>(7), <b>rman</b>(1), <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-gxditview/">gxditview</a></b>(1), <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1).</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Automatic probe (<b>-p</b> option) works only if input is a regular file (i.e. not stdin).</dd>
</dl> <h2>AUTHOR</h2>
<p>Marc Vertes &lt;mvertes@free.fr&gt;</p>
