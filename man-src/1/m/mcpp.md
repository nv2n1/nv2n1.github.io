---

title: "mcpp(1)"
name: "mcpp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcpp/"
description: "mcpp – Matsui CPP, an alternative C preprocessor"
---

<p>mcpp – Matsui CPP, an alternative C preprocessor</p> <h2>SYNOPSIS</h2>
<pre><code>mcpp [options] [&lt;infile&gt; [&lt;outfile&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p><b>mcpp</b> is a C/C++ preprocessor with the highest conformance which implements C90, C99 and C++98. <b>mcpp</b> has plentiful diagnostics and many #pragmas. It is useful to check portability of your program, and also useful to debug complicated macro. This is a man-page for <b>mcpp</b> of compiler-independent-build.</p> <h2>OPTIONS</h2>
<p><b>mcpp</b> expects two file names as arguments, <i>&lt;infile&gt;</i> and <i>&lt;outfile&gt;</i>. If not specified, <i>&lt;infile&gt;</i> defaults to standard input and <i>&lt;outfile&gt;</i> defaults to standard output.</p>
<p>It takes the following options.</p>
<p>Commonly used options:</p>
<dl> 
<dt><b>-@MODE</b></dt> 
<dd>Specify preprocessing mode. MODE should be one of these 4:</dd> 
<dt> <b>-@std</b></dt> 
<dd>Standard conforming mode. (default)</dd> 
<dt> <b>-@poststd, -@post</b></dt> 
<dd>special 'post-Standard' mode.</dd> 
<dt> <b>-@kr</b></dt> 
<dd>K&amp;R 1st mode.</dd> 
<dt> <b>-@oldprep, -@old</b></dt> 
<dd>&quot;old_preprocessor&quot; mode (i.e. &quot;Reiser model&quot; cpp).</dd> 
<dt><b>-C</b></dt> 
<dd>Output also comments.</dd> 
<dt><b>-D &lt;macro&gt;[=&lt;value&gt;]</b></dt> 
<dd>Define &lt;macro&gt; as &lt;value&gt; (default:1).</dd> 
<dt><b>-D &lt;macro(args)&gt;[=&lt;replace&gt;]</b></dt> 
<dd>Define &lt;macro(args)&gt; as &lt;replace&gt;.</dd> 
<dt><b>-e &lt;encoding&gt;</b></dt> 
<dd>Change the default multi-byte character encoding to one of: euc_jp, gb2312, ksc5601, big5, sjis, iso2022_jp, utf8.</dd> 
<dt><b>-I &lt;directory&gt;</b></dt> 
<dd>Add &lt;directory&gt; to the #include search list.</dd> 
<dt><b>-I-</b></dt> 
<dd>Unset system or site specific include directories.</dd> 
<dt><b>-j</b></dt> 
<dd>Do not output the source line in diagnostics.</dd> 
<dt><b>-M, -MM, -MD, -MMD, -MP, -MQ target, -MT target, -MF file</b></dt> 
<dd>Output source file dependency line for makefile.</dd> 
<dt><b>-N</b></dt> 
<dd>Don't predefine any non-standard macros.</dd> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Output to &lt;file&gt;.</dd> 
<dt><b>-P</b></dt> 
<dd>Don't output #line lines.</dd> 
<dt><b>-Q</b></dt> 
<dd>Output diagnostics to &quot;mcpp.err&quot; (default:stderr).</dd> 
<dt><b>-U &lt;macro&gt;</b></dt> 
<dd>Undefine &lt;macro&gt;.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of <b>mcpp</b>.</dd> 
<dt><b>-W &lt;level&gt;</b></dt> 
<dd>Set warning level to &lt;level&gt; (OR of {0,1,2,4,8,16}, default:1).</dd> 
<dt><b>-z</b></dt> 
<dd>Don't output the included file, only defining macros.</dd>
</dl>
<p>Options available with -@std (default) or -@poststd options:</p>
<dl> 
<dt><b>-+</b></dt> 
<dd>Process C++ source.</dd> 
<dt><b>-2</b></dt> 
<dd>Enable digraphs.</dd> 
<dt><b>-h &lt;n&gt;</b></dt> 
<dd>Re-define the pre-defined macro __STDC_HOSTED__ as &lt;n&gt;.</dd> 
<dt><b>-S &lt;n&gt;</b></dt> 
<dd>Redefine __STDC__ to &lt;n&gt;, undefine old style macros.</dd> 
<dt><b>-V &lt;n&gt;</b></dt> 
<dd>Redefine __STDC_VERSION__ or __cplusplus to &lt;n&gt;. <br/> C with -V199901L specifies C99 mode. <br/> C++ with -V199901L specifies C99 compatible mode.</dd>
</dl>
<p>Options available with only -@std (default) option:</p>
<dl> 
<dt><b>-@compat</b></dt> 
<dd>Expand recursive macro more than Standard.</dd> 
<dt><b>-3</b></dt> 
<dd>Enable trigraphs.</dd> 
<dt><b>-K</b></dt> 
<dd>Embed macro annotations into comments.</dd>
</dl>
<p>Options available with -@std (default), -@kr or -@oldprep options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Process &quot;assembler&quot; source.</dd>
</dl> <h2>PRAGMA</h2>
<p><b>mcpp</b> has the following #pragma directives.</p>
<dl> 
<dt>#pragma once</dt> 
<dd>Read the header file only once even if multiply #included.</dd> 
<dt>#pragma __setlocale( &quot;encoding&quot;)</dt> 
<dd>Specify the multibyte character encoding to &quot;encoding&quot;. See -e option for the encodings.</dd> 
<dt>#pragma MCPP put_defines</dt> 
<dd>Putout all the macro definitions currently valid.</dd> 
<dt>#pragma MCPP debug &lt;args&gt;</dt> 
<dd>Start to putout debugging informations. <br/> &lt;args&gt; should be one or more of: <br/> token expand macro_call path if expression memory getc</dd> 
<dt>#pragma MCPP end_debug &lt;args&gt;</dt> 
<dd>Stop to putout debugging informations. <br/> &lt;args&gt; are the same with 'debug'. <br/> No argument specifies all arguments.</dd> 
<dt>#pragma MCPP push_macro( &quot;MACRO&quot;)</dt> 
<dd>Save the macro definition to the stack.</dd> 
<dt>#pragma MCPP pop_macro( &quot;MACRO&quot;)</dt> 
<dd>Retrieve the macro definition from the stack.</dd> 
<dt>#pragma MCPP preprocess</dt> 
<dd>&quot;Pre-preprocess&quot; the following header files for <b>mcpp</b>.</dd> 
<dt>#pragma MCPP warning any message</dt> 
<dd>Putout warning &quot;any message&quot;.</dd>
</dl> <h2>VERSION</h2>
<p>MCPP V.2.7 (2008/03) compiler-independent-build</p> <h2>SEE ALSO</h2>
<p>Do 'man mcpp-gcc' for <b>mcpp</b> of GCC-specific-build. The full documentation for <b>mcpp</b> are maintained as html files. Please see mcpp-manual.html.</p>
