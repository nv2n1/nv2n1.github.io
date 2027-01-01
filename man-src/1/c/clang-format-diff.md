---

title: "clang-format-diff(1)"
name: "clang-format-diff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang-format-diff/"
description: "clang-format-diff.py – manual page for clang-format-diff.py 22"
---

<p>clang-format-diff.py – manual page for clang-format-diff.py 22</p> <h2>DESCRIPTION</h2>
<p>usage: clang-format-diff.py [-h] [-i] [-p NUM] [-regex PATTERN]</p>
<dl> 
<dt>[-iregex PATTERN] [-sort-includes] [-v]</dt> 
<dd>[-style STYLE] [-fallback-style FALLBACK_STYLE] [-binary BINARY]</dd>
</dl>
<p>This script reads input from a unified diff and reformats all the changed lines. This is useful to reformat all the lines touched by a specific patch. Example usage for git/svn users:</p>
<dl> 
 
<dd>git diff <b>-U0</b> <b>--no-color</b> <b>--relative</b> HEAD^ | clang-format-diff.py <b>-p1</b> <b>-i</b> svn diff <b>--diff-cmd</b>=<i>diff</i> <b>-x-U0</b> | clang-format-diff.py <b>-i</b></dd>
</dl>
<p>It should be noted that the filename contained in the diff is used unmodified to determine the source file to update. Users calling this script directly should be careful to ensure that the path in the diff is correct relative to the current working directory.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b></dt> 
<dd>apply edits to files instead of displaying a diff</dd> 
<dt><b>-p</b> NUM</dt> 
<dd>strip the smallest prefix containing P slashes</dd> 
<dt><b>-regex</b> PATTERN</dt> 
<dd>custom pattern selecting file paths to reformat (case sensitive, overrides <b>-iregex</b>)</dd> 
<dt><b>-iregex</b> PATTERN</dt> 
<dd>custom pattern selecting file paths to reformat (case insensitive, overridden by <b>-regex</b>)</dd> 
<dt><b>-sort-includes</b></dt> 
<dd>let clang-format sort include blocks</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be more verbose, ineffective without <b>-i</b></dd> 
<dt><b>-style</b> STYLE</dt> 
<dd>formatting style to apply (LLVM, GNU, Google, Chromium, Microsoft, Mozilla, WebKit)</dd> 
<dt><b>-fallback-style</b> FALLBACK_STYLE</dt> 
<dd>The name of the predefined style used as afallback in case clang-format is invoked with-style=file, but can not find the .clang-formatfile to use.</dd> 
<dt><b>-binary</b> BINARY</dt> 
<dd>location of binary to use for clang-format</dd>
</dl>
