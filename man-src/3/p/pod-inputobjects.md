---
title: "Pod::InputObjects(3)"
name: "pod-inputobjects"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-inputobjects/"
description: "Pod::InputObjects – objects representing POD input paragraphs, commands, etc."
---

<p>Pod::InputObjects – objects representing POD input paragraphs, commands, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::InputObjects;</code></pre><h2>REQUIRES</h2>
<p>perl5.004, Carp</p> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>DESCRIPTION</h2>
<p><b>NOTE: This module is considered legacy; modern Perl releases (5.31.1 and</b> <b>higher) are going to remove Pod-Parser from core and use Pod::Simple</b> <b>for all things POD.</b></p>
<p>This module defines some basic input objects used by <b>Pod::Parser</b> when reading and parsing POD text from an input source. The following objects are defined:</p>
<dl> 
<dt>package <b>Pod::Paragraph</b></dt> 
<dd>An object corresponding to a paragraph of POD input text. It may be a plain paragraph, a verbatim paragraph, or a command paragraph (see perlpod).</dd> 
<dt>package <b>Pod::InteriorSequence</b></dt> 
<dd>An object corresponding to an interior sequence command from the POD input text (see perlpod).</dd> 
<dt>package <b>Pod::ParseTree</b></dt> 
<dd>An object corresponding to a tree of parsed POD text. Each &quot;node&quot; in a parse-tree (or <i>ptree</i>) is either a text-string or a reference to a <b>Pod::InteriorSequence</b> object. The nodes appear in the parse-tree in the order in which they were parsed from left-to-right.</dd>
</dl>
<p>Each of these input objects are described in further detail in the sections which follow.</p> <h2><b>Pod::Paragraph</b></h2>
<p>An object representing a paragraph of POD input text. It has the following methods/attributes:</p> <h3>Pod::Paragraph-&gt;<b>new()</b></h3>
<pre>        my $pod_para1 = Pod::Paragraph-&gt;new(-text =&gt; $text);
        my $pod_para2 = Pod::Paragraph-&gt;new(-name =&gt; $cmd,
                                            -text =&gt; $text);
        my $pod_para3 = new Pod::Paragraph(-text =&gt; $text);
        my $pod_para4 = new Pod::Paragraph(-name =&gt; $cmd,
                                           -text =&gt; $text);
        my $pod_para5 = Pod::Paragraph-&gt;new(-name =&gt; $cmd,
                                            -text =&gt; $text,
                                            -file =&gt; $filename,
                                            -line =&gt; $line_number);
</pre>
<p>This is a class method that constructs a &quot;Pod::Paragraph&quot; object and returns a reference to the new paragraph object. It may be given one or two keyword arguments. The &quot;-text&quot; keyword indicates the corresponding text of the POD paragraph. The &quot;-name&quot; keyword indicates the name of the corresponding POD command, such as &quot;head1&quot; or &quot;item&quot; (it should <i>not</i> contain the &quot;=&quot; prefix); this is needed only if the POD paragraph corresponds to a command paragraph. The &quot;-file&quot; and &quot;-line&quot; keywords indicate the filename and line number corresponding to the beginning of the paragraph</p> <h3>$pod_para-&gt;<b>cmd_name()</b></h3>
<pre>        my $para_cmd = $pod_para-&gt;cmd_name();
</pre>
<p>If this paragraph is a command paragraph, then this method will return the name of the command (<i>without</i> any leading &quot;=&quot; prefix).</p> <h3>$pod_para-&gt;<b>text()</b></h3>
<pre>        my $para_text = $pod_para-&gt;text();
</pre>
<p>This method will return the corresponding text of the paragraph.</p> <h3>$pod_para-&gt;<b>raw_text()</b></h3>
<pre>        my $raw_pod_para = $pod_para-&gt;raw_text();
</pre>
<p>This method will return the <i>raw</i> text of the POD paragraph, exactly as it appeared in the input.</p> <h3>$pod_para-&gt;<b>cmd_prefix()</b></h3>
<pre>        my $prefix = $pod_para-&gt;cmd_prefix();
</pre>
<p>If this paragraph is a command paragraph, then this method will return the prefix used to denote the command (which should be the string &quot;=&quot; or &quot;==&quot;).</p> <h3>$pod_para-&gt;<b>cmd_separator()</b></h3>
<pre>        my $separator = $pod_para-&gt;cmd_separator();
</pre>
<p>If this paragraph is a command paragraph, then this method will return the text used to separate the command name from the rest of the paragraph (if any).</p> <h3>$pod_para-&gt;<b>parse_tree()</b></h3>
<pre>        my $ptree = $pod_parser-&gt;parse_text( $pod_para-&gt;text() );
        $pod_para-&gt;parse_tree( $ptree );
        $ptree = $pod_para-&gt;parse_tree();
</pre>
<p>This method will get/set the corresponding parse-tree of the paragraph's text.</p> <h3>$pod_para-&gt;<b>file_line()</b></h3>
<pre>        my ($filename, $line_number) = $pod_para-&gt;file_line();
        my $position = $pod_para-&gt;file_line();
</pre>
<p>Returns the current filename and line number for the paragraph object. If called in a list context, it returns a list of two elements: first the filename, then the line number. If called in a scalar context, it returns a string containing the filename, followed by a colon (':'), followed by the line number.</p> <h2><b>Pod::InteriorSequence</b></h2>
<p>An object representing a POD interior sequence command. It has the following methods/attributes:</p> <h3>Pod::InteriorSequence-&gt;<b>new()</b></h3>
<pre>        my $pod_seq1 = Pod::InteriorSequence-&gt;new(-name =&gt; $cmd
                                                  -ldelim =&gt; $delimiter);
        my $pod_seq2 = new Pod::InteriorSequence(-name =&gt; $cmd,
                                                 -ldelim =&gt; $delimiter);
        my $pod_seq3 = new Pod::InteriorSequence(-name =&gt; $cmd,
                                                 -ldelim =&gt; $delimiter,
                                                 -file =&gt; $filename,
                                                 -line =&gt; $line_number);
        my $pod_seq4 = new Pod::InteriorSequence(-name =&gt; $cmd, $ptree);
        my $pod_seq5 = new Pod::InteriorSequence($cmd, $ptree);
</pre>
<p>This is a class method that constructs a &quot;Pod::InteriorSequence&quot; object and returns a reference to the new interior sequence object. It should be given two keyword arguments. The &quot;-ldelim&quot; keyword indicates the corresponding left-delimiter of the interior sequence (e.g. '&lt;'). The &quot;-name&quot; keyword indicates the name of the corresponding interior sequence command, such as &quot;I&quot; or &quot;B&quot; or &quot;C&quot;. The &quot;-file&quot; and &quot;-line&quot; keywords indicate the filename and line number corresponding to the beginning of the interior sequence. If the $ptree argument is given, it must be the last argument, and it must be either string, or else an array-ref suitable for passing to <b>Pod::ParseTree::new</b> (or it may be a reference to a Pod::ParseTree object).</p> <h3>$pod_seq-&gt;<b>cmd_name()</b></h3>
<pre>        my $seq_cmd = $pod_seq-&gt;cmd_name();
</pre>
<p>The name of the interior sequence command.</p> <h3>$pod_seq-&gt;<b>prepend()</b></h3>
<pre>        $pod_seq-&gt;prepend($text);
        $pod_seq1-&gt;prepend($pod_seq2);
</pre>
<p>Prepends the given string or parse-tree or sequence object to the parse-tree of this interior sequence.</p> <h3>$pod_seq-&gt;<b>append()</b></h3>
<pre>        $pod_seq-&gt;append($text);
        $pod_seq1-&gt;append($pod_seq2);
</pre>
<p>Appends the given string or parse-tree or sequence object to the parse-tree of this interior sequence.</p> <h3>$pod_seq-&gt;<b>nested()</b></h3>
<pre>        $outer_seq = $pod_seq-&gt;nested || print &quot;not nested&quot;;
</pre>
<p>If this interior sequence is nested inside of another interior sequence, then the outer/parent sequence that contains it is returned. Otherwise &quot;undef&quot; is returned.</p> <h3>$pod_seq-&gt;<b>raw_text()</b></h3>
<pre>        my $seq_raw_text = $pod_seq-&gt;raw_text();
</pre>
<p>This method will return the <i>raw</i> text of the POD interior sequence, exactly as it appeared in the input.</p> <h3>$pod_seq-&gt;<b>left_delimiter()</b></h3>
<pre>        my $ldelim = $pod_seq-&gt;left_delimiter();
</pre>
<p>The leftmost delimiter beginning the argument text to the interior sequence (should be &quot;&lt;&quot;).</p> <h3>$pod_seq-&gt;<b>right_delimiter()</b></h3>
<p>The rightmost delimiter beginning the argument text to the interior sequence (should be &quot;&gt;&quot;).</p> <h3>$pod_seq-&gt;<b>parse_tree()</b></h3>
<pre>        my $ptree = $pod_parser-&gt;parse_text($paragraph_text);
        $pod_seq-&gt;parse_tree( $ptree );
        $ptree = $pod_seq-&gt;parse_tree();
</pre>
<p>This method will get/set the corresponding parse-tree of the interior sequence's text.</p> <h3>$pod_seq-&gt;<b>file_line()</b></h3>
<pre>        my ($filename, $line_number) = $pod_seq-&gt;file_line();
        my $position = $pod_seq-&gt;file_line();
</pre>
<p>Returns the current filename and line number for the interior sequence object. If called in a list context, it returns a list of two elements: first the filename, then the line number. If called in a scalar context, it returns a string containing the filename, followed by a colon (':'), followed by the line number.</p> <h3>Pod::InteriorSequence::<b>DESTROY()</b></h3>
<p>This method performs any necessary cleanup for the interior-sequence. If you override this method then it is <b>imperative</b> that you invoke the parent method from within your own method, otherwise <i>interior-sequence storage will not be reclaimed upon destruction!</i></p> <h2><b>Pod::ParseTree</b></h2>
<p>This object corresponds to a tree of parsed POD text. As POD text is scanned from left to right, it is parsed into an ordered list of text-strings and <b>Pod::InteriorSequence</b> objects (in order of appearance). A <b>Pod::ParseTree</b> object corresponds to this list of strings and sequences. Each interior sequence in the parse-tree may itself contain a parse-tree (since interior sequences may be nested).</p> <h3>Pod::ParseTree-&gt;<b>new()</b></h3>
<pre>        my $ptree1 = Pod::ParseTree-&gt;new;
        my $ptree2 = new Pod::ParseTree;
        my $ptree4 = Pod::ParseTree-&gt;new($array_ref);
        my $ptree3 = new Pod::ParseTree($array_ref);
</pre>
<p>This is a class method that constructs a &quot;Pod::Parse_tree&quot; object and returns a reference to the new parse-tree. If a single-argument is given, it must be a reference to an array, and is used to initialize the root (top) of the parse tree.</p> <h3>$ptree-&gt;<b>top()</b></h3>
<pre>        my $top_node = $ptree-&gt;top();
        $ptree-&gt;top( $top_node );
        $ptree-&gt;top( @children );
</pre>
<p>This method gets/sets the top node of the parse-tree. If no arguments are given, it returns the topmost node in the tree (the root), which is also a <b>Pod::ParseTree</b>. If it is given a single argument that is a reference, then the reference is assumed to a parse-tree and becomes the new top node. Otherwise, if arguments are given, they are treated as the new list of children for the top node.</p> <h3>$ptree-&gt;<b>children()</b></h3>
<p>This method gets/sets the children of the top node in the parse-tree. If no arguments are given, it returns the list (array) of children (each of which should be either a string or a <b>Pod::InteriorSequence</b>. Otherwise, if arguments are given, they are treated as the new list of children for the top node.</p> <h3>$ptree-&gt;<b>prepend()</b></h3>
<p>This method prepends the given text or parse-tree to the current parse-tree. If the first item on the parse-tree is text and the argument is also text, then the text is prepended to the first item (not added as a separate string). Otherwise the argument is added as a new string or parse-tree <i>before</i> the current one.</p> <h3>$ptree-&gt;<b>append()</b></h3>
<p>This method appends the given text or parse-tree to the current parse-tree. If the last item on the parse-tree is text and the argument is also text, then the text is appended to the last item (not added as a separate string). Otherwise the argument is added as a new string or parse-tree <i>after</i> the current one.</p> <h3>$ptree-&gt;<b>raw_text()</b></h3>
<pre>        my $ptree_raw_text = $ptree-&gt;raw_text();
</pre>
<p>This method will return the <i>raw</i> text of the POD parse-tree exactly as it appeared in the input.</p> <h3>Pod::ParseTree::<b>DESTROY()</b></h3>
<p>This method performs any necessary cleanup for the parse-tree. If you override this method then it is <b>imperative</b> that you invoke the parent method from within your own method, otherwise <i>parse-tree storage will not be reclaimed upon destruction!</i></p> <h2>SEE ALSO</h2>
<p><b>Pod::InputObjects</b> is part of the Pod::Parser distribution.</p>
<p>See Pod::Parser, Pod::Select</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt;</p>
