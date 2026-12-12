---

title: "clang-format-10(1)"
name: "clang-format-10"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-format-10/"
description: "clang-format – manual page for clang-format 10"
---

<p> clang-format &#8211; manual page for clang-format 10 </p>
<h2>DESCRIPTION</h2>
<p> OVERVIEW: A tool to format C/C++/Java/JavaScript/Objective-C/Protobuf/C# code. </p>
<p> If no arguments are specified, it formats the code from standard input and writes the result to the standard output. If &lt;file&gt;s are given, it reformats the files. If <code>-i</code> is specified together with &lt;file&gt;s, the files are edited in-place. Otherwise, the result is written to the standard output. </p>
<p> USAGE: clang-format [options] [&lt;file&gt; &#8230;] </p>
<p> OPTIONS: </p>
<p> Clang-format options:</p>
<dl>
<dt> <code>--Werror</code> &#8211; If set, changes formatting warnings to errors</dt>
<dt><code>--assume-filename=</code>&lt;string&gt; &#8211; Override filename used to determine the language.</dt>
<dd>When reading from stdin, clang-format assumes this filename to determine the language.</dd>
<dt><code>--cursor=</code>&lt;uint&gt; &#8211; The position of the cursor when invoking</dt>
<dd> clang-format from an editor integration</dd>
<dt> <code>--dry-run</code> &#8211; If set, do not actually make the formatting changes</dt>
<dt><code>--dump-config</code> &#8211; Dump configuration options to stdout and exit.</dt>
<dd>Can be used with <code>-style</code> option.</dd>
<dt><code>--fallback-style=</code>&lt;string&gt; &#8211; The name of the predefined style used as a</dt>
<dd> fallback in case clang-format is invoked with <code>-style</code>=<i>file</i>, but can not find the .clang-format file to use. Use <code>-fallback-style</code>=<i>none</i> to skip formatting.</dd>
<dt> <code>--ferror-limit=</code>&lt;uint&gt; &#8211; Set the maximum number of clang-format errors to emit before stopping (0 = no limit). Used only with <code>--dry-run</code> or <code>-n</code></dt>
<dt> <code>-i</code> &#8211; Inplace edit &lt;file&gt;s, if specified.</dt>
<dt><code>--length=</code>&lt;uint&gt; &#8211; Format a range of this length (in bytes).</dt>
<dd>Multiple ranges can be formatted by specifying several <code>-offset</code> and <code>-length</code> pairs. When only a single <code>-offset</code> is specified without <code>-length</code>, clang-format will format up to the end of the file. Can only be used with one input file.</dd>
<dt><code>--lines=</code>&lt;string&gt; &#8211; &lt;start line&gt;:&lt;end line&gt; &#8211; format a range of</dt>
<dd> lines (both 1-based). Multiple ranges can be formatted by specifying several <code>-lines</code> arguments. Can&#8217;t be used with <code>-offset</code> and <code>-length</code>. Can only be used with one input file.</dd>
<dt> <code>-n</code> &#8211; Alias for <code>--dry-run</code></dt>
<dt><code>--offset=</code>&lt;uint&gt; &#8211; Format a range starting at this byte offset.</dt>
<dd>Multiple ranges can be formatted by specifying several <code>-offset</code> and <code>-length</code> pairs. Can only be used with one input file.</dd>
<dt> <code>--output-replacements-xml</code> &#8211; Output replacements as XML.</dt>
<dt> <code>--sort-includes</code> &#8211; If set, overrides the include sorting behavior determined by the SortIncludes style flag</dt>
<dt><code>--style=</code>&lt;string&gt; &#8211; Coding style, currently supports:</dt>
<dd>LLVM, Google, Chromium, Mozilla, WebKit.</dd>
<dt>Use <code>-style</code>=<i>file</i> to load style configuration from</dt>
<dd> .clang-format file located in one of the parent directories of the source file (or current directory for stdin). Use <code>-style=</code>&quot;{key: value, &#8230;}&quot; to set specific parameters, e.g.:</dd>
<dd> <code>-style=</code>&quot;{BasedOnStyle: llvm, IndentWidth: 8}&quot;</dd>
<dt> <code>--verbose</code> &#8211; If set, shows the list of processed files</dt></dl>
<dd>Generic Options:</dd>
<dl>
<dt> <code>--help</code> &#8211; Display available options (<code>--help-hidden</code> for more)</dt>
<dt> <code>--help-list</code> &#8211; Display list of available options (<code>--help-list-hidden</code> for more)</dt>
<dt> <code>--version</code> &#8211; Display the version of this program </dt>
</dl>
