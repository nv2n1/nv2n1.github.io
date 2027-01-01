---
title: "semind(1)"
name: "semind"
section: "1"
letter: "s"
url: "/docs/linux/man/1-semind/"
description: "semind – Semantic Indexer for C"
---

<p>semind – Semantic Indexer for C</p> <h2>SYNOPSIS</h2>
<pre><code>semind [options]
semind [options] add [command options] [--] [compiler options] [files...]
semind [options] rm [command options] pattern
semind [options] search [command options] [pattern]
semind [options] search [command options] (-e|-l) filename:linenr:column</code></pre><h2>DESCRIPTION</h2>
<p>semind is the simple to use cscope-like tool based on sparse/dissect. Unlike cscope it runs after pre-processor and thus it can't index the code filtered out by ifdef's, but otoh it understands how the symbol is used and it can track the usage of struct members.</p> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><b>add</b></dt> 
<dd>generates or updates semantic index file.</dd> 
<dt><b>rm</b></dt> 
<dd>removes files from the index by <i>pattern</i>. The <i>pattern</i> is a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcard pattern.</dd> 
<dt><b>search</b></dt> 
<dd>queries information about symbol by <i>pattern</i>. The <i>pattern</i> is a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcard pattern.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>-D</b>, <b>--database=FILE</b></dt> 
<dd>specify database file (default: ./semind.sqlite).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show information about what is being done.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this text and exit.</dd>
</dl> <h2>ADD OPTIONS</h2>
<dl> 
<dt><b>--include-local-syms</b></dt> 
<dd>include into the index local symbols.</dd>
</dl> <h2>SEARCH OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--format=STRING</b></dt> 
<dd>specify an output format. Default: '(%m) %f\t%l\t%c\t%C\t%s' (see <b>FORMAT</b> below).</dd> 
<dt><b>-p</b>, <b>--path=PATTERN</b></dt> 
<dd>search symbols only in specified directories.</dd> 
<dt><b>-m</b>, <b>--mode=MODE</b></dt> 
<dd>search only the specified type of access (see <b>MODE</b> below).</dd> 
<dt><b>-k</b>, <b>--kind=KIND</b></dt> 
<dd>specify a kind of symbol (see <b>KIND</b> below).</dd> 
<dt><b>-e</b>, <b>--explain</b></dt> 
<dd>Show what happens in the specified file position;</dd> 
<dt><b>-l</b>, <b>--location</b></dt> 
<dd>Show usage of symbols from a specific file position;</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show information about what is being done;</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this text and exit.</dd>
</dl> <h2>FORMAT</h2>
<dl> 
<dt><b>%m</b></dt> 
<dd>access mode in human readable form (see <b>MODE</b> below).</dd> 
<dt><b>%f</b></dt> 
<dd>file name.</dd> 
<dt><b>%l</b></dt> 
<dd>line number.</dd> 
<dt><b>%c</b></dt> 
<dd>column number.</dd> 
<dt><b>%C</b></dt> 
<dd>the name of the function in which the symbol occurs.</dd> 
<dt><b>%n</b></dt> 
<dd>symbol name.</dd> 
<dt><b>%s</b></dt> 
<dd>source code line. Indexer does not save source code lines. They are read from the file during the search.</dd>
</dl> <h2>KIND</h2>
<dl> 
<dt><b>f</b></dt> 
<dd>function</dd> 
<dt><b>s</b></dt> 
<dd>strict</dd> 
<dt><b>m</b></dt> 
<dd>struct member</dd>
</dl> <h2>MODE</h2>
<p>The <b>MODE</b> is dumped as a 3-letter string. The first letter denotes address of part, 2-nd - access by value, 3-rd - access by pointer. A special value '<i>def</i>' means a symbol definition.</p>
<dl> 
<dt><b>r</b></dt> 
<dd>read</dd> 
<dt><b>w</b></dt> 
<dd>write</dd> 
<dt><b>m</b></dt> 
<dd>read and write</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sparse/">sparse</a></b>(1)</p> <h2>HOMEPAGE</h2>
<p>https://sparse.docs.kernel.org</p> <h2>MAILING LIST</h2>
<p>linux-sparse@vger.kernel.org</p>
