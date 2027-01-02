---
title: "HTML::TextToHTML(3)"
name: "html-texttohtml"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-texttohtml/"
description: "HTML::TextToHTML – convert plain text file to HTML."
---

<p>HTML::TextToHTML – convert plain text file to HTML.</p> <h2>VERSION</h2>
<p>version 3.0</p> <h2>SYNOPSIS</h2>
<pre><code>  From the command line:
    txt2html I&lt;arguments&gt;
  From Scripts:
    use HTML::TextToHTML;
 
    # create a new object
    my $conv = new HTML::TextToHTML();
    # convert a file
    $conv-&gt;txt2html(infile=&gt;[$text_file],
                     outfile=&gt;$html_file,
                     title=&gt;"Wonderful Things",
                     mail=&gt;1,
      ]);
    # reset arguments
    $conv-&gt;args(infile=&gt;[], mail=&gt;0);
    # convert a string
    $newstring = $conv-&gt;process_chunk($mystring)</code></pre><h2>DESCRIPTION</h2>
<p>HTML::TextToHTML converts plain text files to HTML. The txt2html script uses this module to do the same from the command-line.</p>
<p>It supports headings, tables, lists, simple character markup, and hyperlinking, and is highly customizable. It recognizes some of the apparent structure of the source document (mostly whitespace and typographic layout), and attempts to mark that structure explicitly using HTML. The purpose for this tool is to provide an easier way of converting existing text documents to HTML format, giving something nicer than just whapping the text into a big PRE block.</p> <h3>History</h3>
<p>The original txt2html script was written by Seth Golub (see http://www.aigeek.com/txt2html/), and converted to a perl module by Kathryn Andersen (see http://www.katspace.com/tools/text_to_html/) and made into a sourceforge project by Sun Tong (see http://sourceforge.net/projects/txt2html/). Earlier versions of the HTML::TextToHTML module called the included script texthyper so as not to clash with the original txt2html script, but now the projects have all been merged. UPDATING: currently, the project is available on GitHub at https://github.com/resurrecting-open-source-projects/txt2html</p> <h2>OPTIONS</h2>
<p>All arguments can be set when the object is created, and further options can be set when calling the actual txt2html method. Arguments to methods can take a hash of arguments.</p>
<p>Note that all option-names must match exactly -- no abbreviations are allowed. The argument-keys are expected to have values matching those required for that argument -- whether that be a boolean, a string, a reference to an array or a reference to a hash. These will replace any value for that argument that might have been there before.</p>
<dl> 
<dt>append_file</dt> 
<dd> <pre>    append_file=&gt;I&lt;filename&gt;
    </pre> <p>If you want something appended by default, put the filename here. The appended text will not be processed at all, so make sure it's plain text or correct HTML. i.e. do not have things like: <br/> Mary Andersen &lt;kitty@example.com&gt; but instead, have: <br/> Mary Andersen &amp;lt;kitty@example.com&amp;gt;</p> <p>(default: nothing)</p> </dd> 
<dt>append_head</dt> 
<dd> <pre>    append_head=&gt;I&lt;filename&gt;
    </pre> <p>If you want something appended to the head by default, put the filename here. The appended text will not be processed at all, so make sure it's plain text or correct HTML. i.e. do not have things like: <br/> Mary Andersen &lt;kitty@example.com&gt; but instead, have: <br/> Mary Andersen &amp;lt;kitty@example.com&amp;gt;</p> <p>(default: nothing)</p> </dd> 
<dt>body_deco</dt> 
<dd> <pre>    body_deco=&gt;I&lt;string&gt;
    </pre> <p>Body decoration string: a string to be added to the BODY tag so that one can set attributes to the BODY (such as class, style, bgcolor etc) For example, &quot;class='withimage'&quot;.</p> </dd> 
<dt>bold_delimiter</dt> 
<dd> <pre>    bold_delimiter=&gt;I&lt;string&gt;
    </pre> <p>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as bold (that is, to be given a STRONG tag). If this is empty, then no bolding of text will be done. (default: #)</p> </dd> 
<dt>bullets</dt> 
<dd> <pre>    bullets=&gt;I&lt;string&gt;
    </pre> <p>This defines what single characters are taken to be &quot;bullet&quot; characters for unordered lists. Note that because this is used as a character class, if you use '-' it must come first. (default:-=o*\267)</p> </dd> 
<dt>bullets_ordered</dt> 
<dd> <pre>    bullets_ordered=&gt;I&lt;string&gt;
    </pre> <p>This defines what single characters are taken to be &quot;bullet&quot; placeholder characters for ordered lists. Ordered lists are normally marked by a number or letter followed by '.' or ')' or ']' or ':'. If an ordered bullet is used, then it simply indicates that this is an ordered list, without giving explicit numbers.</p> <p>Note that because this is used as a character class, if you use '-' it must come first. (default:nothing)</p> </dd> 
<dt>caps_tag</dt> 
<dd> <pre>    caps_tag=&gt;I&lt;tag&gt;
    </pre> <p>Tag to put around all-caps lines (default: STRONG) If an empty tag is given, then no tag will be put around all-caps lines.</p> </dd> 
<dt>custom_heading_regexp</dt> 
<dd> <pre>    custom_heading_regexp=&gt;\@custom_headings
    </pre> <p>Add patterns for headings. Header levels are assigned by regexp in the order seen in the input text. When a line matches a custom header regexp, it is tagged as a header. If it's the first time that particular regexp has matched, the next available header level is associated with it and applied to the line. Any later matches of that regexp will use the same header level. Therefore, if you want to match numbered header lines, you could use something like this:</p>  <pre>    my @custom_headings = ('^ *\d+\. \w+',
                           '^ *\d+\.\d+\. \w+',
                           '^ *\d+\.\d+\.\d+\. \w+');
    ...
        custom_heading_regexp=&gt;\@custom_headings,
    ...
    </pre> <p>Then lines like</p>  <pre>                &quot; 1. Examples &quot;
                &quot; 1.1. Things&quot;
            and &quot; 4.2.5. Cold Fusion&quot;
    </pre> <p>Would be marked as H1, H2, and H3 (assuming they were found in that order, and that no other header styles were encountered). If you prefer that the first one specified always be H1, the second always be H2, the third H3, etc, then use the &quot;explicit_headings&quot; option.</p> <p>This expects a reference to an array of strings.</p> <p>(default: none)</p> </dd> 
<dt>default_link_dict</dt> 
<dd> <pre>    default_link_dict=&gt;I&lt;filename&gt;
    </pre> <p>The name of the default &quot;user&quot; link dictionary. (default: &quot;$ENV{'HOME'}/.txt2html.dict&quot; -- this is the same as for the txt2html script. If there is no $ENV{HOME} then it is just '.txt2html.dict')</p> </dd> 
<dt>demoronize</dt> 
<dd> <pre>    demoronize=&gt;1
    </pre> <p>Convert Microsoft-generated character codes that are non-ISO codes into something more reasonable. (default:true)</p> </dd> 
<dt>doctype</dt> 
<dd> <pre>    doctype=&gt;I&lt;doctype&gt;
    </pre> <p>This gets put in the DOCTYPE field at the top of the document, unless it's empty.</p> <p>Default : '-//W3C//DTD HTML 4.01//EN&quot; &quot;http://www.w3.org/TR/html4/strict.dtd'</p> <p>If <b>xhtml</b> is true, the contents of this is ignored, unless it's empty, in which case no DOCTYPE declaration is output.</p> </dd> 
<dt>eight_bit_clean</dt> 
<dd> <pre>    eight_bit_clean=&gt;1
    </pre> <p>If false, convert Latin-1 characters to HTML entities. If true, this conversion is disabled; also &quot;demoronize&quot; is set to false, since this also changes 8-bit characters. (default: false)</p> </dd> 
<dt>escape_HTML_chars</dt> 
<dd> <pre>    escape_HTML_chars=&gt;1
    </pre> <p>turn &amp; &lt; &gt; into &amp;amp; &amp;gt; &amp;lt; (default: true)</p> </dd> 
<dt>explicit_headings</dt> 
<dd> <pre>    explicit_headings=&gt;1
    </pre> <p>Don't try to find any headings except the ones specified in the --custom_heading_regexp option. Also, the custom headings will not be assigned levels in the order they are encountered in the document, but in the order they are specified on the custom_heading_regexp option. (default: false)</p> </dd> 
<dt>extract</dt> 
<dd> <pre>    extract=&gt;1
    </pre> <p>Extract Mode; don't put HTML headers or footers on the result, just the plain HTML (thus making the result suitable for inserting into another document (or as part of the output of a CGI script). (default: false)</p> </dd> 
<dt>hrule_min</dt> 
<dd> <pre>    hrule_min=&gt;I&lt;n&gt;
    </pre> <p>Min number of ---s for an HRule. (default: 4)</p> </dd> 
<dt>indent_width</dt> 
<dd> <pre>    indent_width=&gt;I&lt;n&gt;
    </pre> <p>Indents this many spaces for each level of a list. (default: 2)</p> </dd> 
<dt>indent_par_break</dt> 
<dd> <pre>    indent_par_break=&gt;1
    </pre> <p>Treat paragraphs marked solely by indents as breaks with indents. That is, instead of taking a three-space indent as a new paragraph, put in a &lt;BR&gt; and three non-breaking spaces instead. (see also --preserve_indent) (default: false)</p> </dd> 
<dt>infile</dt> 
<dd> <pre>    infile=&gt;\@my_files
    infile=&gt;['chapter1.txt', 'chapter2.txt']
    </pre> <p>The name of the input file(s). This expects a reference to an array of filenames.</p> <p>The special filename '-' designates STDIN.</p> <p>See also &quot;inhandle&quot; and &quot;instring&quot;.</p> <p>(default:-)</p> </dd> 
<dt>inhandle</dt> 
<dd> <pre>    inhandle=&gt;\@my_handles
    inhandle=&gt;[\*MYINHANDLE, \*STDIN]
    </pre> <p>An array of input filehandles; use this instead of &quot;infile&quot; or &quot;instring&quot; to use a filehandle or filehandles as input.</p> </dd> 
<dt>instring</dt> 
<dd> <pre>    instring=&gt;\@my_strings
    instring=&gt;[$string1, $string2]
    </pre> <p>An array of input strings; use this instead of &quot;infile&quot; or &quot;inhandle&quot; to use a string or strings as input.</p> </dd> 
<dt>italic_delimiter</dt> 
<dd> <pre>    italic_delimiter=&gt;I&lt;string&gt;
    </pre> <p>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as italic (that is, to be given a EM tag). If this is empty, no italicising of text will be done. (default: *)</p> </dd> 
<dt>underline_delimiter</dt> 
<dd> <pre>    underline_delimiter=&gt;I&lt;string&gt;
    </pre> <p>This defines what character (or string) is taken to be the delimiter of text which is to be interpreted as underlined (that is, to be given a U tag). If this is empty, no underlining of text will be done. (default: _)</p> </dd> 
<dt>links_dictionaries</dt> 
<dd> <pre>    links_dictionaries=&gt;\@my_link_dicts
    links_dictionaries=&gt;['url_links.dict', 'format_links.dict']
    </pre> <p>File(s) to use as a link-dictionary. There can be more than one of these. These are in addition to the Global Link Dictionary and the User Link Dictionary. This expects a reference to an array of filenames.</p> </dd> 
<dt>link_only</dt> 
<dd> <pre>    link_only=&gt;1
    </pre> <p>Do no escaping or marking up at all, except for processing the links dictionary file and applying it. This is useful if you want to use the linking feature on an HTML document. If the HTML is a complete document (includes HTML,HEAD,BODY tags, etc) then you'll probably want to use the --extract option also. (default: false)</p> </dd> 
<dt>lower_case_tags</dt> 
<dd> <pre>     lower_case_tags=&gt;1
    </pre> <p>Force all tags to be in lower-case.</p> </dd> 
<dt>mailmode</dt> 
<dd> <pre>    mailmode=&gt;1
    </pre> <p>Deal with mail headers &amp; quoted text. The mail header paragraph is given the class 'mail_header', and mail-quoted text is given the class 'quote_mail'. (default: false)</p> </dd> 
<dt>make_anchors</dt> 
<dd> <pre>    make_anchors=&gt;0
    </pre> <p>Should we try to make anchors in headings? (default: true)</p> </dd> 
<dt>make_links</dt> 
<dd> <pre>    make_links=&gt;0
    </pre> <p>Should we try to build links? If this is false, then the links dictionaries are not consulted and only structural text-to-HTML conversion is done. (default: true)</p> </dd> 
<dt>make_tables</dt> 
<dd> <pre>    make_tables=&gt;1
    </pre> <p>Should we try to build tables? If true, spots tables and marks them up appropriately. See &quot;Input File Format&quot; for information on how tables should be formatted.</p> <p>This overrides the detection of lists; if something looks like a table, it is taken as a table, and list-checking is not done for that paragraph.</p> <p>(default: false)</p> </dd> 
<dt>min_caps_length</dt> 
<dd> <pre>    min_caps_length=&gt;I&lt;n&gt;
    </pre> <p>min sequential CAPS for an all-caps line (default: 3)</p> </dd> 
<dt>outfile</dt> 
<dd> <pre>    outfile=&gt;I&lt;filename&gt;
    </pre> <p>The name of the output file. If it is &quot;-&quot; then the output goes to Standard Output. (default: - )</p> </dd> 
<dt>outhandle</dt> 
<dd>The output filehandle; if this is given then the output goes to this filehandle instead of to the file given in &quot;outfile&quot;.</dd> 
<dt>par_indent</dt> 
<dd> <pre>    par_indent=&gt;I&lt;n&gt;
    </pre> <p>Minimum number of spaces indented in first lines of paragraphs. <br/> Only used when there's no blank line preceding the new paragraph. (default: 2)</p> </dd> 
<dt>preformat_trigger_lines</dt> 
<dd> <pre>    preformat_trigger_lines=&gt;I&lt;n&gt;
    </pre> <p>How many lines of preformatted-looking text are needed to switch to &lt;PRE&gt; <br/> &lt;= 0 : Preformat entire document <br/> 1 : one line triggers <br/> &gt;= 2 : two lines trigger</p> <p>(default: 2)</p> </dd> 
<dt>endpreformat_trigger_lines</dt> 
<dd> <pre>    endpreformat_trigger_lines=&gt;I&lt;n&gt;
    </pre> <p>How many lines of unpreformatted-looking text are needed to switch from &lt;PRE&gt; <br/> &lt;= 0 : Never preformat within document <br/> 1 : one line triggers <br/> &gt;= 2 : two lines trigger (default: 2)</p> <p>NOTE for preformat_trigger_lines and endpreformat_trigger_lines: A zero takes precedence. If one is zero, the other is ignored. If both are zero, entire document is preformatted.</p> </dd> 
<dt>preformat_start_marker</dt> 
<dd> <pre>    preformat_start_marker=&gt;I&lt;regexp&gt;
    </pre> <p>What flags the start of a preformatted section if --use_preformat_marker is true.</p> <p>(default: &quot;^(:?(:?&amp;lt;)|&lt;)PRE(:?(:?&amp;gt;)|&gt;)\$&quot;)</p> </dd> 
<dt>preformat_end_marker</dt> 
<dd> <pre>    preformat_end_marker=&gt;I&lt;regexp&gt;
    </pre> <p>What flags the end of a preformatted section if --use_preformat_marker is true.</p> <p>(default: &quot;^(:?(:?&amp;lt;)|&lt;)/PRE(:?(:?&amp;gt;)|&gt;)\$&quot;)</p> </dd> 
<dt>preformat_whitespace_min</dt> 
<dd> <pre>    preformat_whitespace_min=&gt;I&lt;n&gt;
    </pre> <p>Minimum number of consecutive whitespace characters to trigger normal preformatting. NOTE: Tabs are expanded to spaces before this check is made. That means if <b>tab_width</b> is 8 and this is 5, then one tab may be expanded to 8 spaces, which is enough to trigger preformatting. (default: 5)</p> </dd> 
<dt>prepend_file</dt> 
<dd> <pre>    prepend_file=&gt;I&lt;filename&gt;
    </pre> <p>If you want something prepended to the processed body text, put the filename here. The prepended text will not be processed at all, so make sure it's plain text or correct HTML.</p> <p>(default: nothing)</p> </dd> 
<dt>preserve_indent</dt> 
<dd> <pre>    preserve_indent=&gt;1
    </pre> <p>Preserve the first-line indentation of paragraphs marked with indents by replacing the spaces of the first line with non-breaking spaces. (default: false)</p> </dd> 
<dt>short_line_length</dt> 
<dd> <pre>    short_line_length=&gt;I&lt;n&gt;
    </pre> <p>Lines this short (or shorter) must be intentionally broken and are kept that short. (default: 40)</p> </dd> 
<dt>style_url</dt> 
<dd> <pre>    style_url=&gt;I&lt;url&gt;
    </pre> <p>This gives the URL of a stylesheet; a LINK tag will be added to the output.</p> </dd> 
<dt>tab_width</dt> 
<dd> <pre>    tab_width=&gt;I&lt;n&gt;
    </pre> <p>How many spaces equal a tab? (default: 8)</p> </dd> 
<dt>table_type</dt> 
<dd> <pre>    table_type=&gt;{ ALIGN=&gt;0, PGSQL=&gt;0, BORDER=&gt;1, DELIM=&gt;0 }
    </pre> <p>This determines which types of tables will be recognised when &quot;make_tables&quot; is true. The possible types are ALIGN, PGSQL, BORDER and DELIM. (default: all types are true)</p> </dd> 
<dt>title</dt> 
<dd> <pre>    title=&gt;I&lt;title&gt;
    </pre> <p>You can specify a title. Otherwise it will use a blank one. (default: nothing)</p> </dd> 
<dt>titlefirst</dt> 
<dd> <pre>    titlefirst=&gt;1
    </pre> <p>Use the first non-blank line as the title. (See also &quot;title&quot;)</p> </dd> 
<dt>underline_length_tolerance</dt> 
<dd> <pre>    underline_length_tolerance=&gt;I&lt;n&gt;
    </pre> <p>How much longer or shorter can underlines be and still be underlines? (default: 1)</p> </dd> 
<dt>underline_offset_tolerance</dt> 
<dd> <pre>    underline_offset_tolerance=&gt;I&lt;n&gt;
    </pre> <p>How far offset can underlines be and still be underlines? (default: 1)</p> </dd> 
<dt>unhyphenation</dt> 
<dd> <pre>    unhyphenation=&gt;0
    </pre> <p>Enables unhyphenation of text. (default: true)</p> </dd> 
<dt>use_mosaic_header</dt> 
<dd> <pre>    use_mosaic_header=&gt;1
    </pre> <p>Use this option if you want to force the heading styles to match what Mosaic outputs. (Underlined with &quot;***&quot;s is H1, with &quot;===&quot;s is H2, with &quot;+++&quot; is H3, with &quot;---&quot; is H4, with &quot;~~~&quot; is H5 and with &quot;...&quot; is H6) This was the behavior of txt2html up to version 1.10. (default: false)</p> </dd> 
<dt>use_preformat_marker</dt> 
<dd> <pre>    use_preformat_marker=&gt;1
    </pre> <p>Turn on preformatting when encountering &quot;&lt;PRE&gt;&quot; on a line by itself, and turn it off when there's a line containing only &quot;&lt;/PRE&gt;&quot;. When such preformatted text is detected, the PRE tag will be given the class 'quote_explicit'. (default: off)</p> </dd> 
<dt>xhtml</dt> 
<dd> <pre>    xhtml=&gt;1
    </pre> <p>Try to make the output conform to the XHTML standard, including closing all open tags and marking empty tags correctly. This turns on --lower_case_tags and overrides the --doctype option. Note that if you add a header or a footer file, it is up to you to make it conform; the header/footer isn't touched by this. Likewise, if you make link-dictionary entries that break XHTML, then this won't fix them, except to the degree of putting all tags into lower-case.</p> <p>(default: true)</p> </dd>
</dl> <h2>DEBUGGING</h2>
<p>There are global variables for setting types and levels of debugging. These should only be used by developers.</p>
<dl> 
<dt>$HTML::TextToHTML::Debug</dt> 
<dd>$HTML::TextToHTML::Debug = 1; <p>Enable copious debugging output. (default: false)</p> </dd> 
<dt>$HTML::TextToHTML::DictDebug</dt> 
<dd> <pre>    $HTML::TextToHTML::DictDebug = I&lt;n&gt;;
    </pre> <p>Debug mode for link dictionaries. Bitwise-Or what you want to see:</p>  <pre>          1: The parsing of the dictionary
          2: The code that will make the links
          4: When each rule matches something
          8: When each tag is created
    </pre> <p>(default: 0)</p> </dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>    $conv = new HTML::TextToHTML()
    $conv = new HTML::TextToHTML(titlefirst=&gt;1,
        ...
    );
</pre>
<p>Create a new object with new. If arguments are given, these arguments will be used in invocations of other methods.</p>
<p>See &quot;OPTIONS&quot; for the possible values of the arguments.</p> <h3>args</h3>
<pre>    $conv-&gt;args(short_line_length=&gt;60,
        titlefirst=&gt;1,
        ....
    );
</pre>
<p>Updates the current arguments/options of the HTML::TextToHTML object. Takes hash of arguments, which will be used in invocations of other methods. See &quot;OPTIONS&quot; for the possible values of the arguments.</p> <h3>process_chunk</h3>
<p>$newstring = $conv-&gt;process_chunk($mystring);</p>
<p>Convert a string to a HTML fragment. This assumes that this string is at the least, a single paragraph, but it can contain more than that. This returns the processed string. If you want to pass arguments to alter the behaviour of this conversion, you need to do that earlier, either when you create the object, or with the &quot;args&quot; method.</p>

<pre>    $newstring = $conv-&gt;process_chunk($mystring,
                            close_tags=&gt;0);
</pre>
<p>If there are open tags (such as lists) in the input string, process_chunk will automatically close them, unless you specify not to, with the close_tags option.</p>

<pre>    $newstring = $conv-&gt;process_chunk($mystring,
                            is_fragment=&gt;1);
</pre>
<p>If you want this string to be treated as a fragment, and not assumed to be a paragraph, set is_fragment to true. If there is more than one paragraph in the string (ie it contains blank lines) then this option will be ignored.</p> <h3>process_para</h3>
<p>$newstring = $conv-&gt;process_para($mystring);</p>
<p>Convert a string to a HTML fragment. This assumes that this string is at the most a single paragraph, with no blank lines in it. If you don't know whether your string will contain blank lines or not, use the &quot;process_chunk&quot; method instead.</p>
<p>This returns the processed string. If you want to pass arguments to alter the behaviour of this conversion, you need to do that earlier, either when you create the object, or with the &quot;args&quot; method.</p>

<pre>    $newstring = $conv-&gt;process_para($mystring,
                            close_tags=&gt;0);
</pre>
<p>If there are open tags (such as lists) in the input string, process_para will automatically close them, unless you specify not to, with the close_tags option.</p>

<pre>    $newstring = $conv-&gt;process_para($mystring,
                            is_fragment=&gt;1);
</pre>
<p>If you want this string to be treated as a fragment, and not assumed to be a paragraph, set is_fragment to true.</p> <h3>txt2html</h3>
<pre>    $conv-&gt;txt2html(%args);
</pre>
<p>Convert a text file to HTML. Takes a hash of arguments. See &quot;OPTIONS&quot; for the possible values of the arguments. Arguments which have already been set with <b>new</b> or <b>args</b> will remain as they are, unless they are overridden.</p> <h2>PRIVATE METHODS</h2>
<p>These are methods used internally, only of interest to developers.</p> <h3>init_our_data</h3>
<p>$self-&gt;<b>init_our_data()</b>;</p>
<p>Initializes the internal object data.</p> <h3>deal_with_options</h3>
<p>$self-&gt;<b>deal_with_options()</b>;</p>
<p>do extra processing related to particular options</p> <h3>escape</h3>
<p>$newtext = escape($text);</p>
<p>Escape &amp; &lt; and &gt;</p> <h3>demoronize_char</h3>
<p>$newtext = demoronize_char($text);</p>
<p>Convert Microsoft character entities into characters.</p>
<p>Added by Alan Jackson, alan at ajackson dot org, and based on the demoronize script by John Walker, http://www.fourmilab.ch/</p> <h3>demoronize_code</h3>
<p>$newtext = demoronize_code($text);</p>
<p>convert Microsoft character entities into HTML code</p> <h3>get_tag</h3>
<p>$tag = $self-&gt;get_tag($in_tag);</p>
<p>$tag = $self-&gt;get_tag($in_tag, 	tag_type=&gt;TAG_START, inside_tag=&gt;'');</p>
<p>output the tag wanted (add the &lt;&gt; and the / if necessary) - output in lower or upper case - do tag-related processing options: <br/> tag_type=&gt;TAG_START | tag_type=&gt;TAG_END | tag_type=&gt;TAG_EMPTY <br/> (default start) <br/> inside_tag=&gt;string (default empty)</p> <h3>close_tag</h3>
<p>$tag = $self-&gt;close_tag($in_tag);</p>
<p>close the open tag</p> <h3>hrule</h3>
<pre>   $self-&gt;hrule(para_lines_ref=&gt;$para_lines,
             para_action_ref=&gt;$para_action,
             ind=&gt;0);
</pre>
<p>Deal with horizontal rules.</p> <h3>shortline</h3>
<pre>    $self-&gt;shortline(line_ref=&gt;$line_ref,
                     line_action_ref=&gt;$line_action_ref,
                     prev_ref=&gt;$prev_ref,
                     prev_action_ref=&gt;$prev_action_ref,
                     prev_line_len=&gt;$prev_line_len);
</pre>
<p>Deal with short lines.</p> <h3>is_mailheader</h3>
<pre>    if ($self-&gt;is_mailheader(rows_ref=&gt;$rows_ref))
    {
        ...
    }
</pre>
<p>Is this a mailheader line?</p> <h3>mailheader</h3>
<pre>    $self-&gt;mailheader(rows_ref=&gt;$rows_ref);
</pre>
<p>Deal with a mailheader.</p> <h3>mailquote</h3>
<pre>    $self-&gt;mailquote(line_ref=&gt;$line_ref,
                     line_action_ref=&gt;$line_action_ref,
                     prev_ref=&gt;$prev_ref,
                     prev_action_ref=&gt;$prev_action_ref,
                     next_ref=&gt;$next_ref);
</pre>
<p>Deal with quoted mail.</p> <h3>subtract_modes</h3>
<pre>    $newvector = subtract_modes($vector, $mask);
</pre>
<p>Subtracts modes listed in $mask from $vector.</p> <h3>paragraph</h3>
<pre>    $self-&gt;paragraph(line_ref=&gt;$line_ref,
                     line_action_ref=&gt;$line_action_ref,
                     prev_ref=&gt;$prev_ref,
                     prev_action_ref=&gt;$prev_action_ref,
                     line_indent=&gt;$line_indent,
                     prev_indent=&gt;$prev_indent,
                     is_fragment=&gt;$is_fragment,
                     ind=&gt;$ind);
</pre>
<p>Detect paragraph indentation.</p> <h3>listprefix</h3>
<pre>    ($prefix, $number, $rawprefix, $term) = $self-&gt;listprefix($line);
</pre>
<p>Detect and parse a list item.</p> <h3>startlist</h3>
<pre>    $self-&gt;startlist(prefix=&gt;$prefix,
                     number=&gt;0,
                     rawprefix=&gt;$rawprefix,
                     term=&gt;$term,
                     para_lines_ref=&gt;$para_lines_ref,
                     para_action_ref=&gt;$para_action_ref,
                     ind=&gt;0,
                     prev_ref=&gt;$prev_ref,
                     total_prefix=&gt;$total_prefix);
</pre>
<p>Start a list.</p> <h3>endlist</h3>
<pre>    $self-&gt;endlist(num_lists=&gt;0,
        prev_ref=&gt;$prev_ref,
        line_action_ref=&gt;$line_action_ref);
</pre>
<p>End N lists</p> <h3>continuelist</h3>
<pre>    $self-&gt;continuelist(para_lines_ref=&gt;$para_lines_ref,
                        para_action_ref=&gt;$para_action_ref,
                        ind=&gt;0,
                        term=&gt;$term);
</pre>
<p>Continue a list.</p> <h3>liststuff</h3>
<pre>    $self-&gt;liststuff(para_lines_ref=&gt;$para_lines_ref,
                     para_action_ref=&gt;$para_action_ref,
                     para_line_indent_ref=&gt;$para_line_indent_ref,
                     ind=&gt;0,
                     prev_ref=&gt;$prev_ref);
</pre>
<p>Process a list (higher-level method).</p> <h3>get_table_type</h3>
<pre>    $table_type = $self-&gt;get_table_type(rows_ref=&gt;$rows_ref,
                                        para_len=&gt;0);
</pre>
<p>Figure out the table type of this table, if any</p> <h3>is_aligned_table</h3>
<pre>    if ($self-&gt;is_aligned_table(rows_ref=&gt;$rows_ref, para_len=&gt;0))
    {
        ...
    }
</pre>
<p>Check if the given paragraph-array is an aligned table</p> <h3>is_pgsql_table</h3>
<pre>    if ($self-&gt;is_pgsql_table(rows_ref=&gt;$rows_ref, para_len=&gt;0))
    {
        ...
    }
</pre>
<p>Check if the given paragraph-array is a Postgresql table (the ascii format produced by Postgresql)</p>
<p>A PGSQL table can start with an optional table-caption,</p>

<pre>    then it has a row of column headings separated by |
    then it has a row of ------+-----
    then it has one or more rows of column values separated by |
    then it has a row-count (N rows)
</pre> <h3>is_border_table</h3>
<pre>    if ($self-&gt;is_border_table(rows_ref=&gt;$rows_ref, para_len=&gt;0))
    {
        ...
    }
</pre>
<p>Check if the given paragraph-array is a Border table.</p>
<p>A BORDER table can start with an optional table-caption,</p>

<pre>    then it has a row of +------+-----+
    then it has a row of column headings separated by |
    then it has a row of +------+-----+
    then it has one or more rows of column values separated by |
    then it has a row of +------+-----+
</pre> <h3>is_delim_table</h3>
<pre>    if ($self-&gt;is_delim_table(rows_ref=&gt;$rows_ref, para_len=&gt;0))
    {
        ...
    }
</pre>
<p>Check if the given paragraph-array is a Delimited table.</p>
<p>A DELIM table can start with an optional table-caption, then it has at least two rows which start and end and are punctuated by a non-alphanumeric delimiter.</p>

<pre>    | val1 | val2 |
    | val3 | val4 |
</pre> <h3>tablestuff</h3>
<pre>    $self-&gt;tablestuff(table_type=&gt;0,
                      rows_ref=&gt;$rows_ref,
                      para_len=&gt;0);
</pre>
<p>Process a table.</p> <h3>make_aligned_table</h3>
<pre>    $self-&gt;make_aligned_table(rows_ref=&gt;$rows_ref,
                              para_len=&gt;0);
</pre>
<p>Make an Aligned table.</p> <h3>make_pgsql_table</h3>
<pre>    $self-&gt;make_pgsql_table(rows_ref=&gt;$rows_ref,
                              para_len=&gt;0);
</pre>
<p>Make a PGSQL table.</p> <h3>make_border_table</h3>
<pre>    $self-&gt;make_border_table(rows_ref=&gt;$rows_ref,
                             para_len=&gt;0);
</pre>
<p>Make a BORDER table.</p> <h3>make_delim_table</h3>
<pre>    $self-&gt;make_delim_table(rows_ref=&gt;$rows_ref,
                            para_len=&gt;0);
</pre>
<p>Make a Delimited table.</p> <h3>is_preformatted</h3>
<pre>    if ($self-&gt;is_preformatted($line))
    {
        ...
    }
</pre>
<p>Returns true if the passed string is considered to be preformatted.</p> <h3>split_end_explicit_preformat</h3>
<pre>    $front = $self-&gt;split_end_explicit_preformat(para_ref=&gt;$para_ref);
</pre>
<p>Modifies the given string, and returns the front preformatted part.</p> <h3>endpreformat</h3>
<pre>    $self-&gt;endpreformat(para_lines_ref=&gt;$para_lines_ref,
                        para_action_ref=&gt;$para_action_ref,
                        ind=&gt;0,
                        prev_ref=&gt;$prev_ref);
</pre>
<p>End a preformatted section.</p> <h3>preformat</h3>
<pre>    $self-&gt;preformat(mode_ref=&gt;$mode_ref,
                     line_ref=&gt;$line_ref,
                     line_action_ref=&gt;$line_action_ref,
                     prev_ref=&gt;$prev_ref,
                     next_ref=&gt;$next_ref,
                     prev_action_ref);
</pre>
<p>Detect and process a preformatted section.</p> <h3>make_new_anchor</h3>
<pre>    $anchor = $self-&gt;make_new_anchor($heading_level);
</pre>
<p>Make a new anchor.</p> <h3>anchor_mail</h3>
<pre>    $self-&gt;anchor_mail($line_ref);
</pre>
<p>Make an anchor for a mail section.</p> <h3>anchor_heading</h3>
<pre>    $self-&gt;anchor_heading($heading_level, $line_ref);
</pre>
<p>Make an anchor for a heading.</p> <h3>heading_level</h3>
<pre>    $self-&gt;heading_level($style);
</pre>
<p>Add a new heading style if this is a new heading style.</p> <h3>is_ul_list_line</h3>
<pre>    if ($self-&gt;is_ul_list_line($line))
    {
        ...
    }
</pre>
<p>Tests if this line starts a UL list item.</p> <h3>is_heading</h3>
<pre>    if ($self-&gt;is_heading(line_ref=&gt;$line_ref, next_ref=&gt;$next_ref))
    {
        ...
    }
</pre>
<p>Tests if this line is a heading. Needs to take account of the next line, because a standard heading is defined by &quot;underlining&quot; the text of the heading.</p> <h3>heading</h3>
<pre>    $self-&gt;heading(line_ref=&gt;$line_ref,
        next_ref=&gt;$next_ref);
</pre>
<p>Make a heading. Assumes is_heading is true.</p> <h3>is_custom_heading</h3>
<pre>    if ($self-&gt;is_custom_heading($line))
    {
        ...
    }
</pre>
<p>Check if the given line matches a custom heading.</p> <h3>custom_heading</h3>
<pre>    $self-&gt;custom_heading(line_ref=&gt;$line_ref);
</pre>
<p>Make a custom heading. Assumes is_custom_heading is true.</p> <h3>unhyphenate_para</h3>
<pre>    $self-&gt;unhyphenate_para($para_ref);
</pre>
<p>Join up hyphenated words that are split across lines.</p> <h3>tagline</h3>
<pre>    $self-&gt;tagline($tag, $line_ref);
</pre>
<p>Put the given tag around the given line.</p> <h3>iscaps</h3>
<pre>    if ($self-&gt;iscaps($line))
    {
        ...
    }
</pre>
<p>Check if a line is all capitals.</p> <h3>caps</h3>
<pre>    $self-&gt;caps(line_ref=&gt;$line_ref,
                line_action_ref=&gt;$line_action_ref);
</pre>
<p>Detect and deal with an all-caps line.</p> <h3>do_delim</h3>
<pre>    $self-&gt;do_delim(line_ref=&gt;$line_ref,
                    line_action_ref=&gt;$line_action_ref,
                    delim=&gt;'*',
                    tag=&gt;'STRONG');
</pre>
<p>Deal with a line which has words delimited by the given delimiter; this is used to deal with italics, bold and underline formatting.</p> <h3>glob2regexp</h3>
<pre>    $regexp = glob2regexp($glob);
</pre>
<p>Convert very simple globs to regexps</p> <h3>add_regexp_to_links_table</h3>
<pre>    $self-&gt;add_regexp_to_links_table(label=&gt;$label,
                                     pattern=&gt;$pattern,
                                     url=&gt;$url,
                                     switches=&gt;$switches);
</pre>
<p>Add the given regexp &quot;link definition&quot; to the links table.</p> <h3>add_literal_to_links_table</h3>
<pre>    $self-&gt;add_literal_to_links_table(label=&gt;$label,
                                      pattern=&gt;$pattern,
                                      url=&gt;$url,
                                      switches=&gt;$switches);
</pre>
<p>Add the given literal &quot;link definition&quot; to the links table.</p> <h3>add_glob_to_links_table</h3>
<pre>    $self-&gt;add_glob_to_links_table(label=&gt;$label,
                                   pattern=&gt;$pattern,
                                   url=&gt;$url,
                                   switches=&gt;$switches);
</pre>
<p>Add the given glob &quot;link definition&quot; to the links table.</p> <h3>parse_dict</h3>
<pre>    $self-&gt;parse_dict($dictfile, $dict);
</pre>
<p>Parse the dictionary file. (see also load_dictionary_links, for things that were stripped)</p> <h3>setup_dict_checking</h3>
<pre>    $self-&gt;setup_dict_checking();
</pre>
<p>Set up the dictionary checking.</p> <h3>in_link_context</h3>
<pre>    if ($self-&gt;in_link_context($match, $before))
    {
        ...
    }
</pre>
<p>Check if we are inside a link (&lt;a ...&gt;); certain kinds of substitution are not allowed here.</p> <h3>apply_links</h3>
<pre>    $self-&gt;apply_links(para_ref=&gt;$para_ref,
                       para_action_ref=&gt;$para_action_ref);
</pre>
<p>Apply links and formatting to this paragraph.</p> <h3>check_dictionary_links</h3>
<pre>    $self-&gt;check_dictionary_links(line_ref=&gt;$line_ref,
                                  line_action_ref=&gt;$line_action_ref);
</pre>
<p>Check (and alter if need be) the bits in this line matching the patterns in the link dictionary.</p> <h3>load_dictionary_links</h3>
<pre>    $self-&gt;load_dictionary_links();
</pre>
<p>Load the dictionary links.</p> <h3>do_file_start</h3>
<pre>    $self-&gt;do_file_start($outhandle, $para);
</pre>
<p>Extra stuff needed for the beginning: HTML headers, and prepending a file if desired.</p> <h3>do_init_call</h3>
<pre>    $self-&gt;do_init_call();
</pre>
<p>Certain things, like reading link dictionaries, need to be done only once.</p> <h2>FILE FORMATS</h2>
<p>There are two files which are used which can affect the outcome of the conversion. One is the link dictionary, which contains patterns (of how to recognise http links and other things) and how to convert them. The other is, naturally, the format of the input file itself.</p> <h3>Link Dictionary</h3>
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
<p>With the above regex, a () grouping marks the first subexpression, which is represented as $1 (rather than $&amp; the whole expression). This entry matches a URL which was marked explicitly as a URL with the pattern &lt;URL:foo&gt; (note the &amp;lt; is shown as the entity, not the actual character. This is because by the time the links dictionary is checked, all such things have already been converted to their HTML entity forms, unless, of course, the escape_HTML_chars option was turned off) This would give us a link in the form &lt;A HREF=&quot;foo&quot;&gt;&amp;lt;URL:foo&amp;gt;&lt;/A&gt;</p>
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

<pre>    &quot;HTML::TextToHTML&quot;  -io-&gt; http://www.katspace.com/tools/text_to_html/
</pre> <h3>Input File Format</h3>
<p>For the most part, this module tries to use intuitive conventions for determining the structure of the text input. Unordered lists are marked by bullets; ordered lists are marked by numbers or letters; in either case, an increase in indentation marks a sub-list contained in the outer list.</p>
<p>Headers (apart from custom headers) are distinguished by &quot;underlines&quot; underneath them; headers in all-capitals are distinguished from those in mixed case. All headers, both normal and custom headers, are expected to start at the first line in a &quot;paragraph&quot;.</p>
<p>In other words, the following is a header:</p>

<pre>    I am Head Man
    -------------
</pre>
<p>But the following does not have a header:</p>

<pre>    I am not a head Man, man
    I am Head Man
    -------------
</pre>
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
<pre>    use HTML::TextToHTML;
</pre> <h3>Create a new object</h3>
<pre>    my $conv = new HTML::TextToHTML();
    my $conv = new HTML::TextToHTML(title=&gt;&quot;Wonderful Things&quot;,
                            default_link_dict=&gt;$my_link_file,
      );
</pre> <h3>Add further arguments</h3>
<pre>    $conv-&gt;args(short_line_length=&gt;60,
               preformat_trigger_lines=&gt;4,
               caps_tag=&gt;&quot;strong&quot;,
      );
</pre> <h3>Convert a file</h3>
<pre>    $conv-&gt;txt2html(infile=&gt;[$text_file],
                     outfile=&gt;$html_file,
                     title=&gt;&quot;Wonderful Things&quot;,
                     mail=&gt;1
      );
</pre> <h3>Make a pipleline</h3>
<pre>    open(IN, &quot;ls |&quot;) or die &quot;could not open!&quot;;
    $conv-&gt;txt2html(inhandle=&gt;[\*IN],
                     outfile=&gt;'-',
      );
</pre> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>If the underline used to mark a header is off by more than 1, then that part of the text will not be picked up as a header unless you change the value of --underline_length_tolerance and/or --underline_offset_tolerance. People tend to forget this.</dd>
</dl> <h2>REQUIRES</h2>
<p>HTML::TextToHTML requires Perl 5.8.1 or later.</p>
<p>For installation, it needs:</p>

<pre>    Module::Build
</pre>
<p>The txt2html script needs:</p>

<pre>    Getopt::Long
    Getopt::ArgvFile
    Pod::Usage
    File::Basename
</pre>
<p>For testing, it also needs:</p>

<pre>    Test::More
</pre>
<p>For debugging, it also needs:</p>

<pre>    YAML::Syck
</pre> <h2>INSTALLATION</h2>
<p>Make sure you have the dependencies installed first! (see REQUIRES above)</p>
<p>Some of those modules come standard with more recent versions of perl, but I thought I'd mention them anyway, just in case you may not have them.</p>
<p>If you don't know how to install these, try using the CPAN module, an easy way of auto-installing modules from the Comprehensive Perl Archive Network, where the above modules reside. Do &quot;perldoc perlmodinstall&quot; or &quot;perldoc CPAN&quot; for more information.</p>
<p>To install this module type the following:</p>

<pre>   perl Build.PL
   ./Build
   ./Build test
   ./Build install
</pre>
<p>Or, if you're on a platform (like DOS or Windows) that doesn't like the &quot;./&quot; notation, you can do this:</p>

<pre>   perl Build.PL
   perl Build
   perl Build test
   perl Build install
</pre>
<p>In order to install somewhere other than the default, such as in a directory under your home directory, like &quot;/home/fred/perl&quot; go</p>

<pre>   perl Build.PL --install_base /home/fred/perl
</pre>
<p>as the first step instead.</p>
<p>This will install the files underneath /home/fred/perl.</p>
<p>You will then need to make sure that you alter the PERL5LIB variable to find the modules, and the PATH variable to find the script.</p>
<p>Therefore you will need to change: your path, to include /home/fred/perl/script (where the script will be)</p>

<pre>        PATH=/home/fred/perl/script:${PATH}
</pre>
<p>the PERL5LIB variable to add /home/fred/perl/lib</p>

<pre>        PERL5LIB=/home/fred/perl/lib:${PERL5LIB}
</pre>
<p>Note that the system links dictionary will be installed as &quot;/home/fred/perl/share/txt2html/txt2html.dict&quot;</p>
<p>If you want to install in a temporary install directory (such as if you are building a package) then instead of going</p>

<pre>   perl Build install
</pre>
<p>go</p>

<pre>   perl Build install destdir=/my/temp/dir
</pre>
<p>and it will be installed there, with a directory structure under /my/temp/dir the same as it would be if it were installed plain. Note that this is NOT the same as setting --install_base, because certain things are done at build-time which use the install_base info.</p>
<p>See &quot;perldoc perlrun&quot; for more information on PERL5LIB, and see &quot;perldoc Module::Build&quot; for more information on installation options.</p> <h2>BUGS</h2>
<p>Please, send to https://github.com/resurrecting-open-source-projects/txt2html/issues</p> <h2>SEE ALSO</h2>
<p>perl txt2html.</p> <h2>AUTHOR</h2>
<pre>    Kathryn Andersen (RUBYKAT)
    perlkat AT katspace dot com
    http//www.katspace.com/
</pre>
<p>based on txt2html by Seth Golub</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Original txt2html script copyright (c) 1994-2000 Seth Golub &lt;seth AT aigeek.com&gt;</p>
<p>Copyright (c) 2002-2005 by Kathryn Andersen &lt;perlkat AT katspace dot com&gt;</p>
<p>Copyright (c) 2018-2019 Joao Eriberto Mota Filho &lt;eriberto@eriberto.pro.br&gt; Copyright (c) 2019 Bruce Momjian &lt;bruce@momjian.us&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
