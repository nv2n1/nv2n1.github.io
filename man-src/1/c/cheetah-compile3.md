---
title: "cheetah-compile3(1)"
name: "cheetah-compile3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cheetah-compile3/"
description: "cheetah – Python template command-line tool"
---

<p>cheetah – Python template command-line tool</p> <h2>SYNOPSIS</h2>
<p>cheetah, cheetah-compile</p><p>cheetah COMMAND [options] FILE... cheetah-compile [options] FILE...</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cheetah</b> command-line tool. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>cheetah</b> is a Python-powered template engine and code generator. It can be used as a standalone utility or it can be combined with other tools. Cheetah has many potential uses, but web developers looking for a viable alternative to ASP, JSP, PHP and PSP are expected to be its principle user group.</p>
<p>The <b>cheetah</b> command-line tool is the standalone utility portion of the software suite. <b>cheetah-compile</b> is a convenience script that for the &quot;<b>cheetah compile ...</b>&quot; command. The utility accepts a single command possible options and a list of files. If <b>FILE</b> is a single &quot;-&quot;, read standard input and write standard output.</p> <h2>COMMANDS</h2>
<p>The possible <b>cheetah</b> commands are listed below. You may abbreviate the command to the first letter; e.g., 'h' == 'help'.</p>
<dl> 
<dt><b>compile</b></dt> 
<dd>Compile template definitions</dd> 
<dt><b>fill</b></dt> 
<dd>Fill template definitions</dd> 
<dt><b>help</b></dt> 
<dd>Print commands help message</dd> 
<dt><b>options</b></dt> 
<dd>Print options help message for compile and fill commands</dd> 
<dt><b>test</b></dt> 
<dd>Run regression tests</dd> 
<dt><b>version</b></dt> 
<dd>Print version number</dd>
</dl> <h2>OPTIONS</h2>
<p>The options for <b>cheetah</b> apply to the <b>compile</b> and <b>fill</b> commands. A summary of options is included below.</p>
<dl> 
<dt><b>--idir DIR</b></dt> 
<dd>Input directories(default: current dir)</dd> 
<dt><b>--odir ODIR</b></dt> 
<dd>Output directories (default: current dir)</dd> 
<dt><b>--iext IEXT</b></dt> 
<dd>Input extension. The default input extension for both the <b>compile</b> and <b>fill</b> commands is &quot;<b>tmpl</b>&quot;.</dd> 
<dt><b>--oext OEXT</b></dt> 
<dd>Output extension. The default output extension for the <b>compile</b> command is &quot;<b>py</b>&quot;. The default output extension for <b>fill</b> is &quot;<b>html</b><b>&quot;.</b></dd> 
<dt><b>-R</b></dt> 
<dd>Recurse subdirectories looking for input files</dd> 
<dt><b>--debug</b></dt> 
<dd>Print lots of diagnostic output to the standard error file descriptor</dd> 
<dt><b>--env</b></dt> 
<dd>Print the environment in the searchList</dd> 
<dt><b>--flat</b></dt> 
<dd>No destination subdirectories</dd> 
<dt><b>--nobackup</b></dt> 
<dd>Do not make backups</dd> 
<dt><b>--pickle FILE</b></dt> 
<dd>unpickle FILE and put that output in the searchList</dd> 
<dt><b>--stdout, -p</b></dt> 
<dd>Output to standard output file descriptor (pipe)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pydoc/">pydoc</a>(1)</b> <br/> The programs are documented fully on the project website <i>http://cheetahtemplate.sourceforge.net.</i> You can also browse the Python library files and their docstring descriptions by using the standard pydoc utility.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Chad C. Walstrom &lt;chewie@debian.org&gt;, for the Debian project and is dedicated to the Public Domain.</p>
