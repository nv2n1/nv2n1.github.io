---
title: "tags(5)"
name: "tags"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tags/"
description: "tags – Vi tags file format extended in ctags projects"
---

<p>tags - Vi tags file format extended in ctags projects</p> <h2>DESCRIPTION</h2>
<p>The contents of next section is a copy of FORMAT file in Exuberant Ctags source code in its subversion repository at sourceforge.net.</p>
<p>Exceptions introduced in Universal Ctags are explained inline with &quot;EXCEPTION&quot; marker. Statements that are made further clear in Universal Ctags are explained inline with &quot;COMMENT&quot; marker.</p>

<p> <br/> ----</p>

 <h2>Proposal for extended Vi tags file format</h2>
<pre>Version: 0.06 DRAFT
Date: 1998 Feb 8
Author: Bram Moolenaar &lt;Bram at vim.org&gt; and Darren Hiebert &lt;dhiebert at users.sourceforge.net&gt;</pre>
 <h3>Introduction</h3>
<p>The file format for the &quot;tags&quot; file, as used by Vi and many of its descendants, has limited capabilities.</p>
<p>This additional functionality is desired:</p> <dl> 
<dt>1.</dt> 
<dd>Static or local tags. The scope of these tags is the file where they are defined. The same tag can appear in several files, without really being a duplicate.</dd> 
<dt>2.</dt> 
<dd>Duplicate tags. Allow the same tag to occur more then once. They can be located in a different file and/or have a different command.</dd> 
<dt>3.</dt> 
<dd>Support for C++. A tag is not only specified by its name, but also by the context (the class name).</dd> 
<dt>4.</dt> 
<dd>Future extension. When even more additional functionality is desired, it must be possible to add this later, without breaking programs that don't support it.</dd>
</dl><h3>From proposal to standard</h3>
<p>To make this proposal into a standard for tags files, it needs to be supported by most people working on versions of Vi, ctags, etc.. Currently this standard is supported by:</p> <dl> 
<dt><b>Darren Hiebert &lt;dhiebert at users.sourceforge.net&gt;</b></dt> 
<dd>Exuberant Ctags</dd> 
<dt><b>Bram Moolenaar &lt;Bram at vim.org&gt;</b></dt> 
<dd>Vim (Vi IMproved)</dd>
</dl><p>These have been or will be asked to support this standard:</p> <dl> 
<dt><b>Nvi</b></dt> 
<dd>Keith Bostic &lt;bostic at bsdi.com&gt;</dd> 
<dt><b>Vile</b></dt> 
<dd>Tom E. Dickey &lt;dickey at clark.net&gt;</dd> 
<dt><b>NEdit</b></dt> 
<dd>Mark Edel &lt;edel at ltx.com&gt;</dd> 
<dt><b>CRiSP</b></dt> 
<dd>Paul Fox &lt;fox at crisp.demon.co.uk&gt;</dd> 
<dt><b>Lemmy</b></dt> 
<dd>James Iuliano &lt;jai at accessone.com&gt;</dd> 
<dt><b>Zeus</b></dt> 
<dd>Jussi Jumppanen &lt;jussij at ca.com.au&gt;</dd> 
<dt><b>Elvis</b></dt> 
<dd>Steve Kirkendall &lt;kirkenda at cs.pdx.edu&gt;</dd> 
<dt><b>FTE</b></dt> 
<dd>Marko Macek &lt;Marko.Macek at snet.fri.uni-lj.si&gt;</dd>
</dl><h3>Backwards compatibility</h3>
<p>A tags file that is generated in the new format should still be usable by Vi. This makes it possible to distribute tags files that are usable by all versions and descendants of Vi.</p>
<p>This restricts the format to what Vi can handle. The format is:</p> <dl> 
<dt>1.</dt> 
<dd>The tags file is a list of lines, each line in the format:</dd>
</dl> 
<pre>{tagname}&lt;Tab&gt;{tagfile}&lt;Tab&gt;{tagaddress}
</pre>

<dl> 
<dt><b>{tagname}</b></dt> 
<dd>Any identifier, not containing white space.. <p>EXCEPTION: Universal Ctags violates this item of the proposal; tagname may contain spaces. However, tabs are not allowed.</p> </dd> 
<dt><b>&lt;Tab&gt;</b></dt> 
<dd>Exactly one TAB character (although many versions of Vi can handle any amount of white space).</dd> 
<dt><b>{tagfile}</b></dt> 
<dd>The name of the file where {tagname} is defined, relative to the current directory (or location of the tags file?).</dd> 
<dt><b>{tagaddress}</b></dt> 
<dd>Any Ex command. When executed, it behaves like 'magic' was not set.</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>The tags file is sorted on {tagname}. This allows for a binary search in the file.</dd> 
<dt>3.</dt> 
<dd>Duplicate tags are allowed, but which one is actually used is unpredictable (because of the binary search).</dd>
</dl><p>The best way to add extra text to the line for the new functionality, without breaking it for Vi, is to put a comment in the {tagaddress}. This gives the freedom to use any text, and should work in any traditional Vi implementation.</p>
<p>For example, when the old tags file contains:</p> 
<pre>main    main.c  /^main(argc, argv)$/
DEBUG   defines.c       89
</pre>
<p>The new lines can be:</p> 
<pre>main    main.c  /^main(argc, argv)$/;&quot;any additional text
DEBUG   defines.c       89;&quot;any additional text
</pre>
<p>Note that the ';' is required to put the cursor in the right line, and then the '&quot;' is recognized as the start of a comment.</p>
<p>For Posix compliant Vi versions this will NOT work, since only a line number or a search command is recognized. I hope Posix can be adjusted. Nvi suffers from this.</p> <h3>Security</h3>
<p>Vi allows the use of any Ex command in a tags file. This has the potential of a trojan horse security leak.</p>
<p>The proposal is to allow only Ex commands that position the cursor in a single file. Other commands, like editing another file, quitting the editor, changing a file or writing a file, are not allowed. It is therefore logical to call the command a tagaddress.</p>
<p>Specifically, these two Ex commands are allowed:</p> <dl> 
<dt>•</dt> 
<dd>A decimal line number:</dd>
</dl> 
<pre>89
</pre>
<dl> 
<dt>•</dt> 
<dd>A search command. It is a regular expression pattern, as used by Vi, enclosed in // or ??:</dd>
</dl> 
<pre>/^int c;$/
?main()?
</pre>
<p>There are two combinations possible:</p> <dl> 
<dt>•</dt> 
<dd>Concatenation of the above, with ';' in between. The meaning is that the first line number or search command is used, the cursor is positioned in that line, and then the second search command is used (a line number would not be useful). This can be done multiple times. This is useful when the information in a single line is not unique, and the search needs to start in a specified line.</dd>
</dl> 
<pre>/struct xyz {/;/int count;/
389;/struct foo/;/char *s;/
</pre>
<dl> 
<dt>•</dt> 
<dd>A trailing comment can be added, starting with ';&quot;' (two characters: semi-colon and double-quote). This is used below.</dd>
</dl> 
<pre>89;&quot; foo bar
</pre>
<p>This might be extended in the future. What is currently missing is a way to position the cursor in a certain column.</p> <h3>Goals</h3>
<p>Now the usage of the comment text has to be defined. The following is aimed at:</p> <dl> 
<dt>1.</dt> 
<dd>Keep the text short, because:</dd>
</dl> <ul> <li>The line length that Vi can handle is limited to 512 characters.</li> <li>Tags files can contain thousands of tags. I have seen tags files of several Mbytes.</li> <li>More text makes searching slower.</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>Keep the text readable, because:</dd>
</dl> <ul> <li>It is often necessary to check the output of a new ctags program.</li> <li>Be able to edit the file by hand.</li> <li>Make it easier to write a program to produce or parse the file.</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Don't use special characters, because:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>It should be possible to treat a tags file like any normal text file.</dd>
</dl>
<h3>Proposal</h3>
<p>Use a comment after the {tagaddress} field. The format would be:</p> 
<pre>{tagname}&lt;Tab&gt;{tagfile}&lt;Tab&gt;{tagaddress}[;&quot;&lt;Tab&gt;{tagfield}..]
</pre>
<dl> 
<dt><b>{tagname}</b></dt> 
<dd>Any identifier, not containing white space.. <p>EXCEPTION: Universal Ctags violates this item of the proposal; name may contain spaces. However, tabs are not allowed. Conversion, for some characters including &lt;Tab&gt; in the &quot;value&quot;, explained in the last of this section is applied.</p> </dd> 
<dt><b>&lt;Tab&gt;</b></dt> 
<dd>Exactly one TAB character (although many versions of Vi can handle any amount of white space).</dd> 
<dt><b>{tagfile}</b></dt> 
<dd>The name of the file where {tagname} is defined, relative to the current directory (or location of the tags file?).</dd> 
<dt><b>{tagaddress}</b></dt> 
<dd>Any Ex command. When executed, it behaves like 'magic' was not set. It may be restricted to a line number or a search pattern (Posix). <p>COMMENT: {tagaddress} could contain tab characters. See ctags-client-tools(7) to know how to programmatically extract {tagaddress} (called &quot;pattern field&quot; there) and parse it.</p> </dd>
</dl><p>Optionally:</p> <dl> 
<dt><b>;&quot;</b></dt> 
<dd>semicolon + doublequote: Ends the tagaddress in way that looks like the start of a comment to Vi.</dd> 
<dt><b>{tagfield}</b></dt> 
<dd>See below.</dd>
</dl><p>A tagfield has a name, a colon, and a value: &quot;name:value&quot;.</p> <ul> <li>The name consist only out of alphabetical characters. Upper and lower case are allowed. Lower case is recommended. Case matters (&quot;kind:&quot; and &quot;Kind: are different tagfields). <p>EXCEPTION: Universal Ctags allows users to use a numerical character in the name other than its initial letter.</p> </li> <li>The value may be empty. It cannot contain a &lt;Tab&gt;.</li>
</ul> <ul> <li>When a value contains a <b>\t</b>, this stands for a &lt;Tab&gt;.</li> <li>When a value contains a <b>\r</b>, this stands for a &lt;CR&gt;.</li> <li>When a value contains a <b>\n</b>, this stands for a &lt;NL&gt;.</li> <li>When a value contains a <b>\\</b>, this stands for a single <b>\</b> character.</li>
</ul>
<p>Other use of the backslash character is reserved for future expansion. Warning: When a tagfield value holds an MS-DOS file name, the backslashes must be doubled!</p>
<p>EXCEPTION: Universal Ctags introduces more conversion rules.</p> <ul> <li>When a value contains a <b>\a</b>, this stands for a &lt;BEL&gt; (0x07).</li> <li>When a value contains a <b>\b</b>, this stands for a &lt;BS&gt; (0x08).</li> <li>When a value contains a <b>\v</b>, this stands for a &lt;VT&gt; (0x0b).</li> <li>When a value contains a <b>\f</b>, this stands for a &lt;FF&gt; (0x0c).</li> <li>The characters in range 0x01 to 0x1F included, and 0x7F are converted to <b>\x</b> prefixed hexadecimal number if the characters are not handled in the above &quot;value&quot; rules.</li>
</ul>
<p>EXCEPTION: Universal Ctags allows all these escape sequences in {tagname} and {tagfile} also. However, about {tagfile}, a condition must be satisfied. See &quot;Exceptions in Universal Ctags&quot; about the condition.</p> <dl> 
<dt>•</dt> 
<dd>The leading space (0x20) and <b>!</b> (0x21) in {tagname} are converted to <b>\x</b> prefixed hexadecimal number (<b>\x20</b> and <b>\x21</b>) if the tag is not a pseudo-tag. As described later, a pseudo-tag starts with <b>!</b>. These rules are for distinguishing pseudo-tags and non pseudo-tags (regular tags) when tags lines in a tag file are sorted.</dd>
</dl>
<p>Proposed tagfield names:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">FIELD-NAME</td> <td>DESCRIPTION</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">arity</td> <td>Number of arguments for a function tag.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">class</td> <td>Name of the class for which this tag is a member or method.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">enum</td> <td>Name of the enumeration in which this tag is an enumerator.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">file</td> <td>Static (local) tag, with a scope of the specified file. When the value is empty, {tagfile} is used.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">function</td> <td>Function in which this tag is defined. Useful for local variables (and functions). When functions nest (e.g., in Pascal), the function names are concatenated, separated with '/', so it looks like a path.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">kind</td> <td>Kind of tag. The value depends on the language. For C and C++ these kinds are recommended: 0.0 c class name d define (from #define XXX) e enumerator f function or method name F file name g enumeration name m member (of structure or class data) p function prototype s structure name t typedef u union name v variable 168u When this field is omitted, the kind of tag is undefined.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">struct</td> <td>Name of the struct in which this tag is a member.</td> </tr> <tr> <td style="border-right-style: solid;">union</td> <td>Name of the union in which this tag is a member.</td> </tr>
</table>
<p>Note that these are mostly for C and C++. When tags programs are written for other languages, this list should be extended to include the used field names. This will help users to be independent of the tags program used.</p>
<p>Examples:</p> 
<pre>asdf    sub.cc  /^asdf()$/;&quot;    new_field:some\svalue   file:
foo_t   sub.h   /^typedef foo_t$/;&quot;     kind:t
func3   sub.p   /^func3()$/;&quot;   function:/func1/func2   file:
getflag sub.c   /^getflag(arg)$/;&quot;      kind:f  file:
inc     sub.cc  /^inc()$/;&quot;     file: class:PipeBuf
</pre>
<p>The name of the &quot;kind:&quot; field can be omitted. This is to reduce the size of the tags file by about 15%. A program reading the tags file can recognize the &quot;kind:&quot; field by the missing ':'. Examples:</p> 
<pre>foo_t   sub.h   /^typedef foo_t$/;&quot;     t
getflag sub.c   /^getflag(arg)$/;&quot;      f       file:
</pre>
<p>Additional remarks:</p> <dl> 
<dt>•</dt> 
<dd>When a tagfield appears twice in a tag line, only the last one is used.</dd>
</dl><p>Note about line separators:</p>
<p>Vi traditionally runs on Unix systems, where the line separator is a single linefeed character &lt;NL&gt;. On MS-DOS and compatible systems &lt;CR&gt;&lt;NL&gt; is the standard line separator. To increase portability, this line separator is also supported.</p>
<p>On the Macintosh a single &lt;CR&gt; is used for line separator. Supporting this on Unix systems causes problems, because most fgets() implementation don't see the &lt;CR&gt; as a line separator. Therefore the support for a &lt;CR&gt; as line separator is limited to the Macintosh.</p>
<p>Summary:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">line separator</td> <td style="border-right-style: solid;">generated on</td> <td>accepted on</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">&lt;LF&gt;</td> <td style="border-right-style: solid;">Unix</td> <td>Unix, MS-DOS, Macintosh</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">&lt;CR&gt;</td> <td style="border-right-style: solid;">Macintosh</td> <td>Macintosh</td> </tr> <tr> <td style="border-right-style: solid;">&lt;CR&gt;&lt;LF&gt;</td> <td style="border-right-style: solid;">MS-DOS</td> <td>Unix, MS-DOS, Macintosh</td> </tr>
</table>
<p>The characters &lt;CR&gt; and &lt;LF&gt; cannot be used inside a tag line. This is not mentioned elsewhere (because it's obvious).</p>
<p>Note about white space:</p>
<p>Vi allowed any white space to separate the tagname from the tagfile, and the filename from the tagaddress. This would need to be allowed for backwards compatibility. However, all known programs that generate tags use a single &lt;Tab&gt; to separate fields.</p>
<p>There is a problem for using file names with embedded white space in the tagfile field. To work around this, the same special characters could be used as in the new fields, for example <b>\s</b>. But, unfortunately, in MS-DOS the backslash character is used to separate file names. The file name <b>c:\vim\sap</b> contains <b>\s</b>, but this is not a &lt;Space&gt;. The number of backslashes could be doubled, but that will add a lot of characters, and make parsing the tags file slower and clumsy.</p>
<p>To avoid these problems, we will only allow a &lt;Tab&gt; to separate fields, and not support a file name or tagname that contains a &lt;Tab&gt; character. This means that we are not 100% Vi compatible. However, there is no known tags program that uses something else than a &lt;Tab&gt; to separate the fields. Only when a user typed the tags file himself, or made his own program to generate a tags file, we could run into problems. To solve this, the tags file should be filtered, to replace the arbitrary white space with a single &lt;Tab&gt;. This Vi command can be used:</p> 
<pre>:%s/^\([^ ^I]*\)[ ^I]*\([^ ^I]*\)[ ^I]*/\1^I\2^I/
</pre>
<p>(replace ^I with a real &lt;Tab&gt;).</p>
<p>COMMENT: Universal Ctags running on MS Windows converts the <b>\</b> separator to <b>/</b> by default, and allows the escape sequences even in {tagfile} if a condition is satisfied. See &quot;Exceptions in Universal Ctags&quot; about the condition.</p>
<p>TAG FILE INFORMATION:</p>
<p>Pseudo-tag lines can be used to encode information into the tag file regarding details about its content (e.g. have the tags been sorted?, are the optional tagfields present?), and regarding the program used to generate the tag file. This information can be used both to optimize use of the tag file (e.g. enable/disable binary searching) and provide general information (what version of the generator was used).</p>
<p>The names of the tags used in these lines may be suitably chosen to ensure that when sorted, they will always be located near the first lines of the tag file. The use of &quot;!_TAG_&quot; is recommended. Note that a rare tag like &quot;!&quot; can sort to before these lines. The program reading the tags file should be smart enough to skip over these tags.</p>
<p>The lines described below have been chosen to convey a select set of information.</p>
<p>Tag lines providing information about the content of the tag file:</p> 
<pre>!_TAG_FILE_FORMAT   {version-number}        /optional comment/
!_TAG_FILE_SORTED   {0|1}                   /0=unsorted, 1=sorted/
</pre>
<p>The {version-number} used in the tag file format line reserves the value of &quot;1&quot; for tag files complying with the original UNIX vi/ctags format, and reserves the value &quot;2&quot; for tag files complying with this proposal. This value may be used to determine if the extended features described in this proposal are present.</p>
<p>Tag lines providing information about the program used to generate the tag file, and provided solely for documentation purposes:</p> 
<pre>!_TAG_PROGRAM_AUTHOR        {author-name}   /{email-address}/
!_TAG_PROGRAM_NAME  {program-name}  /optional comment/
!_TAG_PROGRAM_URL   {URL}   /optional comment/
!_TAG_PROGRAM_VERSION       {version-id}    /optional comment/
</pre>
<p>EXCEPTION: Universal Ctags introduces more kinds of pseudo-tags. See ctags-client-tools(7) about them.</p>
<p>COMMENT: Though pseudo-tags are semantically different from regular tags, They use the same format, which is:</p> 
<pre>{tagname}&lt;Tab&gt;{tagfile}&lt;Tab&gt;{tagaddress}
</pre>
<p>, and the escape sequences and illegal characters explained in &quot;Proposal&quot; section also applies to pseudo-tags.</p>

<p> <br/> ----</p>

 <h2>Exceptions in Universal Ctags</h2>
<p>Universal Ctags supports this proposal with some exceptions.</p> <h3>Exceptions</h3> <dl> 
<dt>1.</dt> 
<dd>{tagname} in tags file generated by Universal Ctags may contain spaces and several escape sequences. Parsers for documents like Tex and reStructuredText, or liberal languages such as JavaScript need these exceptions. See {tagname} of Proposal section for more detail about the conversion.</dd> 
<dt>2.</dt> 
<dd>{tagfile} in tags file generated by Universal Ctags may contain spaces and several escape sequences if <b>\</b> characters are not used as filename separators. UNIX-like systems use <b>/</b> for the purpose. On MS Windows, Universal Ctags converts <b>\</b> in filenames to <b>/</b> by default. So, generally this condition is satisfied. Universal Ctags emits several pseudo tags telling whether the condition is satisfied or not. See ctags-client-tools(7) about these pseudo tags.</dd> 
<dt>3.</dt> 
<dd>&quot;name&quot; part of {tagfield} in a tag generated by Universal Ctags may contain numeric characters, but the first character of the &quot;name&quot; must be alphabetic.</dd>
</dl><h3>Compatible output and weakness</h3>
<p>Default behavior (<b>--output-format=u-ctags</b> option) has the exceptions. On the other hand, with <b>--output-format=e-ctags</b> option ctags has no exception; Universal Ctags command may use the same file format as Exuberant Ctags. However, <b>--output-format=e-ctags</b> throws away a tag entry which name includes a space or a tab character. <b>TAG_OUTPUT_MODE</b> pseudo-tag tells which format is used when ctags generating tags file.</p> <h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7), ctags-incompatibilities(7), <a href="/docs/linux/man/1-readtags/">readtags</a>(1)</p>
