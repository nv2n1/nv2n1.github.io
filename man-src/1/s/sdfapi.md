---
title: "sdfapi(1)"
name: "sdfapi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdfapi/"
description: "sdfapi – API Extraction Utility"
---

<p>sdfapi – API Extraction Utility</p> <h2>PURPOSE</h2>
<p><i>sdfapi</i> extracts <i>Application Programming Interface</i> information from (<i>Perl</i>) source code.</p> <h2>USAGE</h2>
<pre> usage  : sdfapi [-h[help]] [-o[out_ext]]
         [-l[log_ext]] [-O[out_dir]] [-f fmt_tag]
         [-p[pattern]] [-s sym_type,..] [-j]
         file ...
purpose: extract the API from a (perl) library
version: 2.000    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -o           output file extension
 -l           log file extension
 -O           output to input file's (or explicit) directory
 -f           output format tag
 -p           only symbols matching pattern
 -s           only symbols of these types
 -j           add SDF-style hypertext jumps from each symbol
</pre> <h2>DESCRIPTION</h2>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>By default, generated output goes to standard output. To direct output to a file per input file, use the -o option to specify an extension for output files. If the -o option is specified without a parameter, an extension of <i>out</i> is assumed.</p>
<p>Likewise, error messages go to standard error by default. Use the -l option to create a log file per input file. If the -l option is specified without a parameter, an extension of <i>log</i> is assumed.</p>
<p>By default, generated output and log files are created in the current directory. Use the -O option to specify an explicit output directory. If the -O option is specified without a parameter, the input file's directory is used.</p>
<p>The format of the output can be controlled using the -f option. Supported formats are <i>std</i> and <i>concise</i>. The default is <i>std</i>. <i>std</i> format is:</p>

<pre> require &quot;abc.pl&quot;;
</pre>
<p>$myvar = ...</p>
<p>$result = &amp;myfunc($myparams);</p>
<p><i>concise</i> format has fewer blank lines and uses 1 line per symbol.</p>
<p>A comma-separated list of symbol types to output can be specified using the -s option. Supported symbol types are:</p>
<ul> <li><i>sub</i> - subroutines</li> <li><i>var</i> - variables</li>
</ul>
<p>The default is to extract all symbols.</p>
<p>The -p option is used to extract only a subset of the symbols. If not supplied, the pattern is symbols beginning with a letter. If supplied without an option, the pattern defaults to all symbols. If perl libraries use the coding convention that symbols beginning with underscore are private, then -p_ can be used to extract the private symbols.</p>
<p>The -j option can be used to request SDF-style hypertext jumps be added for each symbol. The jump target is <i>lib_sym</i> where:</p>
<ul> <li><i>lib</i> is the library name</li> <li><i>sym</i> is the symbol name.</li>
</ul> <h2>LIMITATIONS AND FUTURE DIRECTIONS</h2>
<p>The only language currently supported is <i>Perl</i>.</p>
<p>It would be useful to extract messages from the scripts too. This would require a new utility called <i>sdfmsg</i> say, which searched through the source (including libraries) for <i>AppMsg</i> and <i>AppExit</i> calls.</p>
<p>Internally, it may be better to implement formats via routines. This would give better control over output. e.g. it would be up to the routine to decide if it wanted to output the 'require' header.</p>
