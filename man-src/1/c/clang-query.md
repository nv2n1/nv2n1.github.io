---
title: "clang-query(1)"
name: "clang-query"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-query/"
description: "clang-query – manual page for clang-query 22"
---

<p>clang-query – manual page for clang-query 22</p> <h2>DESCRIPTION</h2>
<p>USAGE: clang-query [options] &lt;source0&gt; [... &lt;sourceN&gt;]</p>
<p>OPTIONS:</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>clang-query options:</p>
<p><b>-c</b> &lt;command&gt; - Specify command to run</p>
<p><b>--extra-arg=</b>&lt;string&gt; - Additional argument to append to the compiler command line</p>
<p><b>--extra-arg-before=</b>&lt;string&gt; - Additional argument to prepend to the compiler command line</p>
<p><b>-f</b> &lt;file&gt; - Read commands from file</p>
<p><b>-p</b> &lt;string&gt; - Build path</p>
<p><b>--preload=</b>&lt;file&gt; - Preload commands from file and start interactive mode</p>
<dl> 
<dt><b>--use-color</b> - Use colors in detailed AST output. If not set, colors</dt> 
<dd>will be used if the terminal connected to standard output supports colors.</dd>
</dl>
<p><b>-p</b> &lt;build-path&gt; is used to read a compile command database.</p>
<dl> 
 
<dd>For example, it can be a CMake build directory in which a file named compile_commands.json exists (use <b>-DCMAKE_EXPORT_COMPILE_COMMANDS</b>=<i>ON</i> CMake option to get this output). When no build path is specified, a search for compile_commands.json will be attempted through all parent paths of the first input file . See: https://clang.llvm.org/docs/HowToSetupToolingForLLVM.html for an example of setting up Clang Tooling on a source tree.</dd>
</dl>
<p>&lt;source0&gt; ... specify the paths of source files. These paths are</p>
<dl> 
 
<dd>looked up in the compile command database. If the path of a file is absolute, it needs to point into CMake's source tree. If the path is relative, the current working directory needs to be in the CMake source tree and the file must be in a subdirectory of the current working directory. &quot;./&quot; prefixes in the relative files will be automatically removed, but the rest of a relative path must be a suffix of a path in the compile command database.</dd>
</dl>
