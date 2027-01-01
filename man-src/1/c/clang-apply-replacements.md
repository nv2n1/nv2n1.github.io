---
title: "clang-apply-replacements(1)"
name: "clang-apply-replacements"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-apply-replacements/"
description: "clang-apply-replacements – manual page for clang-apply-replacements 22"
---

<p>clang-apply-replacements – manual page for clang-apply-replacements 22</p> <h2>DESCRIPTION</h2>
<p>USAGE: clang-apply-replacements [options] &lt;Search Root Directory&gt;</p>
<p>OPTIONS:</p>
<p>Formatting Options:</p>
<dl> 
<dt><b>--format</b> - Enable formatting of code changed by applying replacements.</dt> 
<dd>Use <b>-style</b> to choose formatting style.</dd> 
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
<dt><b>--style-config=</b>&lt;string&gt; - Path to a directory containing a .clang-format file</dt> 
<dd>describing a formatting style to use for formatting code when <b>-style</b>=<i>file</i>.</dd>
</dl>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>Replacement Options:</p>
<p><b>--ignore-insert-conflict</b> - Ignore insert conflict and keep running to fix.</p>
<dl> 
<dt><b>--remove-change-desc-files</b> - Remove the change description files regardless of successful</dt> 
<dd>merging/replacing.</dd>
</dl>
