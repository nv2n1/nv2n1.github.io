---
title: "App::DocKnot::Spin::Thread(3)"
name: "app-docknot-spin-thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-thread/"
description: "App::DocKnot::Spin::Thread – Generate HTML from the macro language thread"
---

<p>App::DocKnot::Spin::Thread – Generate HTML from the macro language thread</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::Thread;
    my $input  = 'some thread';
    my $thread = App::DocKnot::Spin::Thread-&gt;new();
    my $output = $thread-&gt;spin_thread($input);
    use App::DocKnot::Spin::Sitemap;
    use App::DocKnot::Spin::Versions;
    my $sitemap  = App::DocKnot::Spin::Sitemap-&gt;new('/input/.sitemap');
    my $versions = App::DocKnot::Spin::Versions-&gt;new('/input/.versions');
    $thread = App::DocKnot::Spin::Thread-&gt;new({
        source   =&gt; '/input',
        output   =&gt; '/output',
        sitemap  =&gt; $sitemap,
        versions =&gt; $versions,
    });
    $thread-&gt;spin_thread_file('/input/file.th', '/output/file.html');
    $thread-&gt;spin_thread_output(
        $input, '/path/to/file.pod', 'POD', '/output/file.html'
    );</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules Git::Repository, Image::Size, List::SomeUtils, and Path::Tiny, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This component of DocKnot implements the macro language thread, which is designed for writing simple HTML pages using somewhat nicer syntax, catering to my personal taste, and supporting variables and macros to make writing pages less tedious.</p>
<p>For the details of the thread language, see &quot;THREAD LANGUAGE&quot; below.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Spin::Thread object. A single converter object can be used repeatedly to convert a tree of files, or can convert a single file. ARGS should be a hash reference with one or more of the following keys, all of which are optional:</dd>
</dl> <dl> 
<dt>output</dt> 
<dd>The path to the root of the output tree when converting a tree of files. This will be used to calculate relative path names for generating inter-page links using the provided &quot;sitemap&quot; argument. If &quot;sitemap&quot; is given, this option should also always be given.</dd> 
<dt>sitemap</dt> 
<dd>An App::DocKnot::Spin::Sitemap object. This will be used to create inter-page links and implement the &quot;\sitemap&quot; command. For inter-page links, the &quot;output&quot; argument must also be provided.</dd> 
<dt>source</dt> 
<dd>The path to the root of the input tree. If given, and if the input tree appears to be a Git repository, &quot;git log&quot; will be used to get more accurate last modification timestamps for files, which in turn are used to add last modified dates to the footer of the generated page.</dd> 
<dt>style-url</dt> 
<dd>The base URL for style sheets. A style sheet specified in a &quot;\heading&quot; command will be considered to be relative to this URL and this URL will be prepended to it. If this option is not given, the name of the style sheet will be used verbatim as its URL, except with &quot;.css&quot; appended.</dd> 
<dt>versions</dt> 
<dd>An App::DocKnot::Spin::Versions object. This will be used as the source of data for the &quot;\release&quot; and &quot;\version&quot; commands.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>spin_thread(THREAD[, INPUT])</dt> 
<dd>Convert the given thread to HTML, returning the result. When run via this API, App::DocKnot::Spin::Thread will not be able to obtain sitemap information even if a sitemap was provided and therefore will not add inter-page links. INPUT, if given, is the full path to the original source file, used for relative paths and modification time information.</dd> 
<dt>spin_thread_file([INPUT[, OUTPUT]])</dt> 
<dd>Convert a single thread file to HTML. INPUT is the path of the thread file and OUTPUT is the path of the output file. OUTPUT or both INPUT and OUTPUT may be omitted, in which case standard input or standard output, respectively, will be used. <p>If OUTPUT is omitted, App::DocKnot::Spin::Thread will not be able to obtain sitemap information even if a sitemap was provided and therefore will not add inter-page links.</p> </dd> 
<dt>spin_thread_output(THREAD, INPUT, TYPE[, OUTPUT])</dt> 
<dd>Convert the given thread to HTML, writing the result to OUTPUT. If OUTPUT is not given, write the results to standard output. This is like <b>spin_thread()</b> but does use sitemap information and adds inter-page links. It should be used when the thread input is the result of an intermediate conversion step of a known input file. INPUT should be the full path to the original source file, used for relative paths and modification time information. TYPE should be set to a one-word description of the format of the input file and is used for the page footer.</dd>
</dl> <h2>THREAD LANGUAGE</h2> <h3>Basic Syntax</h3>
<p>A thread file is Unicode text with a blank line between paragraphs.</p>
<p>There is no need to explicitly mark paragraphs; paragraph boundaries will be inferred from the blank line between them and the appropriate &quot;&lt;p&gt;&quot; tags will be added to the HTML output.</p>
<p>There is no need to escape any character except &quot;\&quot; (which should be written as &quot;\\&quot;) and an unbalanced &quot;[&quot; or &quot;]&quot; (which should be written as &quot;\entity[91]&quot; or &quot;\entity[93]&quot; respectively). Escaping &quot;[&quot; or &quot;]&quot; is not necessary if the brackets are balanced within the paragraph, and therefore is only rarely needed.</p>
<p>Commands begin with &quot;\&quot;. For example, the command to insert a line break (corresponding to the &quot;&lt;br&gt;&quot; tag in HTML) is &quot;\break&quot;. If the command takes arguments, they are enclosed in square brackets after the command. If there are multiple arguments, they are each enclosed in square brackets and follow each other. Any amount of whitespace (but nothing else) is allowed between the command and the arguments, or between the arguments. So, for example, all of the following are entirely equivalent:</p>

<pre>    \link[index.html][Main page]
    \link  [index.html]  [Main page]
    \link[index.html]
    [Main page]
    \link
    [index.html]
    [Main page]
</pre>
<p>(&quot;\link&quot; is a command that takes two arguments.)</p>
<p>Command arguments may contain paragraphs of text, other commands, and so forth, nested arbitrarily (although this may not make sense for all arguments of all commands, of course).</p>
<p>Some commands take an additional optional formatting instruction argument. That argument is enclosed in parentheses and placed before any other arguments. It specifies the &quot;class&quot; attribute for that HTML tag, for use with style sheets, or the &quot;id&quot; attribute, for use with style sheets or as an anchor. If the argument begins with &quot;#&quot;, it will be taken to be an &quot;id&quot;. Otherwise, it will be taken as a &quot;class&quot;.</p>
<p>For example, a first-level heading is normally written as:</p>

<pre>    \h1[Heading]
</pre>
<p>(with one argument). Either of the following will add a class attribute of &quot;header&quot; to that HTML container that can be referred to in style sheets:</p>

<pre>    \h1(header)[Heading]
    \h1  (header)  [Heading]
</pre>
<p>and the following would add an id attribute of &quot;intro&quot; to the heading so that it could be referred to with the anchor &quot;#intro&quot;:</p>

<pre>    \h1(#intro)[Introduction]
</pre>
<p>Note that the heading commands have special handling for &quot;id&quot; attributes; see below for more details.</p> <h3>Basic Format</h3>
<p>There are two commands that are required to occur in every document.</p>
<p>The first is &quot;\heading&quot;, which must occur before any regular page text. It takes two arguments: the page title (the title that shows up in the window title bar for the browser and is the default text for bookmarks, not anything that's displayed as part of the body of the page), and the style sheet to use. If there is no style sheet for this page, the second argument is still required but should be empty (&quot;[]&quot;).</p>
<p>The second required command is &quot;\signature&quot;, which must be the last command in the file. &quot;\signature&quot; will take care of appending the signature, appending navigation links, closing any open blocks, and any other cleanup that has to happen at the end of a generated HTML page.</p>
<p>You can include other files with the &quot;\include&quot; command, although it has a few restrictions. The &quot;\include&quot; command must appear either at the beginning of the file or after a blank line, and should be followed by a blank line. Be careful not to include the same file recursively as there is no current protection against infinite loops.</p>
<p>Thread files will not be automatically respun when included files change, so you will need touch the thread file to force the corresponding output file to be regenerated.</p>
<p>All further thread commands are divided into block commands and inline commands. These roughly correspond to HTML 5's &quot;flow content&quot; and &quot;phrasing content&quot; respectively.</p> <h3>Block Commands</h3>
<p>Block commands are commands that should occur in a paragraph by themselves, not contained in a paragraph with other text. They indicate high-level structural elements of the page. &quot;\heading&quot; and &quot;\include&quot; were already discussed above, but here is a complete list. Any argument of TEXT can be multiple paragraphs and contain other embedded block commands (so you can nest a list inside another list, for example).</p>
<dl> 
<dt>\block[TEXT]</dt> 
<dd>Put TEXT in an indented block, equivalent to &quot;&lt;blockquote&gt;&quot; in HTML. Used primarily for quotations or license statements embedded in regular text.</dd> 
<dt>\bullet[TEXT]</dt> 
<dd>TEXT is formatted as an item in a bullet list. This is like &quot;&lt;li&gt;&quot; inside &quot;&lt;ul&gt;&quot; in HTML, but the surrounding list tags are inferred automatically and handled correctly when multiple &quot;\bullet&quot; commands are used in a row. <p>Normally, TEXT is treated like a paragraph. If used with a formatting instruction of &quot;packed&quot;, such as:</p>  <pre>    \bullet(packed)[First item]
    </pre> <p>then the TEXT argument will not be treated as a paragraph and will not be surrounded in &quot;&lt;p&gt;&quot;. No block commands should be used inside this type of &quot;\bullet&quot; command. This variation will, on most browsers, not put any additional whitespace around the line, which will produce better formatting for bullet lists where each item is a single line.</p> </dd> 
<dt>\desc[HEADING][TEXT]</dt> 
<dd>An element in a description list, where each item has a tag HEADING and an associated body text of TEXT, like &quot;&lt;dt&gt;&quot; and &quot;&lt;dd&gt;&quot; in HTML. As with &quot;\bullet&quot;, the &quot;&lt;dl&gt;&quot; tags are inferred automatically.</dd> 
<dt>\div[TEXT]</dt> 
<dd>Does nothing except wrap TEXT in an HTML &quot;&lt;div&gt;&quot; tag. The only purpose of this command is to use it with a formatting instruction to generate an HTML &quot;class&quot; attribute on the &quot;&lt;div&gt;&quot; tag.</dd> 
<dt>\h1[HEADING] .. \h6[HEADING]</dt> 
<dd>Level one through level six headings, just like &quot;&lt;h1&gt;&quot; .. &quot;&lt;h6&gt;&quot; in HTML. If given an &quot;id&quot; formatting instruction, such as:  <pre>    \h1(#anchor)[Heading]
    </pre> <p>then not only will an id attribute be added to the &quot;&lt;h1&gt;&quot; container but the text of the heading will also be enclosed in an &quot;&lt;a name&gt;&quot; container to ensure that &quot;#anchor&quot; can be used as an anchor in a link in older browsers that don't understand &quot;id&quot; attributes. This is special handling that only works with &quot;\h1&quot; through &quot;\h6&quot;, not with other commands.</p> </dd> 
<dt>\heading[TITLE][STYLE]</dt> 
<dd>Set the page title to TITLE and the style sheet to STYLE and emit the HTML page header. If a &quot;style-url&quot; argument was given, that base URL will be prepended to STYLE to form the URL for the style sheet; otherwise, STYLE will be used verbatim as a URL except with &quot;.css&quot; appended. <p>This command must come after any &quot;\id&quot; or &quot;\rss&quot; commands and may come after commands that don't produce any output (such as macro definitions or &quot;\include&quot; of files that produce no output) but otherwise must be the first command of the file.</p> </dd> 
<dt>\id[ID]</dt> 
<dd>Sets the Subversion, CVS, or RCS revision number and time. ID should be the string &quot;$Id$&quot;, which will be expanded by Subversion, CVS, and RCS. This string is embedded verbatim in an HTML comment near the beginning of the generated output, and is used to determine last modified information for the file (used by the &quot;\signature&quot; command). <p>For this command to behave properly, it must be given before &quot;\heading&quot;.</p> </dd> 
<dt>\include[FILE]</dt> 
<dd>Include FILE after the current paragraph. If multiple files are included in the same paragraph, they're included in reverse order, but this behavior may change in later versions and should not be relied on. It's strongly recommended to always put the &quot;\include&quot; command in its own paragraph. Don't put &quot;\heading&quot; or &quot;\signature&quot; into an included file; the results won't be correct.</dd> 
<dt>\number[TEXT]</dt> 
<dd>TEXT is formatted as an item in a numbered list, like &quot;&lt;li&gt;&quot; inside &quot;&lt;ol&gt;&quot; in HTML. As with &quot;\bullet&quot; and &quot;\desc&quot;, the surrounding tags are inferred automatically. <p>As with &quot;\bullet&quot;, a formatting instruction of &quot;packed&quot; will omit the paragraph tags around TEXT for better formatting with a list of short items. See the description under &quot;\bullet&quot; for more information.</p> </dd> 
<dt>\pre[TEXT]</dt> 
<dd>Insert TEXT preformatted, preserving spacing and line breaks. This uses the HTML &quot;&lt;pre&gt;&quot; tag, and therefore is normally also shown in a fixed-width font by the browser. <p>When using &quot;\pre&quot; inside indented blocks or lists, some care must be taken with indentation whitespace. Normally, the browser indents text inside &quot;\pre&quot; relative to the enclosing block, so you should only put as much whitespace before each line in &quot;\pre&quot; as those lines should be indented relative to the enclosing text. However <b>lynx</b>, unfortunately, indents relative to the left margin, so it's difficult to use indentation that looks correct in both <b>lynx</b> and other browsers.</p> </dd> 
<dt>\quote[TEXT][AUTHOR][CITATION]</dt> 
<dd>Used for quotes at the top of a web page. <p>The whole text will be enclosed in a &quot;&lt;blockquote&gt;&quot; tag with class &quot;quote&quot; for style sheets. TEXT may be multiple paragraphs. Any formatting instruction given to &quot;\quote&quot; will be used as the formatting instruction for each paragraph in TEXT (so an &quot;id&quot; is normally not appropriate).</p> <p>If the formatting instruction is &quot;broken&quot;, line breaks in TEXT will be honored by inserting &quot;&lt;br&gt;&quot; tags at the end of each line. Use this for poetry or other cases where line breaks are significant.</p> <p>A final paragraph will then be added with class &quot;attribution&quot; if the formatting instruction is &quot;broken&quot; or &quot;short&quot; and class &quot;long-attrib&quot; otherwise. This paragraph will contain the AUTHOR, a comma, and then CITATION. CITATION will be omitted if empty.</p> </dd> 
<dt>\rss[URL][TITLE]</dt> 
<dd>Indicates that this page has a corresponding RSS feed at the URL URL. The title of the RSS feed (particularly important if a page has more than one feed) is given by TITLE. <p>The feed links are included in the page header output by &quot;\heading&quot;, so this command must be given before &quot;\heading&quot; to be effective.</p> </dd> 
<dt>\rule</dt> 
<dd>A horizontal rule, &quot;&lt;hr&gt;&quot; in HTML.</dd> 
<dt>\sitemap</dt> 
<dd>Inserts a bullet list showing the structure of the whole site. A &quot;sitemap&quot; argument must be provided to the constructor to use this command. (If invoked via App::DocKnot::Spin, this means a <i>.sitemap</i> file must be present at the root of the source directory.) <p>Be aware that <b>spin</b> doesn't know whether a file contains a &quot;\sitemap&quot; command and hence won't know to regenerate a file when the <i>.sitemap</i> file has changed. You will need touch the source file to force it to be respun.</p> </dd> 
<dt>\table[OPTIONS][BODY]</dt> 
<dd>Creates a table. <p>The OPTIONS text is added verbatim to the &lt;table&gt; tag in the generated HTML, so it can be used to set various HTML attributes like &quot;cellpadding&quot; that aren't easily accessible in a portable fashion from style sheets.</p> <p>BODY is the body of the table, which should generally consist exclusively of &quot;\tablehead&quot; and &quot;\tablerow&quot; commands.</p> <p>An example table:</p>  <pre>    \table[rules=&quot;cols&quot; borders=&quot;1&quot;][
        \tablehead [Older Versions]     [Webauth v3]
        \tablerow  [suauthSidentSrvtab] [WebAuthKeytab]
        \tablerow  [suauthFailAction]   [WebAuthLoginURL]
        \tablerow  [suauthDebug]        [WebAuthDebug]
        \tablerow  [suauthProxyHeader]  [(use mod_headers)]
    ]
    </pre> </dd> 
<dt>\tablehead[CELL][CELL] ...</dt> 
<dd>A heading row in a table. &quot;\tablehead&quot; takes any number of CELL arguments, wraps them all in a &quot;&lt;tr&gt;&quot; table row tag, and puts each cell inside &quot;&lt;th&gt;&quot;. <p>If a cell should have a class attribute, use a &quot;\class&quot; command around the CELL text. The class attribute will be &quot;lifted&quot; up to become an attribute of the enclosing &quot;&lt;th&gt;&quot; tag.</p> </dd> 
<dt>\tablerow[CELL][CELL] ...</dt> 
<dd>A regular row in a table. &quot;\tablerow&quot; takes any number of CELL arguments, wraps them all in a &quot;&lt;tr&gt;&quot; table row tag, and puts each cell inside &quot;&lt;td&gt;&quot;. <p>If a cell should have a class attribute, use a &quot;\class&quot; command around the CELL text. The class attribute will be &quot;lifted&quot; up to become an attribute of the enclosing &quot;&lt;td&gt;&quot; tag.</p> </dd>
</dl> <h3>Inline Commands</h3>
<p>Inline commands can be used in the middle of a paragraph intermixed with other text. Most of them are simple analogs to their HTML counterparts. All of the following take a single argument (the enclosed text), an optional formatting instruction, and map to simple HTML tags:</p>

<pre>    \bold       &lt;b&gt;&lt;/b&gt;                 (usually use \strong)
    \cite       &lt;cite&gt;&lt;/cite&gt;
    \code       &lt;code&gt;&lt;/code&gt;
    \emph       &lt;em&gt;&lt;/em&gt;
    \italic     &lt;i&gt;&lt;/i&gt;                 (usually use \emph)
    \strike     &lt;strike&gt;&lt;/strike&gt;       (should use styles)
    \strong     &lt;strong&gt;&lt;/strong&gt;
    \sub        &lt;sub&gt;&lt;/sub&gt;
    \sup        &lt;sup&gt;&lt;/sup&gt;
    \under      &lt;u&gt;&lt;/u&gt;                 (should use styles)
</pre>
<p>Here are the other inline commands:</p>
<dl> 
<dt>\break</dt> 
<dd>A forced line break, &quot;&lt;br&gt;&quot; in HTML.</dd> 
<dt>\class[TEXT]</dt> 
<dd>Does nothing except wrap TEXT in an HTML &quot;&lt;span&gt;&quot; tag. The only purpose of this command is to use it with a formatting instruction to generate an HTML &quot;class&quot; attribute on the &quot;&lt;span&gt;&quot; tag. For example, you might write:  <pre>    \class(red)[A style sheet can make this text red.]
    </pre> <p>and then use a style sheet that changes the text color for class &quot;red&quot;.</p> </dd> 
<dt>\entity[CODE]</dt> 
<dd>An HTML entity with code CODE. This normally becomes &quot;&amp;CODE;&quot; or &quot;&amp;#CODE;&quot; in the generated HTML, depending on whether CODE is entirely numeric. <p>Use &quot;\entity[91]&quot; and &quot;\entity[93]&quot; for unbalanced &quot;[&quot; and &quot;]&quot; characters, respectively.</p> <p>Thread source is UTF-8, so this command is normally only necessary to escape unbalanced square brackets.</p> </dd> 
<dt>\image[URL][TEXT]</dt> 
<dd>Insert an inline image. TEXT is the alt text for the image (which will be displayed on non-graphical browsers). Height and width tags are added automatically if the URL is a relative path name and the corresponding file exists and is supported by the Perl module Image::Size.</dd> 
<dt>\link[URL][TEXT]</dt> 
<dd>Create a link to URL with link text TEXT. Equivalent to &quot;&lt;a href&gt;&quot;.</dd> 
<dt>\release[PACKAGE]</dt> 
<dd>If the &quot;versions&quot; argument was provided, replaced with the latest release date of PACKAGE. The date will be in the UTC time zone, not the local time zone.</dd> 
<dt>\size[FILE]</dt> 
<dd>Replaced with the size of FILE in B, KB, MB, GB, or TB as is most appropriate, without decimal places. The next largest unit is used if the value is larger than 1024. 1024 is used as the scaling factor, not 1000.</dd> 
<dt>\version[PACKAGE]</dt> 
<dd>If the &quot;versions&quot; argument was provided, replaced with the latest version of PACKAGE.</dd>
</dl> <h3>Defining Variables and Macros</h3>
<p>One of the reasons to use thread instead of HTML is the ability to define new macros on the fly. If there are constructs that are used more than once in the page, you can define a macro at the top of that page and then use it throughout the page.</p>
<p>A variable can be defined with the command:</p>

<pre>    \=[VARIABLE][VALUE]
</pre>
<p>where VARIABLE is the name that will be used (can only be alphanumerics plus underscore) and VALUE is the value that string will expand into. Any later occurrence of \=VARIABLE in the file will be replaced with &lt;value&gt;. For example:</p>

<pre>    \=[FOO][some string]
</pre>
<p>will cause any later occurrences of &quot;\=FOO&quot; in the file to be replaced with the text &quot;some string&quot;. Consider using this to collect external URLs for links at the top of a page for easy updating.</p>
<p>A macro can be defined with the command:</p>

<pre>    \==[NAME][NARGS][DEFINITION]
</pre>
<p>where NAME is the name of the macro (again consisting only of alphanumerics or underscore), NARGS is the number of arguments that it takes, and DEFINITION is the definition of the macro.</p>
<p>When the macro is expanded, any occurrence of &quot;\1&quot; in the definition is replaced with the first argument, any occurrence of &quot;\2&quot; with the second argument, and so forth, and then the definition with those substitutions is parsed as thread, as if it were written directly in the source page.</p>
<p>For example:</p>

<pre>    \==[bolddesc] [2] [\desc[\bold[\1]][\2]]
</pre>
<p>defines a macro &quot;\bolddesc&quot; that takes the same arguments as the regular &quot;\desc&quot; command but always wraps the first argument, the heading, in &quot;&lt;strong&gt;&quot;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2011, 2013, 2021-2023 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin, App::DocKnot::Spin::Sitemap, App::DocKnot::Spin::Versions</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
