---

title: "pygmentize(1)"
name: "pygmentize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pygmentize/"
description: "pygmentize – highlights the input file"
---

<p>pygmentize – highlights the input file</p>
 <h2>SYNOPSIS</h2>
<pre><code>pygmentize
    [-l &lt;lexer&gt; | -g] [-F &lt;filter&gt;[:&lt;options&gt;]] [-f &lt;formatter&gt;]
    [-O &lt;options&gt;] [-P &lt;option=value&gt;] [-o &lt;outfile&gt;] [&lt;infile&gt;]
  
  pygmentize
    -S &lt;style&gt; -f &lt;formatter&gt; [-a &lt;arg&gt;] [-O &lt;options&gt;] [-P &lt;option=value&gt;]
  
  pygmentize -L [&lt;which&gt; ...]
  
  pygmentize -N &lt;filename&gt;
  
  pygmentize -C
  
  pygmentize
    -H &lt;type&gt; &lt;name&gt;
  
  pygmentize -h | -V</code></pre><h2>DESCRIPTION</h2>
<p>Pygments is a generic syntax highlighter for general use in all kinds of software such as forum systems, wikis or other applications that need to prettify source code.</p>
<p>Its highlights are: <br/> * a wide range of common languages and markup formats is supported <br/> * special attention is paid to details, increasing quality by a fair amount <br/> * support for new languages and formats are added easily <br/> * a number of output formats, presently HTML, LaTeX and ANSI sequences <br/> * it is usable as a command-line tool and as a library <br/> * ... and it highlights even Brainfuck!</p>
<p><b>pygmentize</b> is a command that uses Pygments to highlight the input file and write the result to <i>&lt;outfile&gt;</i>. If no <i>&lt;infile&gt;</i> is given, stdin is used.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-l <i>&lt;lexer&gt;</i></b></dt> 
<dd>Set the lexer name. If not given, the lexer is guessed from the extension of the input file name (this obviously doesn't work if the input is stdin).</dd> 
<dt><b>-g</b></dt> 
<dd>Attempt to guess the lexer from the file contents, or pass through as plain text if this fails (this option works for highlighting standard input).</dd> 
<dt><b>-F <i>&lt;filter&gt;</i>[:<i>&lt;options&gt;</i>]</b></dt> 
<dd>Add a filter to the token stream. You can give options in the same way as for -O after a colon (note: there must not be spaces around the colon). This option can be given multiple times.</dd> 
<dt><b>-f <i>&lt;formatter&gt;</i></b></dt> 
<dd>Set the formatter name. If not given, it will be guessed from the extension of the output file name. If no output file is given, the terminal formatter will be used by default.</dd> 
<dt><b>-o <i>&lt;outfile&gt;</i></b></dt> 
<dd>Set output file. If not given, stdout is used.</dd> 
<dt><b>-O <i>&lt;options&gt;</i></b></dt> 
<dd>With this option, you can give the lexer and formatter a comma-separated list of options, e.g. &quot;-O bg=light,python=cool&quot;. Which options are valid for which lexers and formatters can be found in the documentation. This option can be given multiple times.</dd> 
<dt><b>-P <i>&lt;option=value&gt;</i></b></dt> 
<dd>This option adds lexer and formatter options like the -O option, but you can only give one option per -P. That way, the option value may contain commas and equals signs, which it can't with -O.</dd> 
<dt><b>-S <i>&lt;style&gt;</i></b></dt> 
<dd>Print out style definitions for style <i>&lt;style&gt;</i> and for formatter <i>&lt;formatter&gt;</i>. The meaning of the argument given by <b>-a <i>&lt;arg&gt;</i></b> is formatter dependent and can be found in the documentation.</dd> 
<dt><b>-L [<i>&lt;which&gt;</i> ...]</b></dt> 
<dd>List lexers, formatters, styles or filters. Set <i>&lt;which&gt;</i> to the thing you want to list (e.g. &quot;styles&quot;), or omit it to list everything.</dd> 
<dt><b>-N <i>&lt;filename&gt;</i></b></dt> 
<dd>Guess and print out a lexer name based solely on the given filename. Does not take input or highlight anything. If no specific lexer can be found, &quot;text&quot; is printed.</dd> 
<dt><b>-C</b></dt> 
<dd>Like <i>-N</i>, but guess a lexer based on content read from standard input.</dd> 
<dt><b>-H <i>&lt;type&gt;</i> <i>&lt;name&gt;</i></b></dt> 
<dd>Print detailed help for the object <i>&lt;name&gt;</i> of type <i>&lt;type&gt;</i>, where <i>&lt;type&gt;</i> is one of &quot;lexer&quot;, &quot;formatter&quot; or &quot;filter&quot;.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help screen.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version of the Pygments package.</dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/python-pygments-doc/index.html</p> <h2>AUTHOR</h2>
<p>pygmentize was written by Georg Brandl &lt;g.brandl@gmx.net&gt;.</p>
<p>This manual page was written by Piotr Ozarowski &lt;ozarow@gmail.com&gt;, for the Debian project (but may be used by others).</p>
