---

title: "cpphs(1)"
name: "cpphs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpphs/"
description: "cpphs – liberalised cpp-a-like preprocessor for Haskell"
---

<p>cpphs – liberalised cpp-a-like preprocessor for Haskell</p>
 <h2>SYNOPSIS</h2>
<pre><code>cpphs [FILENAME|OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><i>cpphs</i> is a liberalised re-implementation of <b>cpp (1),</b> the C pre-processor, in and for Haskell.</p>
<p>Why re-implement cpp? Rightly or wrongly, the C pre-processor is widely used in Haskell source code. It enables conditional compilation for different compilers, different versions of the same compiler, and different OS platforms. It is also occasionally used for its macro language, which can enable certain forms of platform-specific detail-filling, such as the tedious boilerplate generation of instance definitions and FFI declarations. However, there are two problems with cpp, aside from the obvious aesthetic ones:</p>
<dl> 
 
<dd>For some Haskell systems, notably Hugs on Windows, a true cpp is not available by default.</dd> 
 
<dd>Even for the other Haskell systems, the common cpp provided by the gcc 3.x series is changing subtly in ways that are incompatible with Haskell's syntax. There have always been problems with, for instance, string gaps, and prime characters in identifiers. These problems are only going to get worse.</dd>
</dl>
<p>So, it seemed right to attempt to provide an alternative to cpp, both more compatible with Haskell, and itself written in Haskell so that it can be distributed with compilers.</p>
<p><i>cpphs</i> is pretty-much feature-complete, and compatible with the <b>-traditional</b> style of cpp. It has two modes:</p>
<dl> 
 
<dd>conditional compilation only (<b>--nomacro</b>),</dd> 
 
<dd>and full macro-expansion (default).</dd>
</dl>
<p>In <b>--nomacro</b> mode, <i>cpphs</i> performs only conditional compilation actions, i.e. <b>#include</b>'s, <b>#if</b>'s, and <b>#ifdef</b>'s are processed according to text-replacement definitions (both command-line and internal), but no parameterised macro expansion is performed. In full compatibility mode (the default), textual replacements and macro expansions are also processed in the remaining body of non-cpp text.</p>
<p>Working Features:</p>
<dl> 
<dt><b>#ifdef</b></dt> 
<dd>simple conditional compilation</dd> 
<dt><b>#if</b></dt> 
<dd>the full boolean language of defined(), &amp;&amp;, ||, ==, etc.</dd> 
<dt><b>#elif</b></dt> 
<dd>chained conditionals</dd> 
<dt><b>#define</b></dt> 
<dd>in-line definitions (text replacements and macros)</dd> 
<dt><b>#undef</b></dt> 
<dd>in-line revocation of definitions</dd> 
<dt><b>#include</b></dt> 
<dd>file inclusion</dd> 
<dt><b>#line</b></dt> 
<dd>line number directives</dd> 
<dt><b> </b></dt> 
<dd>line continuations within all # directives</dd> 
<dt><b>/**/</b></dt> 
<dd>token catenation within a macro definition</dd> 
<dt><b>##</b></dt> 
<dd>ANSI-style token catenation</dd> 
<dt><b>#</b></dt> 
<dd>ANSI-style token stringisation</dd> 
<dt><b>__FILE__</b></dt> 
<dd>special text replacement for DIY error messages</dd> 
<dt><b>__LINE__</b></dt> 
<dd>special text replacement for DIY error messages</dd> 
<dt><b>__DATE__</b></dt> 
<dd>special text replacement</dd> 
<dt><b>__TIME__</b></dt> 
<dd>special text replacement</dd>
</dl>
<p>Macro expansion is recursive. Redefinition of a macro name does not generate a warning. Macros can be defined on the command-line with <b>-D</b> just like textual replacements. Macro names are permitted to be Haskell identifiers e.g. with the prime ` and backtick ´ characters, which is slightly looser than in C, but they still may not include operator symbols.</p>
<p>Numbering of lines in the output is preserved so that any later processor can give meaningful error messages. When a file is <b>#include</b>'d, <i>cpphs</i> inserts <b>#line</b> directives for the same reason. Numbering should be correct even in the presence of line continuations. If you don't want <b>#line</b> directives in the final output, use the <b>--noline</b> option.</p>
<p>Any syntax errors in cpp directives gives a message to stderr and halts the program. Failure to find a #include'd file produces a warning to stderr, but processing continues.</p>
<p>You can give any number of filenames on the command-line. The results are catenated on standard output.</p>
<dl> 
<dt><b>-D<i>sym</i></b></dt> 
<dd>define a textual replacement (default value is 1)</dd> 
<dt><b>-Dsym=<i>val</i></b></dt> 
<dd>define a textual replacement with a specific value</dd> 
<dt><b>-I<i>path</i></b></dt> 
<dd>add a directory to the search path for #include's</dd> 
<dt><b>-O<i>file</i></b></dt> 
<dd>specify a file for output (default is stdout)</dd> 
<dt><b>--nomacro</b></dt> 
<dd>only process #ifdef's and #include's, <br/> do not expand macros</dd> 
<dt><b>--noline</b></dt> 
<dd>remove #line droppings from the output</dd> 
<dt><b>--strip</b></dt> 
<dd>convert C-style comments to whitespace, even outside <br/> cpp directives</dd> 
<dt><b>--hashes</b></dt> 
<dd>recognise the ANSI # stringise operator, and ## for <br/> token catenation, within macros</dd> 
<dt><b>--text</b></dt> 
<dd>treat the input as plain text, not Haskell code</dd> 
<dt><b>--layout</b></dt> 
<dd>preserve newlines within macro expansions</dd> 
<dt><b>--unlit</b></dt> 
<dd>remove literate-style comments</dd> 
<dt><b>--version</b></dt> 
<dd>report version number of cpphs and stop</dd>
</dl>
<p>There are NO textual replacements defined by default. (Normal cpp usually has definitions for machine, OS, etc. These could easily be added to the cpphs source code if you wish.) The search path is searched in order of the <b>-I</b> options, except that the directory of the calling file, then the current directory, are always searched first. Again, there is no default search path (and again, this could easily be changed).</p>
 <h2>DIFFERENCES FROM CPP</h2>
<p>In general, cpphs is based on the <b>-traditional</b> behaviour, not ANSI C, and has the following main differences from the standard cpp.</p>
<p><b>General</b></p>
<p>The <b>#</b> that introduces any cpp directive must be in the first column of a line (whereas ANSI permits whitespace before the <b>#</b> ).</p>
<p>Generates the <b>#line <i>n</i> &quot;<i>filename</i>&quot;</b> syntax, not the <b># <i>n</i> &quot;<i>filename</i>&quot;</b> variant.</p>
<p>C comments are only removed from within cpp directives. They are not stripped from other text. Consider for instance that in Haskell, all of the following are valid operator symbols: <b>/* */ */*</b> However, you can turn on C-comment removal with the <b>--strip</b> option.</p>
<p><b>Macro language</b></p>
<p>Accepts <b>/**/</b> for token-pasting in a macro definition. However, <b>/* */</b> (with any text between the open/close comment) inserts whitespace.</p>
<p>The ANSI <b>##</b> token-pasting operator is available with the <b>--hashes</b> flag. This is to avoid misinterpreting any valid Haskell operator of the same name.</p>
<p>Replaces a macro formal parameter with the actual, even inside a string (double or single quoted). This is -traditional behaviour, not supported in ANSI.</p>
<p>Recognises the <b>#</b> stringisation operator in a macro definition only if you use the <b>--hashes</b> option. (It is an ANSI addition, only needed because quoted stringisation (above) is prohibited by ANSI.)</p>
<p>Preserves whitespace within a textual replacement definition exactly (modulo newlines), but leading and trailing space is eliminated.</p>
<p>Preserves whitespace within a macro definition (and trailing it) exactly (modulo newlines), but leading space is eliminated.</p>
<p>Preserves whitespace within macro call arguments exactly (including newlines), but leading and trailing space is eliminated.</p>
<p>With the <b>--layout</b> option, line continuations in a textual replacement or macro definition are preserved as line-breaks in the macro call. (Useful for layout-sensitive code in Haskell.)</p>
 <h2>BUGS</h2>
<p>Bug reports, and any other feedback, should be sent to Malcolm Wallace &lt;Malcolm.Wallace@cs.york.ac.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2005 Malcolm Wallace, except for ParseLib (Copyright © 1995 Graham Hutton and Erik Meijer).</p>
<p>The library modules in cpphs are distributed under the terms of the LGPL. If that's a problem for you, contact me to make other arrangements. The application module <b>Main.hs</b> itself is GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written, based on <b>index.html</b>, by Ian Lynagh &lt;igloo@debian.org&gt; for the Debian system (but may be used by others).</p>
