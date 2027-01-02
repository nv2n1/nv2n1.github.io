---
title: "HTML::GenToc(3)"
name: "html-gentoc"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-gentoc/"
description: "HTML::GenToc – Generate a Table of Contents for HTML documents."
---

<p>HTML::GenToc – Generate a Table of Contents for HTML documents.</p> <h2>VERSION</h2>
<p>version 3.20</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::GenToc;
  # create a new object
  my $toc = new HTML::GenToc();
  my $toc = new HTML::GenToc(title=&gt;"Table of Contents",
                          toc_entry=&gt;{
                            H1=&gt;1,
                            H2=&gt;2
                          },
                          toc_end=&gt;{
                            H1=&gt;'/H1',
                            H2=&gt;'/H2'
                          }
    );
  # generate a ToC from a file
  $toc-&gt;generate_toc(input=&gt;$html_file,
                     footer=&gt;$footer_file,
                     header=&gt;$header_file
    );</code></pre><h2>DESCRIPTION</h2>
<p>HTML::GenToc generates anchors and a table of contents for HTML documents. Depending on the arguments, it will insert the information it generates, or output to a string, a separate file or STDOUT.</p>
<p>While it defaults to taking H1 and H2 elements as the significant elements to put into the table of contents, any tag can be defined as a significant element. Also, it doesn't matter if the input HTML code is complete, pure HTML, one can input pseudo-html or page-fragments, which makes it suitable for using on templates and HTML meta-languages such as WML.</p>
<p>Also included in the distrubution is hypertoc, a script which uses the module so that one can process files on the command-line in a user-friendly manner.</p> <h2>DETAILS</h2>
<p>The ToC generated is a multi-level level list containing links to the significant elements. HTML::GenToc inserts the links into the ToC to significant elements at a level specified by the user.</p>
<p><b>Example:</b></p>
<p>If H1s are specified as level 1, than they appear in the first level list of the ToC. If H2s are specified as a level 2, than they appear in a second level list in the ToC.</p>
<p>Information on the significant elements and what level they should occur are passed in to the methods used by this object, or one can use the defaults.</p>
<p>There are two phases to the ToC generation. The first phase is to put suitable anchors into the HTML documents, and the second phase is to generate the ToC from HTML documents which have anchors in them for the ToC to link to.</p>
<p>For more information on controlling the contents of the created ToC, see &quot;Formatting the ToC&quot;.</p>
<p>HTML::GenToc also supports the ability to incorporate the ToC into the HTML document itself via the <b>inline</b> option. See &quot;Inlining the ToC&quot; for more information.</p>
<p>In order for HTML::GenToc to support linking to significant elements, HTML::GenToc inserts anchors into the significant elements. One can use HTML::GenToc as a filter, outputing the result to another file, or one can overwrite the original file, with the original backed up with a suffix (default: &quot;org&quot;) appended to the filename. One can also output the result to a string.</p> <h2>METHODS</h2>
<p>Default arguments can be set when the object is created, and overridden by setting arguments when the generate_toc method is called. Arguments are given as a hash of arguments.</p> <h3>Method -- new</h3>
<pre>    $toc = new HTML::GenToc();
    $toc = new HTML::GenToc(toc_entry=&gt;\%my_toc_entry,
        toc_end=&gt;\%my_toc_end,
        bak=&gt;'bak',
        ...
        );
</pre>
<p>Creates a new HTML::GenToc object.</p>
<p>These arguments will be used as defaults in invocations of other methods.</p>
<p>See generate_tod for possible arguments.</p> <h3>generate_toc</h3>
<pre>    $toc-&gt;generate_toc(outfile=&gt;&quot;index2.html&quot;);
    my $result_str = $toc-&gt;generate_toc(to_string=&gt;1);
</pre>
<p>Generates a table of contents for the significant elements in the HTML documents, optionally generating anchors for them first.</p>
<p><b>Options</b></p>
<dl> 
<dt>bak</dt> 
<dd>bak =&gt; <i>string</i> <p>If the input file/files is/are being overwritten (<b>overwrite</b> is on), copy the original file to &quot;<i>filename</i>.<i>string</i>&quot;. If the value is empty, <b>no</b> backup file will be created. (default:org)</p> </dd> 
<dt>debug</dt> 
<dd>debug =&gt; 1 <p>Enable verbose debugging output. Used for debugging this module; in other words, don't bother. (default:off)</p> </dd> 
<dt>entrysep</dt> 
<dd>entrysep =&gt; <i>string</i> <p>Separator string for non-&lt;li&gt; item entries (default: &quot;, &quot;)</p> </dd> 
<dt>filenames</dt> 
<dd>filenames =&gt; \@filenames <p>The filenames to use when creating table-of-contents links. This overrides the filenames given in the <b>input</b> option, and is expected to have exactly the same number of elements. This can also be used when passing in string-content to the <b>input</b> option, to give a (fake) filename to use for the links relating to that content.</p> </dd> 
<dt>footer</dt> 
<dd>footer =&gt; <i>file_or_string</i> <p>Either the filename of the file containing footer text for ToC; or a string containing the footer text.</p> </dd> 
<dt>header</dt> 
<dd>header =&gt; <i>file_or_string</i> <p>Either the filename of the file containing header text for ToC; or a string containing the header text.</p> </dd> 
<dt>ignore_only_one</dt> 
<dd>ignore_only_one =&gt; 1 <p>If there would be only one item in the ToC, don't make a ToC.</p> </dd> 
<dt>ignore_sole_first</dt> 
<dd>ignore_sole_first =&gt; 1 <p>If the first item in the ToC is of the highest level, AND it is the only one of that level, ignore it. This is useful in web-pages where there is only one H1 header but one doesn't know beforehand whether there will be only one.</p> </dd> 
<dt>inline</dt> 
<dd>inline =&gt; 1 <p>Put ToC in document at a given point. See &quot;Inlining the ToC&quot; for more information.</p> </dd> 
<dt>input</dt> 
<dd>input =&gt; \@filenames <p>input =&gt; $content</p> <p>This is expected to be either a reference to an array of filenames, or a string containing content to process.</p> <p>The three main uses would be:</p> </dd>
</dl> <dl> 
<dt>(a)</dt> 
<dd>you have more than one file to process, so pass in multiple filenames</dd> 
<dt>(b)</dt> 
<dd>you have one file to process, so pass in its filename as the only array item</dd> 
<dt>(c)</dt> 
<dd>you have HTML content to process, so pass in just the content as a string</dd>
</dl> <p>(default:undefined)</p> <dl> 
<dt>notoc_match</dt> 
<dd>notoc_match =&gt; <i>string</i> <p>If there are certain individual tags you don't wish to include in the table of contents, even though they match the &quot;significant elements&quot;, then if this pattern matches contents inside the tag (not the body), then that tag will not be included, either in generating anchors nor in generating the ToC. (default: &quot;class=&quot;notoc&quot;&quot;)</p> </dd> 
<dt>ol</dt> 
<dd>ol =&gt; 1 <p>Use an ordered list for level 1 ToC entries.</p> </dd> 
<dt>ol_num_levels</dt> 
<dd>ol_num_levels =&gt; 2 <p>The number of levels deep the OL listing will go if <b>ol</b> is true. If set to zero, will use an ordered list for all levels. (default:1)</p> </dd> 
<dt>overwrite</dt> 
<dd>overwrite =&gt; 1 <p>Overwrite the input file with the output. (default:off)</p> </dd> 
<dt>outfile</dt> 
<dd>outfile =&gt; <i>file</i> <p>File to write the output to. This is where the modified HTML output goes to. Note that it doesn't make sense to use this option if you are processing more than one file. If you give '-' as the filename, then output will go to STDOUT. (default: STDOUT)</p> </dd> 
<dt>quiet</dt> 
<dd>quiet =&gt; 1 <p>Suppress informative messages. (default: off)</p> </dd> 
<dt>textonly</dt> 
<dd>textonly =&gt; 1 <p>Use only text content in significant elements.</p> </dd> 
<dt>title</dt> 
<dd>title =&gt; <i>string</i> <p>Title for ToC page (if not using <b>header</b> or <b>inline</b> or <b>toc_only</b>) (default: &quot;Table of Contents&quot;)</p> </dd> 
<dt>toc_after</dt> 
<dd>toc_after =&gt; \%toc_after_data <p>%toc_after_data = { <i>tag1</i> =&gt; <i>suffix1</i>, <br/> <i>tag2</i> =&gt; <i>suffix2</i> <br/> };</p> <p>toc_after =&gt; { H2=&gt;'&lt;/em&gt;' }</p> <p>For defining layout of significant elements in the ToC.</p> <p>This expects a reference to a hash of tag=&gt;suffix pairs.</p> <p>The <i>tag</i> is the HTML tag which marks the start of the element. The <i>suffix</i> is what is required to be appended to the Table of Contents entry generated for that tag.</p> <p>(default: undefined)</p> </dd> 
<dt>toc_before</dt> 
<dd>toc_before =&gt; \%toc_before_data <p>%toc_before_data = { <i>tag1</i> =&gt; <i>prefix1</i>, <br/> <i>tag2</i> =&gt; <i>prefix2</i> <br/> };</p> <p>toc_before=&gt;{ H2=&gt;'&lt;em&gt;' }</p> <p>For defining the layout of significant elements in the ToC. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>prefix</i> is what is required to be prepended to the Table of Contents entry generated for that tag.</p> <p>(default: undefined)</p> </dd> 
<dt>toc_end</dt> 
<dd>toc_end =&gt; \%toc_end_data <p>%toc_end_data = { <i>tag1</i> =&gt; <i>endtag1</i>, <br/> <i>tag2</i> =&gt; <i>endtag2</i> <br/> };</p> <p>toc_end =&gt; { H1 =&gt; '/H1', H2 =&gt; '/H2' }</p> <p>For defining significant elements. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>endtag</i> the HTML tag which marks the end of the element. When matching in the input file, case is ignored (but make sure that all your <i>tag</i> options referring to the same tag are exactly the same!).</p> </dd> 
<dt>toc_entry</dt> 
<dd>toc_entry =&gt; \%toc_entry_data <p>%toc_entry_data = { <i>tag1</i> =&gt; <i>level1</i>, <br/> <i>tag2</i> =&gt; <i>level2</i> <br/> };</p> <p>toc_entry =&gt; { H1 =&gt; 1, H2 =&gt; 2 }</p> <p>For defining significant elements. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>level</i> is what level the tag is considered to be. The value of <i>level</i> must be numeric, and non-zero. If the value is negative, consective entries represented by the significant_element will be separated by the value set by <b>entrysep</b> option.</p> </dd> 
<dt>toclabel</dt> 
<dd>toclabel =&gt; <i>string</i> <p>HTML text that labels the ToC. Always used. (default: &quot;&lt;h1&gt;Table of Contents&lt;/h1&gt;&quot;)</p> </dd> 
<dt>toc_tag</dt> 
<dd>toc_tag =&gt; <i>string</i> <p>If a ToC is to be included inline, this is the pattern which is used to match the tag where the ToC should be put. This can be a start-tag, an end-tag or a comment, but the &lt; should be left out; that is, if you want the ToC to be placed after the BODY tag, then give &quot;BODY&quot;. If you want a special comment tag to make where the ToC should go, then include the comment marks, for example: &quot;!--toc--&quot; (default:BODY)</p> </dd> 
<dt>toc_tag_replace</dt> 
<dd>toc_tag_replace =&gt; 1 <p>In conjunction with <b>toc_tag</b>, this is a flag to say whether the given tag should be replaced, or if the ToC should be put after the tag. This can be useful if your toc_tag is a comment and you don't need it after you have the ToC in place. (default:false)</p> </dd> 
<dt>toc_only</dt> 
<dd>toc_only =&gt; 1 <p>Output only the Table of Contents, that is, the Table of Contents plus the toclabel. If there is a <b>header</b> or a <b>footer</b>, these will also be output.</p> <p>If <b>toc_only</b> is false then if there is no <b>header</b>, and <b>inline</b> is not true, then a suitable HTML page header will be output, and if there is no <b>footer</b> and <b>inline</b> is not true, then a HTML page footer will be output.</p> <p>(default:false)</p> </dd> 
<dt>to_string</dt> 
<dd>to_string =&gt; 1 <p>Return the modified HTML output as a string. This <i>does</i> override other methods of output (unlike version 3.00). If <i>to_string</i> is false, the method will return 1 rather than a string.</p> </dd> 
<dt>use_id</dt> 
<dd>use_id =&gt; 1 <p>Use id=&quot;<i>name</i>&quot; for anchors rather than &lt;a name=&quot;<i>name</i>&quot;/&gt; anchors. However if an anchor already exists for a Significant Element, this won't make an id for that particular element.</p> </dd> 
<dt>useorg</dt> 
<dd>useorg =&gt; 1 <p>Use pre-existing backup files as the input source; that is, files of the form <i>infile</i>.<i>bak</i> (see <b>input</b> and <b>bak</b>).</p> </dd>
</dl> <h2>INTERNAL METHODS</h2>
<p>These methods are documented for developer purposes and aren't intended to be used externally.</p> <h3>make_anchor_name</h3>
<pre>    $toc-&gt;make_anchor_name(content=&gt;$content,
        anchors=&gt;\%anchors);
</pre>
<p>Makes the anchor-name for one anchor. Bases the anchor on the content of the significant element. Ensures that anchors are unique.</p> <h3>make_anchors</h3>
<pre>    my $new_html = $toc-&gt;make_anchors(input=&gt;$html,
        notoc_match=&gt;$notoc_match,
        use_id=&gt;$use_id,
        toc_entry=&gt;\%toc_entries,
        toc_end=&gt;\%toc_ends,
        );
</pre>
<p>Makes the anchors the given input string. Returns a string.</p> <h3>make_toc_list</h3>
<pre>    my @toc_list = $toc-&gt;make_toc_list(input=&gt;$html,
        labels=&gt;\%labels,
        notoc_match=&gt;$notoc_match,
        toc_entry=&gt;\%toc_entry,
        toc_end=&gt;\%toc_end,
        filename=&gt;$filename);
</pre>
<p>Makes a list of lists which represents the structure and content of (a portion of) the ToC from one file. Also updates a list of labels for the ToC entries.</p> <h3>build_lol</h3>
<p>Build a list of lists of paths, given a list of hashes with info about paths.</p> <h3>output_toc</h3>
<pre>    $self-&gt;output_toc(toc=&gt;$toc_str,
        input=&gt;\@input,
        filenames=&gt;\@filenames);
</pre>
<p>Put the output (whether to file, STDOUT or string). The &quot;output&quot; in this case could be the ToC, the modified (anchors added) HTML, or both.</p> <h3>put_toc_inline</h3>
<pre>    my $newhtml = $toc-&gt;put_toc_inline(toc_str=&gt;$toc_str,
        filename=&gt;$filename, in_string=&gt;$in_string);
</pre>
<p>Puts the given toc_str into the given input string; returns a string.</p> <h3>cp</h3>
<pre>    cp($src, $dst);
</pre>
<p>Copies file $src to $dst. Used for making backups of files.</p> <h2>FILE FORMATS</h2> <h3>Formatting the ToC</h3>
<p>The <b>toc_entry</b> and other related options give you control on how the ToC entries may look, but there are other options to affect the final appearance of the ToC file created.</p>
<p>With the <b>header</b> option, the contents of the given file (or string) will be prepended before the generated ToC. This allows you to have introductory text, or any other text, before the ToC.</p>
<dl> 
<dt>Note:</dt> 
<dd>If you use the <b>header</b> option, make sure the file specified contains the opening HTML tag, the HEAD element (containing the TITLE element), and the opening BODY tag. However, these tags/elements should not be in the header file if the <b>inline</b> option is used. See &quot;Inlining the ToC&quot; for information on what the header file should contain for inlining the ToC.</dd>
</dl>
<p>With the <b>toclabel</b> option, the contents of the given string will be prepended before the generated ToC (but after any text taken from a <b>header</b> file).</p>
<p>With the <b>footer</b> option, the contents of the file will be appended after the generated ToC.</p>
<dl> 
<dt>Note:</dt> 
<dd>If you use the <b>footer</b>, make sure it includes the closing BODY and HTML tags (unless, of course, you are using the <b>inline</b> option).</dd>
</dl>
<p>If the <b>header</b> option is not specified, the appropriate starting HTML markup will be added, unless the <b>toc_only</b> option is specified. If the <b>footer</b> option is not specified, the appropriate closing HTML markup will be added, unless the <b>toc_only</b> option is specified.</p>
<p>If you do not want/need to deal with header, and footer, files, then you are allowed to specify the title, <b>title</b> option, of the ToC file; and it allows you to specify a heading, or label, to put before ToC entries' list, the <b>toclabel</b> option. Both options have default values.</p>
<p>If you do not want HTML page tags to be supplied, and just want the ToC itself, then specify the <b>toc_only</b> option. If there are no <b>header</b> or <b>footer</b> files, then this will simply output the contents of <b>toclabel</b> and the ToC itself.</p> <h3>Inlining the ToC</h3>
<p>The ability to incorporate the ToC directly into an HTML document is supported via the <b>inline</b> option.</p>
<p>Inlining will be done on the first file in the list of files processed, and will only be done if that file contains an opening tag matching the <b>toc_tag</b> value.</p>
<p>If <b>overwrite</b> is true, then the first file in the list will be overwritten, with the generated ToC inserted at the appropriate spot. Otherwise a modified version of the first file is output to either STDOUT or to the output file defined by the <b>outfile</b> option.</p>
<p>The options <b>toc_tag</b> and <b>toc_tag_replace</b> are used to determine where and how the ToC is inserted into the output.</p>
<p><b>Example 1</b></p>

<pre>    $toc-&gt;generate_toc(inline=&gt;1,
                       toc_tag =&gt; 'BODY',
                       toc_tag_replace =&gt; 0,
                       ...
                       );
</pre>
<p>This will put the generated ToC after the BODY tag of the first file. If the <b>header</b> option is specified, then the contents of the specified file are inserted after the BODY tag. If the <b>toclabel</b> option is not empty, then the text specified by the <b>toclabel</b> option is inserted. Then the ToC is inserted, and finally, if the <b>footer</b> option is specified, it inserts the footer. Then the rest of the input file follows as it was before.</p>
<p><b>Example 2</b></p>

<pre>    $toc-&gt;generate_toc(inline=&gt;1,
                       toc_tag =&gt; '!--toc--',
                       toc_tag_replace =&gt; 1,
                       ...
                       );
</pre>
<p>This will put the generated ToC after the first comment of the form &lt;!--toc--&gt;, and that comment will be replaced by the ToC (in the order <br/> <b>header</b> <br/> <b>toclabel</b> <br/> ToC <br/> <b>footer</b>) followed by the rest of the input file.</p>
<dl> 
<dt>Note:</dt> 
<dd>The header file should not contain the beginning HTML tag and HEAD element since the HTML file being processed should already contain these tags/elements.</dd>
</dl> <h2>NOTES</h2>
<ul> <li>HTML::GenToc is smart enough to detect anchors inside significant elements. If the anchor defines the NAME attribute, HTML::GenToc uses the value. Else, it adds its own NAME attribute to the anchor. If <b>use_id</b> is true, then it likewise checks for and uses IDs.</li> <li>The TITLE element is treated specially if specified in the <b>toc_entry</b> option. It is illegal to insert anchors (A) into TITLE elements. Therefore, HTML::GenToc will actually link to the filename itself instead of the TITLE element of the document.</li> <li>HTML::GenToc will ignore a significant element if it does not contain any non-whitespace characters. A warning message is generated if such a condition exists.</li> <li>If you have a sequence of significant elements that change in a slightly disordered fashion, such as H1 -&gt; H3 -&gt; H2 or even H2 -&gt; H1, though HTML::GenToc deals with this to create a list which is still good HTML, if you are using an ordered list to that depth, then you will get strange numbering, as an extra list element will have been inserted to nest the elements at the correct level. <p>For example (H2 -&gt; H1 with ol_num_levels=1):</p>  <pre>    1. 
        * My H2 Header
    2. My H1 Header
    </pre> <p>For example (H1 -&gt; H3 -&gt; H2 with ol_num_levels=0 and H3 also being significant):</p>  <pre>    1. My H1 Header
        1. 
            1. My H3 Header
        2. My H2 Header
    2. My Second H1 Header
    </pre> <p>In cases such as this it may be better not to use the <b>ol</b> option.</p> </li>
</ul> <h2>CAVEATS</h2>
<ul> <li>Version 3.10 (and above) generates more verbose (SEO-friendly) anchors than prior versions. Thus anchors generated with earlier versions will not match version 3.10 anchors.</li> <li>Version 3.00 (and above) of HTML::GenToc is not compatible with Version 2.x of HTML::GenToc. It is now designed to do everything in one pass, and has dropped certain options: the <b>infile</b> option is no longer used (it has been replaced with the <b>input</b> option); the <b>toc_file</b> option no longer exists; use the <b>outfile</b> option instead; the <b>tocmap</b> option is no longer supported. Also the old array-parsing of arguments is no longer supported. There is no longer a <b>generate_anchors</b> method; everything is done with <b>generate_toc</b>. <p>It now generates lower-case tags rather than upper-case ones.</p> </li> <li>HTML::GenToc is not very efficient (memory and speed), and can be slow for large documents.</li> <li>Now that generation of anchors and of the ToC are done in one pass, even more memory is used than was the case before. This is more notable when processing multiple files, since all files are read into memory before processing them.</li> <li>Invalid markup will be generated if a significant element is contained inside of an anchor. For example:  <pre>    &lt;a name=&quot;foo&quot;&gt;&lt;h1&gt;The FOO command&lt;/h1&gt;&lt;/a&gt;
    </pre> <p>will be converted to (if H1 is a significant element),</p>  <pre>    &lt;a name=&quot;foo&quot;&gt;&lt;h1&gt;&lt;a name=&quot;The&quot;&gt;The&lt;/a&gt; FOO command&lt;/h1&gt;&lt;/a&gt;
    </pre> <p>which is illegal since anchors cannot be nested.</p> <p>It is better style to put anchor statements within the element to be anchored. For example, the following is preferred:</p>  <pre>    &lt;h1&gt;&lt;a name=&quot;foo&quot;&gt;The FOO command&lt;/a&gt;&lt;/h1&gt;
    </pre> <p>HTML::GenToc will detect the &quot;foo&quot; name and use it.</p> </li> <li>name attributes without quotes are not recognized.</li>
</ul> <h2>BUGS</h2>
<p>Tell me about them.</p> <h2>REQUIRES</h2>
<p>The installation of this module requires &quot;Module::Build&quot;. The module depends on &quot;HTML::SimpleParse&quot;, &quot;HTML::Entities&quot; and &quot;HTML::LinkList&quot; and uses &quot;Data::Dumper&quot; for debugging purposes. The hypertoc script depends on &quot;Getopt::Long&quot;, &quot;Getopt::ArgvFile&quot; and &quot;Pod::Usage&quot;. Testing of this distribution depends on &quot;Test::More&quot;.</p> <h2>INSTALLATION</h2>
<p>To install this module, run the following commands:</p>

<pre>    perl Build.PL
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
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b><a href="/docs/linux/man/1-htmltoc/">htmltoc</a></b>(1) <b>hypertoc</b>(1)</p> <h2>AUTHOR</h2>
<p>Kathryn Andersen (RUBYKAT)	http://www.katspace.org/tools/hypertoc/</p>
<p>Based on htmltoc by Earl Hood ehood AT medusa.acs.uci.edu</p>
<p>Contributions by Dan Dascalescu, &lt;http://dandascalescu.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1994-1997 Earl Hood, ehood AT medusa.acs.uci.edu Copyright (C) 2002-2008 Kathryn Andersen</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
