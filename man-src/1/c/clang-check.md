---
title: "clang-check(1)"
name: "clang-check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-check/"
description: "clang-check – manual page for clang-check 22"
---

<p>clang-check – manual page for clang-check 22</p> <h2>DESCRIPTION</h2>
<p>USAGE: clang-check [options] &lt;source0&gt; [... &lt;sourceN&gt;]</p>
<p>OPTIONS:</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>clang-check options:</p>
<p><b>--analyze</b> - Run static analysis engine</p>
<p><b>--analyzer-output-path=</b>&lt;string&gt; - Write output to &lt;file&gt;</p>
<p><b>--ast-dump</b> - Build ASTs and then debug dump them</p>
<p><b>--ast-dump-filter=</b>&lt;string&gt; - Use with <b>-ast-dump</b> or <b>-ast-print</b> to dump/print only AST declaration nodes having a certain substring in a qualified name. Use <b>-ast-list</b> to list all filterable declaration node names.</p>
<p><b>--ast-list</b> - Build ASTs and print the list of declaration node qualified names</p>
<p><b>--ast-print</b> - Build ASTs and then pretty-print them</p>
<p><b>--extra-arg=</b>&lt;string&gt; - Additional argument to append to the compiler command line</p>
<p><b>--extra-arg-before=</b>&lt;string&gt; - Additional argument to prepend to the compiler command line</p>
<p><b>--fix-what-you-can</b> - Apply fix-it advice even in the presence of unfixable errors</p>
<p><b>--fixit</b> - Apply fix-it advice to the input source</p>
<p><b>-p</b> &lt;string&gt; - Build path</p>
<p><b>--syntax-tree-dump</b> - dump the syntax tree</p>
<p><b>--tokens-dump</b> - dump the preprocessed tokens</p>
<p><b>-p</b> &lt;build-path&gt; is used to read a compile command database.</p>
<dl> 
 
<dd>For example, it can be a CMake build directory in which a file named compile_commands.json exists (use <b>-DCMAKE_EXPORT_COMPILE_COMMANDS</b>=<i>ON</i> CMake option to get this output). When no build path is specified, a search for compile_commands.json will be attempted through all parent paths of the first input file . See: https://clang.llvm.org/docs/HowToSetupToolingForLLVM.html for an example of setting up Clang Tooling on a source tree.</dd>
</dl>
<p>&lt;source0&gt; ... specify the paths of source files. These paths are</p>
<dl> 
 
<dd>looked up in the compile command database. If the path of a file is absolute, it needs to point into CMake's source tree. If the path is relative, the current working directory needs to be in the CMake source tree and the file must be in a subdirectory of the current working directory. &quot;./&quot; prefixes in the relative files will be automatically removed, but the rest of a relative path must be a suffix of a path in the compile command database.</dd> 
 
<dd>For example, to run clang-check on all files in a subtree of the source tree, use:</dd> 
 
<dd>find path/in/subtree <b>-name</b> '*.cpp'|xargs clang-check</dd> 
 
<dd>or using a specific build path:</dd> 
 
<dd>find path/in/subtree <b>-name</b> '*.cpp'|xargs clang-check <b>-p</b> build/path</dd> 
 
<dd>Note, that path/in/subtree and current directory should follow the rules described above.</dd>
</dl>
