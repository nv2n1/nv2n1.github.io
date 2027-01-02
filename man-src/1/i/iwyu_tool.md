---
title: "iwyu_tool(1)"
name: "iwyu_tool"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iwyu_tool/"
description: "iwyu_tool.py – Include-what-you-use compilation database driver"
---

<p>iwyu_tool.py – Include-what-you-use compilation database driver</p> <h2>DESCRIPTION</h2>
<p>usage: iwyu_tool.py [-h] [-v] [-o {clang,iwyu}] [-j JOBS] <b>-p</b> &lt;build-path&gt;</p>
<dl> 
<dt>[source [source ...]] <b>--</b> [&lt;IWYU args&gt;]</dt> 
<dd>[source [source ...]]</dd>
</dl>
<p>Include-what-you-use compilation database driver.</p> <h3>positional arguments:</h3>
<dl> 
<dt>source</dt> 
<dd>Zero or more source files to run IWYU on. Defaults to all in compilation database.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print IWYU commands</dd> 
<dt><b>-o</b> {clang,iwyu}, <b>--output-format</b> {clang,iwyu}</dt> 
<dd>Output format (default: iwyu)</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b> JOBS</dt> 
<dd>Number of concurrent subprocesses</dd> 
<dt><b>-p</b> &lt;build-path&gt;</dt> 
<dd>Compilation database path</dd>
</dl>
<p>Assumes include-what-you-use is available on the PATH.</p>
