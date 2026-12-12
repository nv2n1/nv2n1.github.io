---

title: "perf-annotate(1)"
name: "perf-annotate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perf-annotate/"
description: "perf-annotate – Read perf.data (created by perf record) and display annotated code"
---

<p> perf-annotate &#8211; Read perf.data (created by perf record) and display annotated code </p>
<h2>SYNOPSIS</h2>
<pre><code>
perf annotate[-i&lt;file&gt; | --input = file][symbol_name]
</code></pre>
<h2>DESCRIPTION</h2>
<p> This command reads the input file and displays an annotated version of the code. If the object file has debug symbols then the source code will be displayed alongside assembly code. </p>
<p> If there is no debug info in the object, then annotated assembly is displayed.</p>
<h2>OPTIONS</h2>
<p> -i, --input=</p>
<dl>
<dd> Input file name. (default: perf.data unless stdin is a fifo)</dd></dl>
<p> -d, --dsos=&lt;dso[,dso&#8230;]&gt;</p>
<dl>
<dd> Only consider symbols in these dsos.</dd></dl>
<p> -s, --symbol=&lt;symbol&gt;</p>
<dl>
<dd> Symbol to annotate.</dd></dl>
<p> -f, --force</p>
<dl>
<dd> Don&#8217;t complain, do it.</dd></dl>
<p> -v, --verbose</p>
<dl>
<dd> Be more verbose. (Show symbol address, etc)</dd></dl>
<p> -D, --dump-raw-trace</p>
<dl>
<dd> Dump raw trace in ASCII.</dd></dl>
<p> -k, --vmlinux=&lt;file&gt;</p>
<dl>
<dd> vmlinux pathname.</dd></dl>
<p> -m, --modules</p>
<dl>
<dd> Load module symbols. WARNING: use only with -k and LIVE kernel.</dd></dl>
<p> -l, --print-line</p>
<dl>
<dd> Print matching source lines (may be slow).</dd></dl>
<p> -P, --full-paths</p>
<dl>
<dd> Don&#8217;t shorten the displayed pathnames.</dd></dl>
<p> --stdio</p>
<dl>
<dd> Use the stdio interface.</dd></dl>
<p> --tui</p>
<dl>
<dd> Use the TUI interface. Use of --tui requires a tty, if one is not present, as when piping to other commands, the stdio interface is used. This interfaces starts by centering on the line with more samples, TAB/UNTAB cycles through the lines with more samples.</dd></dl>
<p> --gtk</p>
<dl>
<dd> Use the GTK interface.</dd></dl>
<p> -C, --cpu</p>
<dl>
<dd> Only report samples for the list of CPUs provided. Multiple CPUs can be provided as a comma-separated list with no space: 0,1. Ranges of CPUs are specified with -: 0-2. Default is to report samples on all CPUs.</dd></dl>
<p> --asm-raw</p>
<dl>
<dd> Show raw instruction encoding of assembly instructions.</dd></dl>
<p> --source</p>
<dl>
<dd> Interleave source code with assembly code. Enabled by default, disable with --no-source.</dd></dl>
<p> --symfs=&lt;directory&gt;</p>
<dl>
<dd> Look for files with symbols relative to this directory.</dd></dl>
<p> -M, --disassembler-style=</p>
<dl>
<dd> Set disassembler style for objdump.</dd></dl>
<p> --objdump=&lt;path&gt;</p>
<dl>
<dd> Path to objdump binary.</dd></dl>
<p> --skip-missing</p>
<dl>
<dd> Skip symbols that cannot be annotated.</dd></dl>
<p> --group</p>
<dl>
<dd> Show event group information together</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-perf-record/">perf-record</a></code>(1), <code><a href="/docs/linux/man/1-perf-report/">perf-report</a></code>(1) </p>
