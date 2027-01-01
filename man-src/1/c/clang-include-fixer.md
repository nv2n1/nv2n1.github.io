---
title: "clang-include-fixer(1)"
name: "clang-include-fixer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-include-fixer/"
description: "clang-include-fixer – manual page for clang-include-fixer 22"
---

<p>clang-include-fixer – manual page for clang-include-fixer 22</p> <h2>DESCRIPTION</h2>
<p>USAGE: clang-include-fixer [options] &lt;source0&gt; [... &lt;sourceN&gt;]</p>
<p>OPTIONS:</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>Tool options:</p>
<p><b>--db=</b>&lt;value&gt; - Specify input format</p>
<dl> 
<dt>=fixed</dt> 
<dd>- Hard-coded mapping</dd> 
<dt>=yaml</dt> 
<dd>- Yaml database created by find-all-symbols</dd> 
<dt>=fuzzyYaml</dt> 
<dd>- Yaml database, with fuzzy-matched names</dd>
</dl>
<p><b>--extra-arg=</b>&lt;string&gt; - Additional argument to append to the compiler command line</p>
<p><b>--extra-arg-before=</b>&lt;string&gt; - Additional argument to prepend to the compiler command line</p>
<p><b>--input=</b>&lt;string&gt; - String to initialize the database</p>
<dl> 
<dt><b>--insert-header=</b>&lt;string&gt; - Insert a specific header. This should run with STDIN mode.</dt> 
<dd>The result is written to stdout. It is currently used for editor integration. Support YAML/JSON format:</dd> 
<dt><b>-insert-header=</b>&quot;{</dt> 
<dd>FilePath: &quot;/path/to/foo.cc&quot;, QuerySymbolInfos: [</dd> 
<dt>{RawIdentifier: foo,</dt> 
<dd>Range: {Offset: 0, Length: 3}}</dd> 
<dt>],</dt> 
<dd>HeaderInfos: [ {Headers: &quot;\&quot;foo_a.h\&quot;&quot;,</dd>
<dd>QualifiedName: &quot;a::foo&quot;} ]}&quot;</dd></dl>
<p><b>--minimize-paths</b> - Whether to minimize added include paths</p>
<dl> 
<dt><b>--output-headers</b> - Print the symbol being queried and all its relevant headers in</dt> 
<dd>JSON format to stdout:</dd> 
<dt>{</dt> 
<dd>&quot;FilePath&quot;: &quot;/path/to/foo.cc&quot;, &quot;QuerySymbolInfos&quot;: [</dd> 
<dt>{&quot;RawIdentifier&quot;: &quot;foo&quot;,</dt> 
<dd>&quot;Range&quot;: {&quot;Offset&quot;: 0, &quot;Length&quot;: 3}}</dd> 
<dt>],</dt> 
<dd>&quot;HeaderInfos&quot;: [ {&quot;Header&quot;: &quot;\&quot;foo_a.h\&quot;&quot;,</dd> 
<dt>&quot;QualifiedName&quot;: &quot;a::foo&quot;} ]</dt> 
<dd>}</dd>
</dl>
<p><b>-p</b> &lt;string&gt; - Build path</p>
<p><b>-q</b> - Reduce terminal output</p>
<dl> 
<dt><b>--query-symbol=</b>&lt;string&gt; - Query a given symbol (e.g. &quot;a::b::foo&quot;) in</dt> 
<dd>database directly without parsing the file.</dd> 
<dt><b>--stdin</b> - Override source file's content (in the overlaying</dt> 
<dd>virtual file system) with input from &lt;stdin&gt; and run the tool on the new content with the compilation options of the source file. This mode is currently used for editor integration.</dd> 
<dt><b>--style=</b>&lt;string&gt; - Fallback style for reformatting after inserting new</dt> 
<dd>headers if there is no clang-format config file found.</dd>
</dl>
