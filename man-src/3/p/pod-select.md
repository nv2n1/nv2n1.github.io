---
title: "Pod::Select(3)"
name: "pod-select"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-select/"
description: "Pod::Select, podselect() – extract selected sections of POD from input"
---

<p>Pod::Select, podselect() – extract selected sections of POD from input</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Select;
    ## Select all the POD sections for each file in @filelist
    ## and print the result on standard output.
    podselect(@filelist);
    ## Same as above, but write to tmp.out
    podselect({-output =&gt; "tmp.out"}, @filelist):
    ## Select from the given filelist, only those POD sections that are
    ## within a 1st level section named any of: NAME, SYNOPSIS, OPTIONS.
    podselect({-sections =&gt; ["NAME|SYNOPSIS", "OPTIONS"]}, @filelist):
    ## Select the "DESCRIPTION" section of the PODs from STDIN and write
    ## the result to STDERR.
    podselect({-output =&gt; "&gt;&amp;STDERR", -sections =&gt; ["DESCRIPTION"]}, \*STDIN);</code></pre><p>or</p><pre><code>    use Pod::Select;
    ## Create a parser object for selecting POD sections from the input
    $parser = new Pod::Select();
    ## Select all the POD sections for each file in @filelist
    ## and print the result to tmp.out.
    $parser-&gt;parse_from_file("&lt;&amp;STDIN", "tmp.out");
    ## Select from the given filelist, only those POD sections that are
    ## within a 1st level section named any of: NAME, SYNOPSIS, OPTIONS.
    $parser-&gt;select("NAME|SYNOPSIS", "OPTIONS");
    for (@filelist) { $parser-&gt;parse_from_file($_); }
    ## Select the "DESCRIPTION" and "SEE ALSO" sections of the PODs from
    ## STDIN and write the result to STDERR.
    $parser-&gt;select("DESCRIPTION");
    $parser-&gt;add_selection("SEE ALSO");
    $parser-&gt;parse_from_filehandle(\*STDIN, \*STDERR);</code></pre><h2>REQUIRES</h2>
<p>perl5.005, Pod::Parser, Exporter, Carp</p> <h2>EXPORTS</h2>
<p><b>podselect()</b></p> <h2>DESCRIPTION</h2>
<p><b>NOTE: This module is considered legacy; modern Perl releases (5.31.1 and</b> <b>higher) are going to remove Pod-Parser from core and use Pod::Simple</b> <b>for all things POD.</b></p>
<p><b>podselect()</b> is a function which will extract specified sections of pod documentation from an input stream. This ability is provided by the <b>Pod::Select</b> module which is a subclass of <b>Pod::Parser</b>. <b>Pod::Select</b> provides a method named <b>select()</b> to specify the set of POD sections to select for processing/printing. <b>podselect()</b> merely creates a <b>Pod::Select</b> object and then invokes the <b>podselect()</b> followed by <b>parse_from_file()</b>.</p> <h2>SECTION SPECIFICATIONS</h2>
<p><b>podselect()</b> and <b>Pod::Select::select()</b> may be given one or more &quot;section specifications&quot; to restrict the text processed to only the desired set of sections and their corresponding subsections. A section specification is a string containing one or more Perl-style regular expressions separated by forward slashes (&quot;/&quot;). If you need to use a forward slash literally within a section title you can escape it with a backslash (&quot;\/&quot;).</p>
<p>The formal syntax of a section specification is:</p>
<dl> 
<dt>•</dt> 
<dd><i>head1-title-regex</i>/<i>head2-title-regex</i>/...</dd>
</dl>
<p>Any omitted or empty regular expressions will default to &quot;.*&quot;. Please note that each regular expression given is implicitly anchored by adding &quot;^&quot; and &quot;$&quot; to the beginning and end. Also, if a given regular expression starts with a &quot;!&quot; character, then the expression is <i>negated</i> (so &quot;!foo&quot; would match anything <i>except</i> &quot;foo&quot;).</p>
<p>Some example section specifications follow.</p>
<ul> <li>Match the &quot;NAME&quot; and &quot;SYNOPSIS&quot; sections and all of their subsections: <p>&quot;NAME|SYNOPSIS&quot;</p> </li> <li>Match only the &quot;Question&quot; and &quot;Answer&quot; subsections of the &quot;DESCRIPTION&quot; section: <p>&quot;DESCRIPTION/Question|Answer&quot;</p> </li> <li>Match the &quot;Comments&quot; subsection of <i>all</i> sections: <p>&quot;/Comments&quot;</p> </li> <li>Match all subsections of &quot;DESCRIPTION&quot; <i>except</i> for &quot;Comments&quot;: <p>&quot;DESCRIPTION/!Comments&quot;</p> </li> <li>Match the &quot;DESCRIPTION&quot; section but do <i>not</i> match any of its subsections: <p>&quot;DESCRIPTION/!.+&quot;</p> </li> <li>Match all top level sections but none of their subsections: <p>&quot;/!.+&quot;</p> </li>
</ul> <h2>OBJECT METHODS</h2>
<p>The following methods are provided in this module. Each one takes a reference to the object itself as an implicit first parameter.</p> <h2><b>curr_headings()</b></h2>
<pre>            ($head1, $head2, $head3, ...) = $parser-&gt;curr_headings();
            $head1 = $parser-&gt;curr_headings(1);
</pre>
<p>This method returns a list of the currently active section headings and subheadings in the document being parsed. The list of headings returned corresponds to the most recently parsed paragraph of the input.</p>
<p>If an argument is given, it must correspond to the desired section heading number, in which case only the specified section heading is returned. If there is no current section heading at the specified level, then &quot;undef&quot; is returned.</p> <h2><b>select()</b></h2>
<pre>            $parser-&gt;select($section_spec1,$section_spec2,...);
</pre>
<p>This method is used to select the particular sections and subsections of POD documentation that are to be printed and/or processed. The existing set of selected sections is <i>replaced</i> with the given set of sections. See <b>add_selection()</b> for adding to the current set of selected sections.</p>
<p>Each of the $section_spec arguments should be a section specification as described in &quot;SECTION SPECIFICATIONS&quot;. The section specifications are parsed by this method and the resulting regular expressions are stored in the invoking object.</p>
<p>If no $section_spec arguments are given, then the existing set of selected sections is cleared out (which means &quot;all&quot; sections will be processed).</p>
<p>This method should <i>not</i> normally be overridden by subclasses.</p> <h2><b>add_selection()</b></h2>
<pre>            $parser-&gt;add_selection($section_spec1,$section_spec2,...);
</pre>
<p>This method is used to add to the currently selected sections and subsections of POD documentation that are to be printed and/or processed. See &lt;<b>select()</b>&gt; for replacing the currently selected sections.</p>
<p>Each of the $section_spec arguments should be a section specification as described in &quot;SECTION SPECIFICATIONS&quot;. The section specifications are parsed by this method and the resulting regular expressions are stored in the invoking object.</p>
<p>This method should <i>not</i> normally be overridden by subclasses.</p> <h2><b>clear_selections()</b></h2>
<pre>            $parser-&gt;clear_selections();
</pre>
<p>This method takes no arguments, it has the exact same effect as invoking &lt;<b>select()</b>&gt; with no arguments.</p> <h2><b>match_section()</b></h2>
<pre>            $boolean = $parser-&gt;match_section($heading1,$heading2,...);
</pre>
<p>Returns a value of true if the given section and subsection heading titles match any of the currently selected section specifications in effect from prior calls to <b>select()</b> and <b>add_selection()</b> (or if there are no explicitly selected/deselected sections).</p>
<p>The arguments $heading1, $heading2, etc. are the heading titles of the corresponding sections, subsections, etc. to try and match. If $headingN is omitted then it defaults to the current corresponding section heading title in the input.</p>
<p>This method should <i>not</i> normally be overridden by subclasses.</p> <h2><b>is_selected()</b></h2>
<pre>            $boolean = $parser-&gt;is_selected($paragraph);
</pre>
<p>This method is used to determine if the block of text given in $paragraph falls within the currently selected set of POD sections and subsections to be printed or processed. This method is also responsible for keeping track of the current input section and subsections. It is assumed that $paragraph is the most recently read (but not yet processed) input paragraph.</p>
<p>The value returned will be true if the $paragraph and the rest of the text in the same section as $paragraph should be selected (included) for processing; otherwise a false value is returned.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>The following functions are exported by this module. Please note that these are functions (not methods) and therefore &quot;do not&quot; take an implicit first argument.</p> <h2><b>podselect()</b></h2>
<pre>            podselect(\%options,@filelist);
</pre>
<p><b>podselect</b> will print the raw (untranslated) POD paragraphs of all POD sections in the given input files specified by @filelist according to the options given in &quot;\%options&quot;.</p>
<p>If any argument to <b>podselect</b> is a reference to a hash (associative array) then the values with the following keys are processed as follows:</p>
<dl> 
<dt><b>-output</b></dt> 
<dd>A string corresponding to the desired output file (or &quot;&gt;&amp;STDOUT&quot; or &quot;&gt;&amp;STDERR&quot;), or a filehandle to write on. The default is to use standard output.</dd> 
<dt><b>-sections</b></dt> 
<dd>A reference to an array of sections specifications (as described in &quot;SECTION SPECIFICATIONS&quot;) which indicate the desired set of POD sections and subsections to be selected from input. If no section specifications are given, then all sections of the PODs are used.</dd>
</dl>
<p>All other arguments are optional and should correspond to filehandles to read from or the names of input files containing POD sections. A file name of &quot;&quot;, &quot;-&quot; or &quot;&lt;&amp;STDIN&quot; will be interpreted to mean standard input (which is the default if no arguments are given).</p> <h2>PRIVATE METHODS AND DATA</h2>
<p><b>Pod::Select</b> makes uses a number of internal methods and data fields which clients should not need to see or use. For the sake of avoiding name collisions with client data and methods, these methods and fields are briefly discussed here. Determined hackers may obtain further information about them by reading the <b>Pod::Select</b> source code.</p>
<p>Private data fields are stored in the hash-object whose reference is returned by the <b>new()</b> constructor for this class. The names of all private methods and data-fields used by <b>Pod::Select</b> begin with a prefix of &quot;_&quot; and match the regular expression &quot;/^_\w+$/&quot;.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt;</p>
<p>Based on code for <b>pod2text</b> written by Tom Christiansen &lt;tchrist@mox.perl.com&gt;</p>
<p><b>Pod::Select</b> is part of the Pod::Parser distribution.</p>
