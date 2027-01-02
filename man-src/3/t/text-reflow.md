---
title: "Text::Reflow(3)"
name: "text-reflow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-reflow/"
description: "Text::Reflow – Perl module for reflowing text files using Knuth's paragraphing algorithm."
---

<p>Text::Reflow – Perl module for reflowing text files using Knuth's paragraphing algorithm.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Text::Reflow qw(reflow_file reflow_string reflow_array);
        reflow_file($infile, $outfile, key =&gt; value, ...);
        $output = reflow_string($input, key =&gt; value, ...);
        $output = reflow_array(\@input, key =&gt; value, ...);</code></pre><h2>DESCRIPTION</h2>
<p>These routines will reflow the paragraphs in the given file, filehandle, string or array using Knuth's paragraphing algorithm (as used in TeX) to pick &quot;good&quot; places to break the lines.</p>
<p>Each routine takes ascii text data with paragraphs separated by blank lines and reflows the paragraphs. If two or more lines in a row are &quot;indented&quot; then they are assumed to be a quoted poem and are passed through unchanged (but see below)</p>
<p>The reflow algorithm tries to keep the lines the same length but also tries to break at punctuation, and avoid breaking within a proper name or after certain <i>connectives</i> (&quot;a&quot;, &quot;the&quot;, etc.). The result is a file with a more &quot;ragged&quot; right margin than is produced by &quot;fmt&quot; or &quot;Text::Wrap&quot; but it is easier to read since fewer phrases are broken across line breaks.</p>
<p>For &quot;reflow_file&quot;, if $infile is the empty string, then the input is taken from STDIN and if $outfile is the empty string, the output is written to STDOUT. Otherwise, $infile and $outfile may be a string, a FileHandle reference or a FileHandle glob.</p>
<p>A typical invocation is:</p>

<pre>        reflow_file(&quot;myfile&quot;, &quot;&quot;);
</pre>
<p>which reflows the whole of <i>myfile</i> and prints the result to STDOUT.</p> <h3>KEYWORD OPTIONS</h3>
<p>The behaviour of Reflow can be adjusted by setting various keyword options. These can be set globally by referencing the appropriate variable in the Text::Reflow package, for example:</p>

<pre>        $Text::Reflow::maximum = 80;
        $Text::Reflow::optimum = 75;
</pre>
<p>will set the maximum line length to 80 characters and the optimum line length to 75 characters for all subsequent reflow operations. Or they can be passed to a reflow_ function as a keyword parameter, for example:</p>

<pre>        $out = reflow_string($in, maximum =&gt; 80, optimum =&gt; 75);
</pre>
<p>in which case the new options only apply to this call.</p>
<p>The following options are currently implemented, with their default values:</p>
<dl> 
<dt>optimum =&gt; [65]</dt> 
<dd>The optimum line length in characters. This can be either a number or a reference to an array of numbers: in the latter case, each optimal line length is tried in turn for each paragraph, and the one which leads to the best overall paragraph is chosen. This results in less ragged paragraphs, but some paragraphs will be wider or narrower overall than others.</dd> 
<dt>maximum =&gt; 75</dt> 
<dd>The maximum allowed line length.</dd> 
<dt>indent =&gt; &quot;&quot;</dt> 
<dd>Each line of output has this string prepended. &quot;indent =&gt; string&quot; is equivalent to &quot;indent1 =&gt; string, indent2 =&gt; string&quot;.</dd> 
<dt>indent1 =&gt; &quot;&quot;</dt> 
<dd>A string which is used to indent the first line in any paragraph.</dd> 
<dt>indent2 =&gt; &quot;&quot;</dt> 
<dd>A string which is used to indent the second and subsequent line in any paragraph.</dd> 
<dt>quote =&gt; &quot;&quot;</dt> 
<dd>Characters to strip from the beginning of a line before processing. To reflow a quoted email message and then restore the quotes you might want to use  <pre>        quote =&gt; &quot;&gt; &quot;, indent =&gt; &quot;&gt; &quot;
    </pre> </dd> 
<dt>skipto =&gt; &quot;&quot;</dt> 
<dd>Skip to the first line starting with the given pattern before starting to reflow. This is useful for skipping Project Gutenberg headers or contents tables.</dd> 
<dt>skipindented =&gt; 2</dt> 
<dd>If &quot;skipindented&quot; = 0 then all indented lines are flowed in with the surrounding paragraph. If &quot;skipindented&quot; = 1 then any indented line will not be reflowed. If &quot;skipindented&quot; = 2 then any two or more adjacent indented lines will not be reflowed. The purpose of the default value is to allow poetry to pass through unchanged, but not to allow a paragraph indentation from preventing the first line of the paragraph from being reflowed.</dd> 
<dt>noreflow =&gt; &quot;&quot;</dt> 
<dd>A pattern to indicate that certain lines should not be reflowed. For example, a table of contents might have a line of dots. The option:  <pre>        noreflow =&gt; '(\.\s*){4}\.'
    </pre> <p>will not reflow any lines containing five or more consecutive dots.</p> </dd> 
<dt>frenchspacing =&gt; 'n'</dt> 
<dd>Normally two spaces are put at the end of a sentence or a clause. The &quot;frenchspacing&quot; option (taken from the TeX macro of the same name) disables this feature.</dd> 
<dt>oneparagraph =&gt; 'n'</dt> 
<dd>Set this to 'y' if you want the whole input to be flowed into a single paragraph, ignoring blank lines in the input.</dd> 
<dt>semantic =&gt; 30</dt> 
<dd>This parameter indicates the extent to which semantic factors matter (breaking on punctuation, avoiding a break within a clause etc.). Set this to zero to minimise the raggedness of the right margin, at the expense of readability.</dd> 
<dt>namebreak =&gt; 10</dt> 
<dd>Penalty for splitting up a name</dd> 
<dt>sentence =&gt; 20</dt> 
<dd>Penalty for sentence widows and orphans (ie splitting a line immediately after the first word in a sentence, or before the last word in a sentence)</dd> 
<dt>independent =&gt; 10</dt> 
<dd>Penalty for independent clause widows and orphans.</dd> 
<dt>dependent =&gt; 6</dt> 
<dd>Penalty for dependent clause widows and orphans.</dd> 
<dt>shortlast =&gt; 5</dt> 
<dd>Penalty for a short last line in a paragraph (one or two words).</dd> 
<dt>connpenalty =&gt; 1</dt> 
<dd>Multiplier for the &quot;negative penalty&quot; for breaking at a connective. In other words, increasing this value makes connectives an even more attractive place to break a line.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Original &quot;reflow&quot; perl script written by Michael Larsen, larsen@edu.upenn.math.</p>
<p>Modified, enhanced and converted to a perl module with XSUB by Martin Ward, martin@gkc.org.uk</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
<p>See &quot;TeX the Program&quot; by Donald Knuth for a description of the algorithm used.</p>
