---
title: "hypertoc(1)"
name: "hypertoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypertoc/"
description: "hypertoc – generate a table of contents for HTML documents"
---

<p>hypertoc – generate a table of contents for HTML documents</p> <h2>VERSION</h2>
<p>version 3.20</p> <h2>SYNOPSIS</h2>
<p>hypertoc --help | --manpage | --man_help | --man</p><p>hypertoc [--bak string ] [ --debug ] [ --entrysep string ] [ --footer file ] [ --header file ] [ --ignore_only_one ] [ --ignore_sole_first ] [ --inline ] [ --make_anchors ] [ --make_toc ] [ --notoc_match string ] [ --ol | --nool ] [ --ol_num_levels ] [ --outfile file ] [ --overwrite ] [ --quiet ] [ --textonly ] [ --title string ] { --toc_after tag=suffix } { --toc_before tag=prefix } { --toc_end tag=endtag } { --toc_entry tag=level } [ --toc_label string ] [ --toc_only | --notoc_only ] [ --toc_tag string ] [ --toc_tag_replace ] [ --use_id ] [ --useorg ] file ...</p><h2>DESCRIPTION</h2>
<p>hypertoc allows you to specify &quot;significant elements&quot; that will be hyperlinked to in a &quot;Table of Contents&quot; (ToC) for a given set of HTML documents.</p>
<p>Basically, the ToC generated is a multi-level level list containing links to the significant elements. hypertoc inserts the links into the ToC to significant elements at a level specified by the user.</p>
<p><b>Example:</b></p>
<p>If H1s are specified as level 1, than they appear in the first level list of the ToC. If H2s are specified as a level 2, than they appear in a second level list in the ToC.</p>
<p>There are two aspects to the ToC generation: (1) putting suitable anchors into the HTML documents (--make_anchors), and (2) generating the ToC from HTML documents which have anchors in them for the ToC to link to (--make_toc). One can choose to do one or both of these.</p>
<p>hypertoc also supports the ability to incorporate the ToC into the HTML document itself via the --inline option.</p>
<p>In order for hypertoc to support linking to significant elements, hypertoc inserts anchors into the significant elements. One can use hypertoc as a filter, outputing the result to another file, or one can overwrite the original file, with the original backed up with a suffix (default: &quot;org&quot;) appended to the filename.</p>
<p>One can also define options in a config file as well as on the command-line.</p> <h2>OPTIONS</h2>
<p>Options can start with &quot;--&quot; or &quot;-&quot;; boolean options can be negated by preceding them with &quot;no&quot;; options with hash or array values can be added to by giving the option again for each value.</p>
<p>See Getopt::Long for more information.</p>
<dl> 
<dt>--argfile <i>filename</i></dt> 
<dd>The name of a file to read more options from. This can be used more than once. For example: <p>--argfile your.args --argfile my.args</p> <p>See &quot;Options Files&quot; for more information.</p> </dd> 
<dt>--bak</dt> 
<dd>--bak <i>string</i> <p>If the input file/files is/are being overwritten (--overwrite is on), copy the original file to &quot;<i>filename</i>.<i>string</i>&quot;. If the value is empty, there is no backup file written. (default:org)</p> </dd> 
<dt>--debug</dt> 
<dd>Enable verbose debugging output. Used for debugging this module; in other words, don't bother. (default:off)</dd> 
<dt>--entrysep</dt> 
<dd>--entrysep <i>string</i> <p>Separator string for non-&lt;li&gt; item entries (default: &quot;, &quot;)</p> </dd> 
<dt>--footer</dt> 
<dd>--footer <i>file</i> <p>File containing footer text for table of contents.</p> </dd> 
<dt>--header</dt> 
<dd>--header <i>file</i> <p>File containing header text for table of contents.</p> </dd> 
<dt>--help</dt> 
<dd>Print a short help message and exit.</dd> 
<dt>--ignore_only_one</dt> 
<dd>If there would be only one item in the ToC, don't make a ToC.</dd> 
<dt>--ignore_sole_first</dt> 
<dd>If the first item in the ToC is of the highest level, AND it is the only one of that level, ignore it. This is useful in web-pages where there is only one H1 header but one doesn't know beforehand whether there will be only one.</dd> 
<dt>--inline</dt> 
<dd>Put ToC in document at a given point. See &quot;Inlining the ToC&quot; for more information.</dd> 
<dt>--make_anchors | --gen_anchors</dt> 
<dd>Create anchors for the table-of-contents to link to.</dd> 
<dt>--make_toc | --gen_toc</dt> 
<dd>Make a Table-of-Contents which links to anchored significant elements.</dd> 
<dt>--man_help | --manpage | --man</dt> 
<dd>Print all documentation and exit.</dd> 
<dt>--notoc_match</dt> 
<dd>--notoc_match <i>string</i> <p>If there are certain individual tags you don't wish to include in the table of contents, even though they match the &quot;significant elements&quot;, then if this pattern matches contents inside the tag (not the body), then that tag will not be included, either in generating anchors nor in generating the ToC. (default: class=&quot;notoc&quot;)</p> </dd> 
<dt>--ol | --nool</dt> 
<dd>Use an ordered list for Table-of-Contents entries (to a given depth). If --ol is false (i.e. --nool is set) then <i>don't</i> use an ordered list for ToC entries. <p>(default:false)</p> <p>(See --ol_num_levels to determine how deep the ordered-list listing goes)</p> </dd> 
<dt>--ol_num_levels</dt> 
<dd>The number of levels deep the OL listing will go if --ol is true. If set to zero, will use an ordered list for all levels. (default:1)</dd> 
<dt>--outfile</dt> 
<dd>--outfile <i>file</i> <p>File to write the output to. This is where the modified HTML output and the Table-of-Contents goes to. If you give '-' as the filename, then output will go to STDOUT. (default: STDOUT)</p> </dd> 
<dt>--overwrite</dt> 
<dd>Overwrite the input file with the output. If this is in effect, --outfile is ignored. Used in <i>generate_anchors</i> for creating the anchors &quot;in place&quot; and in <i>generate_toc</i> if the --inline option is in effect. (default:off)</dd> 
<dt>--quiet</dt> 
<dd>Suppress informative messages. (default: off)</dd> 
<dt>--textonly</dt> 
<dd>Use only text content in significant elements.</dd> 
<dt>--title</dt> 
<dd>--title <i>string</i> <p>Title for ToC page (if not using --header or --inline or --toc_only) (default: &quot;Table of Contents&quot;)</p> </dd> 
<dt>--toc_after</dt> 
<dd>--toc_after <i>tag</i>=<i>suffix</i> <p>--toc_after &quot;H2=&lt;/em&gt;&quot;</p> <p>For defining layout of significant elements in the ToC. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>suffix</i> is what is required to be appended to the Table of Contents entry generated for that tag. This is a cumulative hash argument. (default: undefined)</p> </dd> 
<dt>--toc_before</dt> 
<dd>--toc_before <i>tag</i>=<i>prefix</i> <p>--toc_before &quot;H2=&lt;em&gt;&quot;</p> <p>For defining the layout of significant elements in the ToC. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>prefix</i> is what is required to be prepended to the Table of Contents entry generated for that tag. This is a cumulative hash argument. (default: undefined)</p> </dd> 
<dt>--toc_end</dt> 
<dd>--toc_end <i>tag</i>=<i>endtag</i> <p>--toc_end &quot;H1=/H1&quot;</p> <p>For defining significant elements. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>endtag</i> the HTML tag which marks the end of the element. When matching in the input file, case is ignored (but make sure that all your <i>tag</i> options referring to the same tag are exactly the same!). This is a cumulative hash argument. (default: H1=/H1 H2=/H2)</p> </dd> 
<dt>--toc_entry</dt> 
<dd>--toc_entry <i>tag</i>=<i>level</i> <p>--toc_entry &quot;TITLE=1&quot; --toc_entry &quot;H1=2&quot;</p> <p>For defining significant elements. The <i>tag</i> is the HTML tag which marks the start of the element. The <i>level</i> is what level the tag is considered to be. The value of <i>level</i> must be numeric, and non-zero. If the value is negative, consective entries represented by the significant_element will be separated by the value set by --entrysep option. This is a cumulative hash argument. (default: H1=1 H2=2)</p> </dd> 
<dt>--toc_label | --toclabel</dt> 
<dd>--toc_label <i>string</i> <p>HTML text that labels the ToC. Always used. (default: &quot;&lt;h1&gt;Table of Contents&lt;/h1&gt;&quot;)</p> </dd> 
<dt>--toc_only | --notoc_only</dt> 
<dd>Output only the Table of Contents, that is, the Table of Contents plus the toc_label. If there is a --header or a --footer, these will also be output. <p>If --toc_only is false (i.e. --notoc_only is set) then if there is no --header, and --inline is not true, then a suitable HTML page header will be output, and if there is no --footer and --inline is not true, then a HTML page footer will be output. (default:--notoc_only)</p> </dd> 
<dt>--toc_tag</dt> 
<dd>--toc_tag <i>string</i> <p>If a ToC is to be included inline, this is the pattern which is used to match the tag where the ToC should be put. This can be a start-tag, an end-tag or a comment, but the &lt; should be left out; that is, if you want the ToC to be placed after the BODY tag, then give &quot;BODY&quot;. If you want a special comment tag to make where the ToC should go, then include the comment marks, for example: &quot;!--toc--&quot; (default:BODY)</p> </dd> 
<dt>--toc_tag_replace</dt> 
<dd>In conjunction with --toc_tag, this is a flag to say whether the given tag should be replaced, or if the ToC should be put after the tag. This can be useful if your toc_tag is a comment and you don't need it after you have the ToC in place. (default:false)</dd> 
<dt>--use_id</dt> 
<dd>Use id=&quot;<i>name</i>&quot; for anchors rather than &lt;a name=&quot;<i>name</i>&quot;&gt; anchors. However if an anchor already exists for a Significant Element, this won't make an ID for that particular element.</dd> 
<dt>--useorg</dt> 
<dd>Use pre-existing backup files as the input source; that is, files of the form <i>filename</i>.<i>bak</i> (see --bak).</dd>
</dl> <h2>FILE FORMATS</h2> <h3>Options Files</h3>
<p>Options can be given in files as well as on the command-line by using the --argfile <i>filename</i> option in the command-line. Also, the files ~/.hypertocrc and ./.hypertocrc are checked for options.</p>
<p>The format is as follows: Lines starting with # are comments. Lines enclosed in PoD markers are also comments. Blank lines are ignored. The options themselves should be given the way they would be on the command line, that is, the option name (<i>including</i> the --) followed by its value (if any).</p>
<p>For example:</p>

<pre>    # set the ToC to be three-level
    --toc_entry H1=1
    --toc_entry H2=2
    --toc_entry H3=3
    --toc_end H1=/H1
    --toc_end H2=/H2
    --toc_end H3=/H3
</pre>
<p>Option files can be nested, by giving an --argfile <i>filename</i> argument inside the option file, it will go and get that referred file as well.</p>
<p>See Getopt::ArgvFile for more information.</p> <h2>DETAILS</h2> <h3>Significant Elements</h3>
<p>Here are some examples of defining the significant elements for your Table of Contents.</p>
<p><i>Example of Default</i></p>
<p>The following reflects the default setting if nothing is explicitly specified:</p>

<pre>    --toc_entry &quot;H1=1&quot; --toc_end &quot;H1=/H1&quot; --toc_entry &quot;H2=2&quot; --toc_end &quot;H2=/H2&quot;
</pre>
<p>Or, if it was defined in one of the possible &quot;Options Files&quot;:</p>

<pre>    # default settings
    --toc_entry H1=1
    --toc_end H1=/H1
    --toc_entry H2=2
    --toc_end H2=/H2
</pre>
<p><i>Example of before/after</i></p>
<p>The following options make use of the before/after options:</p>

<pre>    # An options file that adds some formatting
    # make level 1 ToC entries &lt;strong&gt;
    --toc_entry H1=1
    --toc_end H1=/H1
    --toc_before H1=&lt;strong&gt;
    --toc_after H1=&lt;/strong&gt;
    # make level 2 ToC entries &lt;em&gt;
    --toc_entry H2=2
    --toc_end H2=/H2
    --toc_before H2=&lt;em&gt;
    --toc_after H2=&lt;/em&gt;
   
    # Make level 3 entries as is
    --toc_entry H3=3
    --toc_end H3=/H3
</pre>
<p><i>Example of custom end</i></p>
<p>The following options try to index definition terms:</p>

<pre>    # An options file that can work for Glossary type documents
    --toc_entry H1=1
    --toc_end H1=/H1
    --toc_entry H2=2
    --toc_end H2=/H2
    # Assumes document has a DD for each DT, otherwise ToC
    # will get entries with a lot of text.
    --toc_entry DT=3
    --toc_end DT=DD
    --toc_before DT=&lt;em&gt;
    --toc_after DT=&lt;/em&gt;
</pre> <h3>Formatting the ToC</h3>
<p>The --toc_entry etc. options give you control on how the ToC entries may look, but there are other options to affect the final appearance of the ToC file created.</p>
<p>With the --header option, the contents of the given file will be prepended before the generated ToC. This allows you to have introductory text, or any other text, before the ToC.</p>
<dl> 
<dt>Note:</dt> 
<dd>If you use the --header option, make sure the file specified contains the opening HTML tag, the HEAD element (containing the TITLE element), and the opening BODY tag. However, these tags/elements should not be in the header file if the --inline options is used. See &quot;Inlining the ToC&quot; for information on what the header file should contain for inlining the ToC.</dd>
</dl>
<p>With the --toc_label option, the contents of the given string will be prepended before the generated ToC (but after any text taken from a --header file).</p>
<p>With the --footer option, the contents of the file will be appended after the generated ToC.</p>
<dl> 
<dt>Note:</dt> 
<dd>If you use the -footer, make sure it includes the closing BODY and HTML tags (unless, of course, you are using the --inline option).</dd>
</dl>
<p>If the --header option is not specified, the appropriate starting HTML markup will be added, unless the --toc_only option is specified. If the --footer option is not specified, the appropriate closing HTML markup will be added, unless the --toc_only option is specified.</p>
<p>If you do not want/need to deal with header, and footer, files, then you are alloed to specify the title, --title option, of the ToC file; and it allows you to specify a heading, or label, to put before ToC entries' list, the --toc_label option. Both options have default values, see &quot;OPTIONS&quot; for more information on each option.</p>
<p>If you do not want HTML page tags to be supplied, and just want the ToC itself, then specify the --toc_only option. If there are no --header or --footer files, then this will simply output the contents of --toc_label and the ToC itself.</p> <h3>Inlining the ToC</h3>
<p>The ability to incorporate the ToC directly into an HTML document is supported via the --inline option.</p>
<p>Inlining will be done on the first file in the list of files processed, and will only be done if that file contains an opening tag matching the --toc_tag value.</p>
<p>If --overwrite is true, then the first file in the list will be overwritten, with the generated ToC inserted at the appropriate spot. Otherwise a modified version of the first file is output to either STDOUT or to the output file defined by the --outfile option.</p>
<p>The options --toc_tag and --toc_tag_replace are used to determine where and how the ToC is inserted into the output.</p>
<p><i>Example 1</i></p>

<pre>    # this is the default
    --toc_tag BODY --notoc_tag_replace
</pre>
<p>This will put the generated ToC after the BODY tag of the first file. If the --header option is specified, then the contents of the specified file are inserted after the BODY tag. If the --toc_label option is not empty, then the text specified by the --toc_label option is inserted. Then the ToC is inserted, and finally, if the --footer option is specified, it inserts the footer. Then the rest of the input file follows as it was before.</p>
<p><i>Example 2</i></p>

<pre>    --toc_tag '!--toc--' --toc_tag_replace
</pre>
<p>This will put the generated ToC after the first comment of the form &lt;!--toc--&gt;, and that comment will be replaced by the ToC (in the order <br/> --header <br/> --toc_label <br/> ToC <br/> --footer) followed by the rest of the input file.</p>
<dl> 
<dt>Note:</dt> 
<dd>The header file should not contain the beginning HTML tag and HEAD element since the HTML file being processed should already contain these tags/elements.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Create an inline ToC for one file</h3>
<pre>    hypertoc --inline --make_anchors --overwrite --make_toc index.html
</pre>
<p>This will create anchors in &quot;index.html&quot;, create a ToC with a heading of &quot;Table of Contents&quot; and place it after the BODY tag of &quot;index.html&quot;. The file index.html.org will contain the original index.html file, without ToC or anchors.</p> <h3>Create a ToC file from multiple files</h3>
<p>First, create the anchors.</p>

<pre>    hypertoc --make_anchors --overwrite index.html fred.html george.html
</pre>
<p>Then create the ToC</p>

<pre>    hypertoc --make_toc --outfile table.html index.html fred.html george.html
</pre> <h3>Create an inline ToC after the first heading of the first file</h3>
<pre>    hypertoc --make_anchors --inline --overwrite --make_toc --toc_tag /H1 \
    --notoc_tag_replace --toc_label &quot;&quot; index.html fred.html george.html
</pre>
<p>This will create anchors in the &quot;index.html&quot;, &quot;fred.html&quot; and &quot;george.html&quot; files, create a ToC with no header and place it after the first H1 header in &quot;index.html&quot; and back up the original files to &quot;index.html.org&quot;, &quot;fred.html.org&quot; and &quot;george.html.org&quot;</p> <h3>Create an inline ToC with custom elements</h3>
<pre>        hypertoc --quiet --make_anchors --bak &quot;&quot; --overwrite \
        --make_toc --inline --toc_label &quot;&quot; --toc_tag '!--toc--' \
        --toc_tag_replace \
        --toc_entry H2=1 --toc_entry H3=2 \
        --toc_end H2=/H2 --toc_end H3=/H3 myfile.html
</pre>
<p>This will create an inline ToC overwriting the original file, and replacing a &lt;!--toc--&gt; comment, and which takes H2 headers as level 1 and H3 headers as level 2. This can be useful where the .html file is generated by some other process, and you can then create the ToC as the last step.</p> <h3>Create a ToC with custom elements</h3>
<pre>    hypertoc --quiet --make_anchors --bak &quot;&quot; --overwrite \
    --toc_entry TITLE=1 --toc_end TITLE=/TITLE
    --toc_entry H2=2 --toc_entry H3=3 \
    --toc_end H2=/H2 --toc_end H3=/H3 \
    --make_toc --outfile index.html \
    mary.html fred.html george.html
</pre>
<p>This creates anchors at the H2 and H3 elements, and creates a ToC file called index.html, indexing on the TITLE, and the H2 and H3 elements.</p> <h3>Create a ToC with custom elements and options file</h3>
<p>Given an options file called 'custom.opt' as follows:</p>

<pre>    # Title, H2 and H3
    --toc_entry TITLE=1
    --toc_end TITLE=/TITLE
    --toc_entry H2=2
    --toc_end H2=/H2
    --toc_entry H3=3
    --toc_end H3=/H3
</pre>
<p>then the previous example can have shorter command lines as follows:</p>

<pre>    hypertoc --quiet --make_anchors --bak &quot;&quot; --overwrite \
    --argfile custom.opt --make_toc --outfile index.html mary.html fred.html george.html
</pre> <h2>NOTES</h2>
<ul> <li>hypertoc is smart enough to detect anchors inside significant elements. If the anchor defines the NAME attribute, hypertoc uses the value. Else, it adds its own NAME attribute to the anchor. If --use_id is true, then it likewise checks for and uses IDs.</li> <li>The TITLE element is treated specially if specified as a significant element. It is illegal to insert anchors (A) into TITLE elements. Therefore, hypertoc will actually link to the filename itself instead of the TITLE element of the document.</li> <li>hypertoc will ignore a significant element if it does not contain any non-whitespace characters. A warning message is generated if such a condition exists.</li> <li>If you have a sequence of significant elements that change in a slightly disordered fashion, such as H1 -&gt; H3 -&gt; H2 or even H2 -&gt; H1, though hypertoc deals with this to create a list which is still good HTML, if you are using an ordered list to that depth, then you will get strange numbering, as an extra list element will have been inserted to nest the elements at the correct level. <p>For example (H2 -&gt; H1 with --ol_num_levels=1):</p>  <pre>    1. 
        * My H2 Header
    2. My H1 Header
    </pre> <p>For example (H1 -&gt; H3 -&gt; H2 with --ol_num_levels=0 and H3 also being significant):</p>  <pre>    1. My H1 Header
        1. 
            1. My H3 Header
        2. My H2 Header
    2. My Second H1 Header
    </pre> <p>In cases such as this it may be better not to use the --ol option.</p> </li> <li>If one is not using --overwrite when generating anchors, then the command needs to be done in two passes, in order to give the correct filenames (the ones with the actual anchors in them) to the ToC generation part. Otherwise the ToC will have anchors pointing to files that don't have them.</li> <li>When using --inline, care needs to be taken if overwriting -- if one sets the ToC to be included after a given tag (such as the default BODY) then if one runs the command repeatedly one could get multiple ToCs in the same file, one after the other.</li>
</ul> <h2>CAVEATS</h2>
<ul> <li>Version 3.10 (and above) generates more verbose (SEO-friendly) anchors than prior versions. Thus anchors generated with earlier versions will not match version 3.10 anchors.</li> <li>Version 3.00 (and above) of hypertoc behaves somewhat differently than Version 2.x of hypertoc. It is now designed to do everything in one pass, and has dropped certain options: the --infile option is no longer used (all filenames are put at the end of the command); the --toc_file option no longer exists; use the --outfile option instead; the --tocmap option is no longer supported. <p>It now generates lower-case tags rather than upper-case ones.</p> </li> <li>hypertoc is not very efficient (memory and speed), and can be slow for large documents.</li> <li>Now that generation of anchors and of the ToC are done in one pass, even more memory is used than was the case before. This is more notable when processing multiple files, since all files are read into memory before processing them.</li> <li>Invalid markup will be generated if a significant element is contained inside of an anchor. For example:  <pre>    &lt;a name=&quot;foo&quot;&gt;&lt;h1&gt;The FOO command&lt;/h1&gt;&lt;/a&gt;
    </pre> <p>will be converted to (if h1 is a significant element),</p>  <pre>    &lt;a name=&quot;foo&quot;&gt;&lt;h1&gt;&lt;a name=&quot;The&quot;&gt;The&lt;/a&gt; FOO command&lt;/h1&gt;&lt;/a&gt;
    </pre> <p>which is illegal since anchors cannot be nested.</p> <p>It is better style to put anchor statements within the element to be anchored. For example, the following is preferred:</p>  <pre>    &lt;h1&gt;&lt;a name=&quot;foo&quot;&gt;The FOO command&lt;/a&gt;&lt;/h1&gt;
    </pre> <p>hypertoc will detect the &quot;foo&quot; NAME and use it.</p> <p>Even better is to use IDs:</p>  <pre>    &lt;h1 id=&quot;foo&quot;&gt;The FOO command&lt;/h1&gt;
    </pre> </li> <li>NAME attributes without quotes are not recognized.</li>
</ul> <h2>BUGS</h2>
<p>Tell me about them.</p> <h2>REQUIRES</h2>
<pre>    Getopt::Long
    Getopt::ArgvFile
    File::Basename
    Pod::Usage
    HTML::LinkList
    HTML::Entities
    HTML::GenToc
</pre> <h2>SCRIPT CATEGORIES</h2>
<p>Web</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>hypertoc looks in the HOME directory for config files.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>&quot;~/.hypertocrc&quot;</dt> 
<dd>User configuration file.</dd> 
<dt>&quot;.hypertocrc&quot;</dt> 
<dd>Configuration file in the current working directory; overrides options in &quot;~/.hypertocrc&quot; and is overridden by command-line options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b><a href="/docs/linux/man/1-htmltoc/">htmltoc</a></b>(1) HTML::GenToc Getopt::ArgvFile Getopt::Long</p> <h2>AUTHOR</h2>
<p>Kathryn Andersen http://www.katspace.org/tools/hypertoc/</p>
<p>Based on htmltoc by Earl Hood ehood AT medusa.acs.uci.edu</p>
<p>Contributions from Dan Dascalescu, &lt;http://dandascalescu.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1994-1997 Earl Hood, ehood AT medusa.acs.uci.edu Copyright (C) 2002-2008 Kathryn Andersen</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
