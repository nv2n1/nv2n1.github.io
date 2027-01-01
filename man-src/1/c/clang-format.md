---

title: "clang-format(1)"
name: "clang-format"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-format/"
description: "clang-format – manual page for clang-format 22"
---

<p>clang-format – manual page for clang-format 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: A tool to format C/C++/Java/JavaScript/JSON/Objective-C/Protobuf/C# code.</p>
<p>If no arguments are specified, it formats the code from standard input and writes the result to the standard output. If &lt;file&gt;s are given, it reformats the files. If <b>-i</b> is specified together with &lt;file&gt;s, the files are edited in-place. Otherwise, the result is written to the standard output.</p>
<p>USAGE: clang-format [options] [@&lt;file&gt;] [&lt;file&gt; ...]</p>
<p>OPTIONS:</p>
<p>Clang-format options:</p>
<p><b>--Werror</b> - If set, changes formatting warnings to errors</p>
<p><b>--Wno-error=</b>&lt;value&gt; - If set, don't error out on the specified warning type.</p>
<dl> 
<dt>=unknown</dt> 
<dd>- If set, unknown format options are only warned about.</dd> 
<dt>This can be used to enable formatting, even if the</dt> 
<dd>configuration contains unknown (newer) options. Use with caution, as this might lead to dramatically differing format depending on an option being supported or not.</dd> 
<dt><b>--assume-filename=</b>&lt;string&gt; - Set filename used to determine the language and to find</dt> 
<dd>.clang-format file. Only used when reading from stdin. If this is not passed, the .clang-format file is searched relative to the current working directory when reading stdin. Unrecognized filenames are treated as C++. supported:</dd> 
<dt>CSharp: .cs</dt> 
<dd>Java: .java JavaScript: .js .mjs .cjs .ts JSON: .json .ipynb Objective-C: .m .mm Proto: .proto .protodevel TableGen: .td TextProto: .txtpb .textpb .pb.txt .textproto .asciipb Verilog: .sv .svh .v .vh</dd> 
<dt><b>--cursor=</b>&lt;uint&gt; - The position of the cursor when invoking</dt> 
<dd>clang-format from an editor integration</dd>
</dl>
<p><b>--dry-run</b> - If set, do not actually make the formatting changes</p>
<dl> 
<dt><b>--dump-config</b> - Dump configuration options to stdout and exit.</dt> 
<dd>Can be used with <b>-style</b> option.</dd>
</dl>
<p><b>--fail-on-incomplete-format</b> - If set, fail with exit code 1 on incomplete format.</p>
<dl> 
<dt><b>--fallback-style=</b>&lt;string&gt; - The name of the predefined style used as a</dt> 
<dd>fallback in case clang-format is invoked with <b>-style</b>=<i>file</i>, but can not find the .clang-format file to use. Defaults to 'LLVM'. Use <b>-fallback-style</b>=<i>none</i> to skip formatting.</dd> 
<dt><b>--ferror-limit=</b>&lt;uint&gt; - Set the maximum number of clang-format errors to emit</dt> 
<dd>before stopping (0 = no limit). Used only with <b>--dry-run</b> or <b>-n</b></dd>
</dl>
<p><b>--files=</b>&lt;filename&gt; - A file containing a list of files to process, one per line.</p>
<p><b>-i</b> - Inplace edit &lt;file&gt;s, if specified.</p>
<dl> 
<dt><b>--length=</b>&lt;uint&gt; - Format a range of this length (in bytes).</dt> 
<dd>Multiple ranges can be formatted by specifying several <b>-offset</b> and <b>-length</b> pairs. When only a single <b>-offset</b> is specified without <b>-length</b>, clang-format will format up to the end of the file. Can only be used with one input file.</dd> 
<dt><b>--lines=</b>&lt;string&gt; - &lt;start line&gt;:&lt;end line&gt; - format a range of</dt> 
<dd>lines (both 1-based). Multiple ranges can be formatted by specifying several <b>-lines</b> arguments. Can't be used with <b>-offset</b> and <b>-length</b>. Can only be used with one input file.</dd>
</dl>
<p><b>-n</b> - Alias for <b>--dry-run</b></p>
<dl> 
<dt><b>--offset=</b>&lt;uint&gt; - Format a range starting at this byte offset.</dt> 
<dd>Multiple ranges can be formatted by specifying several <b>-offset</b> and <b>-length</b> pairs. Can only be used with one input file.</dd>
</dl>
<p><b>--output-replacements-xml</b> - Output replacements as XML.</p>
<dl> 
<dt><b>--qualifier-alignment=</b>&lt;string&gt; - If set, overrides the qualifier alignment style</dt> 
<dd>determined by the QualifierAlignment style flag</dd> 
<dt><b>--sort-includes</b> - If set, overrides the include sorting behavior</dt> 
<dd>determined by the SortIncludes style flag</dd> 
<dt><b>--style=</b>&lt;string&gt; - Set coding style. &lt;string&gt; can be:</dt> 
<dd>1. A preset: LLVM, GNU, Google, Chromium, Microsoft,</dd> 
<dt>Mozilla, WebKit.</dt> 
<dd>2. 'file' to load style configuration from a</dd> 
<dt>.clang-format file in one of the parent directories</dt> 
<dd>of the source file (for stdin, see <b>--assume-filename</b>). If no .clang-format file is found, falls back to <b>--fallback-style</b>. <b>--style</b>=<i>file</i> is the default.</dd> 
<dt>3. 'file:&lt;format_file_path&gt;' to explicitly specify</dt> 
<dd>the configuration file.</dd> 
<dt>4. &quot;{key: value, ...}&quot; to set specific parameters, e.g.:</dt> 
<dd><b>--style=</b>&quot;{BasedOnStyle: llvm, IndentWidth: 8}&quot;</dd>
</dl>
<p><b>--verbose</b> - If set, shows the list of processed files</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
