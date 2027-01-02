---
title: "yodlverbinsert(1)"
name: "yodlverbinsert"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yodlverbinsert/"
description: "yodlverbinsert – Generate verb-sections from parts of a file"
---

<p>yodlverbinsert – Generate verb-sections from parts of a file</p> <h2>SYNOPSIS</h2>
<pre><code>yodlverbinsert [OPTIONS] [marker] file</code></pre><h2>DESCRIPTION</h2>
<p><b>Verbinsert</b> is a simple <b>C++</b> support program that is used for generating <i>verb()</i>-sections in <b>Yodl</b> files using sections of existing files. The files from which sections are included are usually <b>C</b> or <b>Cpp</b> source files, accepting either <i>//</i> or <i>/*</i>-style comment. See the <b>EXAMPLES</b> section for illustrations.</p>
<p><b>Verbinsert</b> offers the possibility to indent both the initial <i>verb</i>-statement and the inserted file contents. Furthermore, an additional empty line may be inserted before the first line that is actually inserted.</p>
<p>Blank lines at the beginning and end of files are ignored.</p>
<dl> 
<dt>o</dt> 
<dd><i>marker</i> <br/> The argument <i>marker</i> must start in <i>file</i>’s first column en must either start as a standard <b>C</b> or <b>C++</b> comment: <i>//</i> or <i>/*</i> must be used. Following that, the remainder of the argument is used as a label, e.g., <i>//label</i>, <i>/*label*/</i>. Except for the first two characters and their locations, and the last two characters of a <b>C</b>-style marker, no special restrictions are imposed upon the label-names. A labeled section ends at the next <i>//=</i> (for labels starting with <i>//</i>) or at the next <i>/**/</i> (for labels starting with <i>/*</i>). Like the markers, the end-markers must also start in the first columns of lines.</dd> 
 
<dd>Alternatively, pairs of <i>//+label</i>, or <i>/*+label*/</i> can be used. For such markers, copying starts at the first line following the first occurrence of the label, and ends when the label is encountered again. When these markers are used any additionally encountered marker-line is simply ignored, and not written to the output stream. This allows labeled sections to be nested.</dd> 
<dt>o</dt> 
<dd><i>file</i> <br/> The argument <i>file</i> must be an existing file.  </dd>
</dl>
<p><b>Verbinsert</b> writes its selected section to its standard output stream.</p>
<p>When files contain identical marker sections then the contents of each of these marker sections is included in the generated <i>verb</i>-section. This allows the inclusion of non-consecutive lines of source files in a <i>verb</i> section.</p> <h2>OPTIONS</h2>
<p>The default values of options are listed with each of the options between square brackets. The defaults were chosen so that <b>yodlverbinsert</b> performs the behavior of an earlier version of this program, which was not distributed with <b>Yodl</b>.</p>
<dl> 
<dt>o</dt> 
<dd><b>-a</b> <br/> Process all lines of <i>file</i> (except initial and trailing blank lines). The argument <i>marker</i> must not be specified.</dd> 
<dt>o</dt> 
<dd><b>-A</b> <br/> Same as the <i>-a</i> option, but ignoring all lines that can be considered <i>yodlverbinsert</i> (end) marker-lines.</dd> 
<dt>o</dt> 
<dd><b>-k</b> <br/> Keep the newlines after <pre> and before </pre> . These newlines result in extra empty lines before the first and after the last source code lines. Starting with version 4.02.00 these lines are removed by default.</dd> 
<dt>o</dt> 
<dd><b>-n</b> <br/> Immediately following the indentation: lines are prefixed by numbers, occupying 2 columns, followed by a colon and a blank.</dd> 
<dt>o</dt> 
<dd><b>-N</b> <br/> Do not write a newline immediately following <i>verb</i>-statement’s open-parenthesis. By default it is written, causing an additional line to be inserted before the first line that’s actually inserted from a file.</dd> 
<dt>o</dt> 
<dd><b>-s</b> <i>nSpaces</i> [0] <br/> start each line that is written into the <i>verb</i>-section with <i>nSpaces</i> additional blanks.</dd> 
<dt>o</dt> 
<dd><b>-S</b> <i>nSpaces</i> [8] <br/> prefix the <i>verb</i> of the <i>verb</i>-section by <i>nSpaces</i> additional blanks.</dd> 
<dt>o</dt> 
<dd><b>-t</b> <i>nTabs</i> [0] <br/> start each line that is written into the <i>verb</i>-section with <i>nTabs</i> additional tab characters. If both <i>-s</i> and <i>-t</i> are specified, the tabs are inserted first.</dd> 
<dt>o</dt> 
<dd><b>-T</b> <i>nTabs</i> [0] <br/> prefix the <i>verb</i> of the <i>verb</i>-section by <i>nTabs</i> additional tab characters. If both <i>-S</i> and <i>-T</i> are specified, the tabs are inserted first.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Assume the file <i>demo</i> contains the following text:</p>
<pre>preceding text
//+nest
//one
one 1
//=
/*two*/
    two
/**/
//+nest
trailing text
    </pre>

<p>Then the following commands write the shown output to the program’s standard output:</p>
<dl> 
<dt>o</dt> 
<dd><i>yodlverbinsert //one demo</i> <br/> <pre>        verb(
one 1
)
    </pre> </dd> 
<dt>o</dt> 
<dd><i>yodlverbinsert -N //one demo</i> <br/> <pre>        verb(one 1
)
    </pre> </dd> 
<dt>o</dt> 
<dd><i>yodlverbinsert -n -s4 ’/*two*/’ demo</i> <br/> <pre>        verb(
        1: two
)
    </pre>  </dd> 
<dt>o</dt> 
<dd><i>yodlverbinsert -n //+nest’ demo</i> <br/> <pre>        verb(
 1: one 1
 2:
 3:
 4:
 5:     two
)
    </pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
