---
title: "txt2html(1)"
name: "txt2html"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txt2html/"
description: "txt2html – convert plain text file to HTML"
---

<p>txt2html – convert plain text file to HTML</p> <h2>VERSION</h2>
<p>version 3.0</p> <h2>SYNOPSIS</h2>
<p>txt2html --help | --manpage</p><p>txt2html [ --append_file filename ] [ --append_head filename ] [ --body_deco string ] [ --bold_delimiter string ] [ --bullets string ] [ --bullets_ordered string ] [ --caps_tag tag ] { --custom_heading_regexp regexp } [ --debug ] [ --demoronize ] [ --default_link_dict filename ] [ --dict_debug n ] [ --doctype doctype ] [ --eight_bit_clean ] [ --escape_HTML_chars ] [ --explicit_headings ] [ --extract ] [ --hrule_min n ] [ --indent_width n ] [ --indent_par_break ] { --infile filename | --instring string } [ --italic_delimiter string ] { --links_dictionaries filename } [ --link_only ] [ --lower_case_tags ] [ --mailmode ] [ --make_anchors ] [ --make_tables ] [ --min_caps_length n ] [ --outfile filename ] [ --par_indent n ] [ --preformat_trigger_lines n ] [ --endpreformat_trigger_lines n ] [ --preformat_start_marker regexp ] [ --preformat_end_marker regexp ] [ --preformat_whitespace_min n ] [ --prepend_file filename ] [ --preserve_indent ] [ --short_line_length n ] [ --style_url stylesheet_url ] [ --tab_width n ] [ --table_type type=0/1 ] [ --title title ] [ --titlefirst ] [ --underline_delimiter string ] [ --underline_length_tolerance n ] [ --underline_offset_tolerance n ] [ --unhyphenation ] [ --use_mosaic_header ] [ --use_preformat_marker ] [ --xhtml ] [file ...]</p><h2>DESCRIPTION</h2>
<p>txt2html converts plain text files to HTML.</p>
<p>It supports headings, tables, lists, simple character markup, and hyperlinking, and is highly customizable. It recognizes some of the apparent structure of the source document (mostly whitespace and typographic layout), and attempts to mark that structure explicitly using HTML. The purpose for this tool is to provide an easier way of converting existing text documents to HTML format.</p>
<p>One can use txt2html as a filter, outputting the result to STDOUT, or to a given file.</p>
<p>One can define options in a config file as well as on the command-line.</p> <h2>OPTIONS</h2>
<p>Option names can be abbreviated to the shortest unique name for that option. Options can start with &quot;--&quot; or &quot;-&quot;. Boolean options can be negated by preceding them with &quot;no&quot;; options with hash or array values can be added to by giving the option again for each value.</p>
<p>See Getopt::Long for more information.</p>
<p>If the Getopt::ArgvFile module is installed, then groups of options can be read from a file or files designated by the @ character preceding the name. For example:</p>

<pre>    txt2html @poem_options --outfile poem_glory.html  poem_glory.txt
</pre>
<p>See &quot;Options Files&quot; for more information.</p>
<p>Help options:</p>
<dl> 
<dt>--help</dt> 
<dd>Display short help and exit.</dd> 
<dt>--manpage</dt> 
<dd>Display full documentation and exit. This requires perldoc to be installed.</dd>
</dl>
<p>General options:</p>
<dl> 
<dt>--append_file <i>filename</i> | --append <i>filename</i> | --append_body <i>filename</i></dt> 
<dd>If you want something appended by default, put the filename here. The appended text will not be processed at all, so make sure it's plain text or decent HTML. i.e. do not have things like: <br/> Mary Andersen &lt;kitty@example.com&gt; but instead, have: <br/> Mary Andersen &amp;lt;kitty@example.com&amp;gt; <p>(default: nothing)</p> </dd> 
<dt>--append_head <i>filename</i> | -ah <i>filename</i></dt> 
<dd>If you want something appended to the head by default, put the filename here. The appended text will not be processed at all, so make sure it's plain text or decent HTML. i.e. do not have things like: <br/> Mary Andersen &lt;kitty@example.com&gt; but instead, have: <br/> Mary Andersen &amp;lt;kitty@example.com&amp;gt; <p>(default: nothing)</p> </dd> 
<dt>--body_deco <i>string</i></dt> 
<dd>Body decoration string: a string to be added to the BODY tag so that one can set attributes to the BODY (such as class, style, bgcolor etc) For example, &quot;class='withimage'&quot;.</dd> 
<dt>--bold_delimiter <i>string</i></dt> 
<dd>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as bold (that is, to be given a STRONG tag). If this is empty, then no bolding of text will be done. (default: #)</dd> 
<dt>--bullets <i>string</i></dt> 
<dd>This defines what single characters are taken to be &quot;bullet&quot; characters for unordered lists. Note that because this is used as a character class, if you use '-' it must come first. (default:-=o*\267)</dd> 
<dt>--bullets_ordered <i>string</i></dt> 
<dd>This defines what single characters are taken to be &quot;bullet&quot; placeholder characters for ordered lists. Ordered lists are normally marked by a number or letter followed by '.' or ')' or ']' or ':'. If an ordered bullet is used, then it simply indicates that this is an ordered list, without giving explicit numbers. <p>Note that because this is used as a character class, if you use '-' it must come first. (default:nothing)</p> </dd> 
<dt>--caps_tag <i>tag</i> | --capstag <i>tag</i> | -ct <i>tag</i></dt> 
<dd>Tag to put around all-caps lines (default: STRONG) If an empty tag is given, then no tag will be put around all-caps lines.</dd> 
<dt>--custom_heading_regexp <i>regexp</i> | --heading <i>regexp</i> | -H <i>regexp</i></dt> 
<dd>Add a regexp for headings. Header levels are assigned by regexp in order seen When a line matches a custom header regexp, it is tagged as a header. If it's the first time that particular regexp has matched, the next available header level is associated with it and applied to the line. Any later matches of that regexp will use the same header level. Therefore, if you want to match numbered header lines, you could use something like this:  <pre>    -H '^ *\d+\. \w+' -H '^ *\d+\.\d+\. \w+' -H '^ *\d+\.\d+\.\d+\. \w+'
    </pre> <p>Then lines like</p>  <pre>                &quot; 1. Examples &quot;
                &quot; 1.1. Things&quot;
            and &quot; 4.2.5. Cold Fusion&quot;
    </pre> <p>Would be marked as H1, H2, and H3 (assuming they were found in that order, and that no other header styles were encountered). If you prefer that the first one specified always be H1, the second always be H2, the third H3, etc, then use the -EH/--explicit-headings option.</p> <p>This is a multi-valued option.</p> <p>(default: none)</p> </dd> 
<dt>--debug</dt> 
<dd>Enable copious script debugging output (don't bother, this is for the developer)</dd> 
<dt>--default_link_dict <i>filename</i></dt> 
<dd>The name of the default &quot;user&quot; link dictionary. (default: &quot;$ENV{'HOME'}/.txt2html.dict&quot;)</dd> 
<dt>--demoronize</dt> 
<dd>Convert Microsoft-generated character codes that are non-ISO codes into something more reasonable. (default:true)</dd> 
<dt>--dict_debug <i>n</i> | -db <i>n</i></dt> 
<dd>Debug mode for link dictionaries Bitwise-Or what you want to see: <br/> 1: The parsing of the dictionary <br/> 2: The code that will make the links <br/> 4: When each rule matches something <br/> 8: When each tag is created <p>(default: 0)</p> </dd> 
<dt>--doctype <i>doctype</i> | --dt <i>doctype</i></dt> 
<dd>This gets put in the DOCTYPE field at the top of the document, unless it's empty. <p>Default : '-//W3C//DTD HTML 4.01//EN&quot; &quot;http://www.w3.org/TR/html4/strict.dtd'</p> <p>If --xhtml is true, the contents of this is ignored, unless it's empty, in which case no DOCTYPE declaration is output.</p> </dd> 
<dt>--eight_bit_clean | -8</dt> 
<dd>If false, convert Latin-1 characters to HTML entities. If true, this conversion is disabled. (default: false)</dd> 
<dt>--escape_HTML_chars | --escapechars | -ec</dt> 
<dd>turn &amp; &lt; &gt; into &amp;amp; &amp;gt; &amp;lt; (default: true)</dd> 
<dt>--explicit_headings | -EH</dt> 
<dd>Don't try to find any headings except the ones specified in the --custom_heading_regexp option. Also, the custom headings will not be assigned levels in the order they are encountered in the document, but in the order they are specified on the command line. (default: false)</dd> 
<dt>--extract</dt> 
<dd>Extract Mode; don't put HTML headers or footers on the result, just the plain HTML (thus making the result suitable for inserting into another document (or as part of the output of a CGI script). (default: false)</dd> 
<dt>--hrule_min <i>n</i> | --hrule <i>n</i> | -r <i>n</i></dt> 
<dd>Min number of ---s for an HRule. (default: 4)</dd> 
<dt>--indent_width <i>n</i> | --indent <i>n</i> | -iw <i>n</i></dt> 
<dd>Indents this many spaces for each level of a list. (default: 2)</dd> 
<dt>--indent_par_break | -ipb</dt> 
<dd>Treat paragraphs marked solely by indents as breaks with indents. That is, instead of taking a three-space indent as a new paragraph, put in a &lt;BR&gt; and three non-breaking spaces instead. (see also --preserve_indent) (default: false)</dd> 
<dt>--infile <i>filename</i></dt> 
<dd>The name of the input file. This is a cumulative list argument. If you want to process more than one file, just add another --infile <i>file</i> to the list of arguments. Or else just add the filename without the option, after all the options. Note that the special file name of '-' means standard input. <p>(default:-)</p> </dd> 
<dt>--instring <i>string</i></dt> 
<dd>An input string. One can either have input files or input strings, not both. If you want to process more than one string, just add another --instring <i>string</i> to the list of arguments.</dd> 
<dt>--italic_delimiter <i>string</i></dt> 
<dd>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as italic (that is, to be given a EM tag). If this is empty, no italicising of text will be done. (default: *)</dd> 
<dt>--links_dictionaries <i>filename</i> | --link <i>filename</i> | -l <i>filename</i></dt> 
<dd>File to use as a link-dictionary. There can be more than one of these. These are in addition to the System Link Dictionary and the User Link Dictionary.</dd> 
<dt>--link_only | --linkonly | -LO</dt> 
<dd>Do no escaping or marking up at all, except for processing the links dictionary file and applying it. This is useful if you want to use the linking feature on an HTML document. If the HTML is a complete document (includes HTML,HEAD,BODY tags, etc) then you'll probably want to use the --extract option also. (default: false)</dd> 
<dt>--lower_case_tags</dt> 
<dd>Force all the tags to be in lower-case.</dd> 
<dt>--mailmode | -m</dt> 
<dd>Deal with mail headers &amp; quoted text. The mail header paragraph is given the class 'mail_header', and mail-quoted text is given the class 'quote_mail'. (default: false)</dd> 
<dt>--make_anchors | --anchors</dt> 
<dd>Should we try to make anchors in headings? (default: true)</dd> 
<dt>--make_links</dt> 
<dd>Should we try to build links? If this is false, then the links dictionaries are not consulted and only structural text-to-HTML conversion is done. (default: true)</dd> 
<dt>--make_tables | --tables</dt> 
<dd>Should we try to build tables? If true, spots tables and marks them up appropriately. See &quot;Input File Format&quot; for information on how tables should be formatted. <p>This overrides the detection of lists; if something looks like a table, it is taken as a table, and list-checking is not done for that paragraph.</p> <p>(default: false)</p> </dd> 
<dt>--min_caps_length <i>n</i> | --caps <i>n</i> | -c <i>n</i></dt> 
<dd>min sequential CAPS for an all-caps line (default: 3)</dd> 
<dt>--outfile <i>filename</i></dt> 
<dd>The name of the output file. If it is &quot;-&quot; then the output goes to Standard Output. (default: - )</dd> 
<dt>--par_indent <i>n</i></dt> 
<dd>Minimum number of spaces indented in first lines of paragraphs. <br/> Only used when there's no blank line preceding the new paragraph. (default: 2)</dd> 
<dt>--preformat_trigger_lines <i>n</i> | --prebegin <i>n</i> | -pb <i>n</i></dt> 
<dd>How many lines of preformatted-looking text are needed to switch to &lt;PRE&gt; <br/> &lt;= 0 : Preformat entire document <br/> 1 : one line triggers <br/> &gt;= 2 : two lines trigger <p>(default: 2)</p> </dd> 
<dt>--endpreformat_trigger_lines <i>n</i> | --preend <i>n</i> | -pe <i>n</i></dt> 
<dd>How many lines of unpreformatted-looking text are needed to switch from &lt;PRE&gt; <br/> &lt;= 0 : Never preformat within document <br/> 1 : one line triggers <br/> &gt;= 2 : two lines trigger (default: 2) <p>NOTE for --prebegin and --preend: A zero takes precedence. If one is zero, the other is ignored. If both are zero, entire document is preformatted.</p> </dd> 
<dt>--preformat_start_marker <i>regexp</i></dt> 
<dd>What flags the start of a preformatted section if --use_preformat_marker is true. <p>(default: &quot;^(:?(:?&amp;lt;)|&lt;)PRE(:?(:?&amp;gt;)|&gt;)\$&quot;)</p> </dd> 
<dt>--preformat_end_marker <i>regexp</i></dt> 
<dd>What flags the end of a preformatted section if --use_preformat_marker is true. <p>(default: &quot;^(:?(:?&amp;lt;)|&lt;)/PRE(:?(:?&amp;gt;)|&gt;)\$&quot;)</p> </dd> 
<dt>--preformat_whitespace_min <i>n</i> | --prewhite <i>n</i> | -p <i>n</i></dt> 
<dd>Minimum number of consecutive whitespace characters to trigger normal preformatting. NOTE: Tabs are expanded to spaces before this check is made. That means if <b>tab_width</b> is 8 and this is 5, then one tab may be expanded to 8 spaces, which is enough to trigger preformatting. (default: 5)</dd> 
<dt>--prepend_file <i>filename</i> | --prepend_body <i>filename</i> | --pp <i>filename</i></dt> 
<dd>If you want something prepended to the processed body text, put the filename here. The prepended text will not be processed at all, so make sure it's plain text or decent HTML. <p>(default: nothing)</p> </dd> 
<dt>--preserve_indent | -pi</dt> 
<dd>Preserve the first-line indentation of paragraphs marked with indents by replacing the spaces of the first line with non-breaking spaces. (default: false)</dd> 
<dt>--short_line_length <i>n</i> | --shortline <i>n</i> | -s <i>n</i></dt> 
<dd>Lines this short (or shorter) must be intentionally broken and are kept that short. (default: 40)</dd> 
<dt>--style_url <i>stylesheet_url</i></dt> 
<dd>This gives the URL of a stylesheet; a LINK tag will be added to the output.</dd> 
<dt>--tab_width <i>n</i> | --tabwidth <i>n</i> | -tw <i>n</i></dt> 
<dd>How many spaces equal a tab? (default: 8)</dd> 
<dt>--table_type <i>type</i>=0/1</dt> 
<dd> <pre>    --table_type ALIGN=1 --table_type BORDER=0
    </pre> <p>This determines which types of tables will be recognised when &quot;make_tables&quot; is true. The possible types are ALIGN, PGSQL, BORDER and DELIM. (default: all types are true)</p> </dd> 
<dt>--title <i>title</i> | -t <i>title</i></dt> 
<dd>You can specify a title. Otherwise it will use a blank one. (default: nothing)</dd> 
<dt>--titlefirst | -tf</dt> 
<dd>Use the first non-blank line as the title.</dd> 
<dt>--underline_delimiter <i>string</i></dt> 
<dd>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as underlined (that is, to be given a &lt;U&gt; tag). If this is empty, then no underlining of text will be done. This is NOT the same as the following &quot;underline&quot; options, which are about underlining of &quot;header&quot; sections. (default: _)</dd> 
<dt>--underline_length_tolerance <i>n</i> | --ulength <i>n</i> | -ul <i>n</i></dt> 
<dd>How much longer or shorter can header underlines be and still be header underlines? (default: 1)</dd> 
<dt>--underline_offset_tolerance <i>n</i> | --uoffset <i>n</i> | -uo <i>n</i></dt> 
<dd>How far offset can header underlines be and still be header underlines? (default: 1)</dd> 
<dt>--unhyphenation | --unhypnenate | -u</dt> 
<dd>Enables unhyphenation of text. (default: true)</dd> 
<dt>--use_mosaic_header | --mosaic | -mh</dt> 
<dd>Use this option if you want to force the heading styles to match what Mosaic outputs. (Underlined with &quot;***&quot;s is H1, with &quot;===&quot;s is H2, with &quot;+++&quot; is H3, with &quot;---&quot; is H4, with &quot;~~~&quot; is H5 and with &quot;...&quot; is H6) This was the behavior of txt2html up to version 1.10. (default: false)</dd> 
<dt>--use_preformat_marker | --preformat_marker | -pm</dt> 
<dd>Turn on preformatting when encountering &quot;&lt;PRE&gt;&quot; on a line by itself, and turn it off when there's a line containing only &quot;&lt;/PRE&gt;&quot;. When such preformatted text is detected, the PRE tag will be given the class 'quote_explicit'. (default: off)</dd> 
<dt>--xhtml</dt> 
<dd>Try to make the output conform to the XHTML standard, including closing all open tags and marking empty tags correctly. This turns on --lower_case_tags and overrides the --doctype option. Note that if you add a header or a footer file, it is up to you to make it conform; the header/footer isn't touched by this. Likewise, if you make link-dictionary entries that break XHTML, then this won't fix them, except to the degree of putting all tags into lower-case. <p>(default: true)</p> </dd>
</dl> <h2>FILE FORMATS</h2> <h3>Options Files</h3>
<p>Options can be given in files as well as on the command-line by flagging an option file with @<i>filename</i> in the command-line. Also, the files ~/.txt2htmlrc and ./.txt2htmlrc are checked for options.</p>
<p>The format is as follows: Lines starting with # are comments. Lines enclosed in PoD markers are also comments. Blank lines are ignored. The options themselves should be given the way they would be on the command line, that is, the option name (<i>including</i> the --) followed by its value (if any).</p>
<p>For example:</p>

<pre>    # set link dictionaries
    --default_link_dict /home/kat/.TextToHTML.dict
    # set options for poetry
    --titlefirst
    --short_line_length 60
</pre>
<p>See Getopt::ArgvFile for more information.</p> <h3>Link Dictionary</h3>
<p>A link dictionary file contains patterns to match, and what to convert them to. It is called a &quot;link&quot; dictionary because it was intended to be something which defined what a href link was, but it can be used for more than that. However, if you wish to define your own links, it is strongly advised to read up on regular expressions (regexes) because this relies heavily on them.</p>
<p>The file consists of comments (which are lines starting with #) and blank lines, and link entries. Each entry consists of a regular expression, a -&gt; separator (with optional flags), and a link &quot;result&quot;.</p>
<p>In the simplest case, with no flags, the regular expression defines the pattern to look for, and the result says what part of the regular expression is the actual link, and the link which is generated has the href as the link, and the whole matched pattern as the visible part of the link. The first character of the regular expression is taken to be the separator for the regex, so one could either use the traditional / separator, or something else such as | (which can be helpful with URLs which are full of / characters).</p>
<p>So, for example, an ftp URL might be defined as:</p>

<pre>    |ftp:[\w/\.:+\-]+|      -&gt; $&amp;
</pre>
<p>This takes the whole pattern as the href, and the resultant link has the same thing in the href as in the contents of the anchor.</p>
<p>But sometimes the href isn't the whole pattern.</p>

<pre>    /&amp;lt;URL:\s*(\S+?)\s*&amp;gt;/ --&gt; $1
</pre>
<p>With the above regex, a () grouping marks the first subexpression, which is represented as $1 (rather than $&amp; the whole expression). This entry matches a URL which was marked explicitly as a URL with the pattern &lt;URL:foo&gt; (note the &amp;lt; is shown as the entity, not the actual character. This is because by the time the links dictionary is checked, all such things have already been converted to their HTML entity forms) This would give us a link in the form &lt;A HREF=&quot;foo&quot;&gt;&amp;lt;URL:foo&amp;gt;&lt;/A&gt;</p>
<p><b>The h flag</b></p>
<p>However, if we want more control over the way the link is constructed, we can construct it ourself. If one gives the h flag, then the &quot;result&quot; part of the entry is taken not to contain the href part of the link, but the whole link.</p>
<p>For example, the entry:</p>

<pre>    /&amp;lt;URL:\s*(\S+?)\s*&amp;gt;/ -h-&gt; &lt;A HREF=&quot;$1&quot;&gt;$1&lt;/A&gt;
</pre>
<p>will take &lt;URL:foo&gt; and give us &lt;A HREF=&quot;foo&quot;&gt;foo&lt;/A&gt;</p>
<p>However, this is a very powerful mechanism, because it can be used to construct custom tags which aren't links at all. For example, to flag *italicised words* the following entry will surround the words with EM tags.</p>

<pre>    /\B\*([a-z][a-z -]*[a-z])\*\B/ -hi-&gt; &lt;EM&gt;$1&lt;/EM&gt;
</pre>
<p><b>The i flag</b></p>
<p>This turns on ignore case in the pattern matching.</p>
<p><b>The e flag</b></p>
<p>This turns on execute in the pattern substitution. This really only makes sense if h is turned on too. In that case, the &quot;result&quot; part of the entry is taken as perl code to be executed, and the result of that code is what replaces the pattern.</p>
<p><b>The o flag</b></p>
<p>This marks the entry as a once-only link. This will convert the first instance of a matching pattern, and ignore any others further on.</p>
<p>For example, the following pattern will take the first mention of HTML::TextToHTML and convert it to a link to the module's home page.</p>

<pre>    &quot;HTML::TextToHTML&quot;  -io-&gt; http://www.example.com/tools/text_to_html/
</pre> <h3>Input File Format</h3>
<p>For the most part, this module tries to use intuitive conventions for determining the structure of the text input. Unordered lists are marked by bullets; ordered lists are marked by numbers or letters; in either case, an increase in indentation marks a sub-list contained in the outer list.</p>
<p>Headers (apart from custom headers) are distinguished by &quot;underlines&quot; underneath them; headers in all-capitals are distinguished from those in mixed case. All headers, both normal and custom headers, are expected to start at the first line in a &quot;paragraph&quot;.</p>
<p>Tables require a more rigid convention. A table must be marked as a separate paragraph, that is, it must be surrounded by blank lines. Tables come in different types. For a table to be parsed, its --table_type option must be on, and the --make_tables option must be true.</p>
<p><b>ALIGN Table Type</b></p>
<p>Columns must be separated by two or more spaces (this prevents accidental incorrect recognition of a paragraph where interword spaces happen to line up). If there are two or more rows in a paragraph and all rows share the same set of (two or more) columns, the paragraph is assumed to be a table. For example</p>

<pre>    -e  File exists.
    -z  File has zero size.
    -s  File has nonzero size (returns size).
</pre>
<p>becomes</p>

<pre>    &lt;table&gt;
    &lt;tr&gt;&lt;td&gt;-e&lt;/td&gt;&lt;td&gt;File exists.&lt;/td&gt;&lt;/tr&gt;
    &lt;tr&gt;&lt;td&gt;-z&lt;/td&gt;&lt;td&gt;File has zero size.&lt;/td&gt;&lt;/tr&gt;
    &lt;tr&gt;&lt;td&gt;-s&lt;/td&gt;&lt;td&gt;File has nonzero size (returns size).&lt;/td&gt;&lt;/tr&gt;
    &lt;/table&gt;
</pre>
<p>This guesses for each column whether it is intended to be left, centre or right aligned.</p>
<p><b>BORDER Table Type</b></p>
<p>This table type has nice borders around it, and will be rendered with a border, like so:</p>

<pre>    +---------+---------+
    | Column1 | Column2 |
    +---------+---------+
    | val1    | val2    |
    | val3    | val3    |
    +---------+---------+
</pre>
<p>The above becomes</p>

<pre>    &lt;table border=&quot;1&quot;&gt;
    &lt;thead&gt;&lt;tr&gt;&lt;th&gt;Column1&lt;/th&gt;&lt;th&gt;Column2&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;
    &lt;tbody&gt;
    &lt;tr&gt;&lt;td&gt;val1&lt;/td&gt;&lt;td&gt;val2&lt;/td&gt;&lt;/tr&gt;
    &lt;tr&gt;&lt;td&gt;val3&lt;/td&gt;&lt;td&gt;val3&lt;/td&gt;&lt;/tr&gt;
    &lt;/tbody&gt;
    &lt;/table&gt;
</pre>
<p>It can also have an optional caption at the start.</p>

<pre>         My Caption
    +---------+---------+
    | Column1 | Column2 |
    +---------+---------+
    | val1    | val2    |
    | val3    | val3    |
    +---------+---------+
</pre>
<p><b>PGSQL Table Type</b></p>
<p>This format of table is what one gets from the output of a Postgresql query.</p>

<pre>     Column1 | Column2
    ---------+---------
     val1    | val2
     val3    | val3
    (2 rows)
</pre>
<p>This can also have an optional caption at the start. This table is also rendered with a border and table-headers like the BORDER type.</p>
<p><b>DELIM Table Type</b></p>
<p>This table type is delimited by non-alphanumeric characters, and has to have at least two rows and two columns before it's recognised as a table.</p>
<p>This one is delimited by the '| character:</p>

<pre>    | val1  | val2  |
    | val3  | val3  |
</pre>
<p>But one can use almost any suitable character such as : # $ % + and so on. This is clever enough to figure out what you are using as the delimiter if you have your data set up like a table. Note that the line has to both begin and end with the delimiter, as well as using it to separate values.</p>
<p>This can also have an optional caption at the start.</p> <h2>EXAMPLES</h2>
<p><b>Convert one file to HTML</b></p>

<pre>    txt2html --infile thing.txt --outfile thing.html
</pre>
<p>This will create a HTML file called &quot;thing.html&quot; from the plain text file &quot;thing.txt&quot;.</p> <h2>BUGS</h2>
<p>Tell me about them.</p> <h2>PREREQUISITES</h2>
<pre>    Pod::Usage
    HTML::TextToHTML
    Getopt::Long
    Getopt::ArgvFile
    File::Basename
    YAML::Syck
    perldoc
</pre> <h2>SCRIPT CATEGORIES</h2>
<p>Web</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>txt2html looks in the HOME directory for config files.</dd>
</dl> <h2>FILES</h2>
<p>These files are only read if the Getopt::ArgvFile module is available on the system.</p>
<dl> 
<dt>&quot;~/.txt2htmlrc&quot;</dt> 
<dd>User configuration file.</dd> 
<dt>&quot;.txt2htmlrc&quot;</dt> 
<dd>Configuration file in the current working directory; overrides options in &quot;~/.txt2htmlrc&quot; and is overridden by command-line options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b>htmltoc</b>(1) HTML::TextToHTML Getopt::Long Getopt::ArgvFile</p> <h2>AUTHOR</h2>
<pre>    Kathryn Andersen (RUBYKAT)
    perlkat AT katspace dot com
    http//www.katspace.com/
</pre>
<p>based on txt2html by Seth Golub</p>
<p>Current homepage is https://github.com/resurrecting-open-source-projects/txt2html</p> <h2>COPYRIGHT</h2>
<p>Original txt2html script Copyright (c) 1994-2000 Seth Golub seth AT aigeek.com</p>
<p>Copyright (c) 2002-2005 Kathryn Andersen</p>
<p>Copyright (c) 2018-2019 Joao Eriberto Mota Filho</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
