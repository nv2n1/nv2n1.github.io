---
title: "Verilog::Preproc(3)"
name: "verilog-preproc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-preproc/"
description: "Verilog::Preproc – Preprocess Verilog files"
---

<p>Verilog::Preproc – Preprocess Verilog files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Verilog::Getopt;
    my $vp = Verilog::Preproc-&gt;new(I&lt;parameters&gt;);
    $vp-&gt;open(filename=&gt;"verilog_file.v");
    my $line = $vp-&gt;getline();</code></pre><h2>EXAMPLE</h2>
<pre>    # This is a complete verilog pre-parser!
    # For a command line version, see vppreproc
    use Verilog::Getopt;
    use Verilog::Preproc;
    my $opt = new Verilog::Getopt;
    @ARGV = $opt-&gt;parameter(@ARGV);
    my $vp = Verilog::Preproc-&gt;new(options=&gt;$opt,);
    $vp-&gt;open(filename=&gt;&quot;verilog_file.v&quot;);
    while (defined (my $line = $vp-&gt;getline())) {
       print $line;
    }
</pre> <h2>DESCRIPTION</h2>
<p>Verilog::Preproc reads Verilog files, and preprocesses them according to the SystemVerilog 2009 (1800-2009) specification. Programs can be easily converted from reading a IO::File into reading preprocessed output from Verilog::Preproc.</p>
<p>See the &quot;Which Package&quot; section of Verilog-Perl if you are unsure which parsing package to use for a new application.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;<b>eof()</b></dt> 
<dd>Returns true at the end of the file.</dd> 
<dt>$self-&gt;<b>filename()</b></dt> 
<dd>Returns the filename of the most recently returned <b>getline()</b>. May not match the filename passed on the command line, as `line directives are honored.</dd> 
<dt>$self-&gt;<b>getall()</b></dt> 
<dd>Return the entire translated text up to the final EOF, similar to calling join('',$self-&gt;getline) but significantly faster. With optional argument, returns approximately that number of characters. Returns undef at EOF.</dd> 
<dt>$self-&gt;<b>getline()</b></dt> 
<dd>Return the next line of text. Returns undef at EOF. (Just like IO::File-&gt;<b>getline()</b>.)</dd> 
<dt>$self-&gt;<b>lineno()</b></dt> 
<dd>Returns the line number of the last <b>getline()</b>. Note that the line number may change several times between <b>getline()</b>, for example when traversing multiple include files.</dd> 
<dt>$self-&gt;<b>parent()</b></dt> 
<dd>Returns a reference to the Verilog::Netlist::File which created this object, if any.</dd> 
<dt>$self-&gt;new(<i>parameters</i>)</dt> 
<dd>Creates a new preprocessor. See the PARAMETERS section for the options that may be passed to new.</dd> 
<dt>$self-&gt;open(filename=&gt;<i>filename</i>)</dt> 
<dd>Opens the specified file. If filename ends in .gz, decompress while reading. If called before a file is completely parsed, the new file will be parsed completely before returning to the previously open file. (As if it was an include file.) <p>Open may also be called without named parameters, in which case the only argument is the filename.</p> </dd> 
<dt>$self-&gt;unreadback(<i>text</i>)</dt> 
<dd>Insert text into the input stream at the given point. The text will not be parsed, just returned to the application. This lets <b>comment()</b> callbacks insert special code into the output stream.</dd>
</dl> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to the new constructor.</p>
<dl> 
<dt>ieee_predefines=&gt;0</dt> 
<dd>With ieee_predefines false, disable defining SV_COV_START and other IEEE mandated definitions.</dd> 
<dt>include_open_nonfatal=&gt;1</dt> 
<dd>With include_open_nonfatal set to one, ignore any include files that do not exist.</dd> 
<dt>keep_comments=&gt;0</dt> 
<dd>With keep_comments set to zero, strip all comments. When set to one (the default), insert comments in output streams. When set to 'sub', call the <b>comment()</b> function so that meta-comments can be processed outside of the output stream. Note that some programs use meta-comments to embed useful information (synthesis and lint), so strip with caution if feeding to tools other than your own. Defaults to 1.</dd> 
<dt>keep_whitespace=&gt;0</dt> 
<dd>With keep_whitespace set to zero, compress all whitespace to a single space or newline. When set to one (the default), retain whitespace. Defaults to 1.</dd> 
<dt>line_directives=&gt;0</dt> 
<dd>With line_directives set to zero, suppress &quot;`line&quot; comments which indicate filename and line number changes. Use the <b>lineno()</b> and <b>filename()</b> methods instead to retrieve this information. Defaults true.</dd> 
<dt>options=&gt;Verilog::Getopt object</dt> 
<dd>Specifies the object to be used for resolving filenames and defines. Other classes may be used, as long as their interface matches that of Getopt.</dd> 
<dt>pedantic=&gt;1</dt> 
<dd>With pedantic set, rigorously obey the Verilog pedantic. This used to disable the `__FILE__ and `__LINE__ features but no longer does as they were added to the 1800-2009 standard. It remains to disable `error and may disable other future features that are not specified in the language standard. Defaults false.</dd> 
<dt>synthesis=&gt;1</dt> 
<dd>With synthesis set, define SYNTHESIS, and ignore text between &quot;ambit&quot;, &quot;pragma&quot;, &quot;synopsys&quot; or &quot;synthesis&quot; translate_off and translate_on meta comments. Note using metacomments is discouraged as they have led to silicon bugs (versus ifdef SYNTHESIS); see &lt;https://www.veripool.org/papers/TenIPEdits_SNUGBos07_paper.pdf&gt;.</dd>
</dl> <h2>CALLBACKS</h2>
<p>Default callbacks are implemented that are suitable for most applications. Derived classes may override these callbacks as needed.</p>
<dl> 
<dt>$self-&gt;comment(<i>comment</i>)</dt> 
<dd>Called with each comment, when keep_comments=&gt;'sub' is used. Defaults to do nothing.</dd> 
<dt>$self-&gt;undef(<i>defname</i>)</dt> 
<dd>Called with each `undef. Defaults to use options object.</dd> 
<dt>$self-&gt;<b>undefineall()</b></dt> 
<dd>Called with each `undefineall. Defaults to use options object.</dd> 
<dt>$self-&gt;define(<i>defname</i>, <i>value</i>, <i>params</i>)</dt> 
<dd>Called with each `define. Defaults to use options object.</dd> 
<dt>$self-&gt;def_params(<i>defname</i>)</dt> 
<dd>Called to determine if the define exists and the parameters it expects. Return undef if the define doesn't exist, 0 if the define exists with no arguments, or argument list with leading parenthesis if the define has arguments. Defaults to use options object's defparams method.</dd> 
<dt>$self-&gt;def_substitute(<i>string</i>)</dt> 
<dd>Called to determine what string to insert for a define substitution. Called with the value of the define after parameters have been expanded computed per the SystemVerilog spec. Generally this function would just return the same string as it is passed, but this can be overridden to allow customized preprocessing.</dd> 
<dt>$self-&gt;def_value(<i>defname</i>)</dt> 
<dd>Called to return value to substitute for specified define. Defaults to use options object.</dd> 
<dt>$self-&gt;error(<i>message</i>)</dt> 
<dd>Called on errors, with the error message as an argument. Defaults to die.</dd> 
<dt>$self-&gt;include(<i>filename</i>)</dt> 
<dd>Specifies a include file has been found. Defaults to call $self-&gt;open after resolving the filename with the options parameter.</dd>
</dl> <h2>COMPLIANCE</h2>
<p>The preprocessor supports the constructs defined in the SystemVerilog 2017 standard (IEEE 1800-2017), which is a superset of Verilog 1995 (IEEE 1364-1995), Verilog 2001 (IEEE 1364-2001), Verilog 2005 (IEEE 1364-2005) SystemVerilog 2005 (IEEE 1800-2005), SystemVerilog 2009 (IEEE 1800-2009), and SystemVerilog 2012 (IEEE 1800-2012).</p>
<p>Verilog::Preproc adds the `error macro (unless the pedantic parameter is set.):</p>
<dl> 
<dt>`__FILE__</dt> 
<dd>The __FILE__ define expands to the current filename as a string, like C++'s __FILE__. This was incorporated into to the 1800-2009 standard (but supported by Verilog-Perl since 2004!)</dd> 
<dt>`__LINE__</dt> 
<dd>The __LINE__ define expands to the current filename as a string, like C++'s __LINE__. This was incorporated into to the 1800-2009 standard (but supported by Verilog-Perl since 2004!)</dd> 
<dt>`error <i>&quot;string&quot;</i></dt> 
<dd>`error will be reported whenever it is encountered. (Like C++ #error.) <p>These are useful for error macros, similar to <b>assert()</b> in C++.</p> </dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Language, Verilog::Getopt</p>
<p>IO::File</p>
<p>This package is layered on a C++ interface which may be found in the kit.</p>
