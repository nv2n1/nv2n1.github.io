---
title: "lexholder-en(1)"
name: "lexholder-en"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lexholder-en/"
description: "lexholder-en – lexical database holding utility"
---

<p>lexholder-en – lexical database holding utility</p> <h2>SYNOPSIS</h2>
<pre><code>lexholder-en [options] &lt;db_path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lexholder-en</b> is a small utility intended for use from the command line or shell-scripts. It allows one to construct, test, manage and query lexical database as well as extract it's content in textual form.</p>
<p>This database is primarily intended for use along with the <b>freephone</b> phonetizer for <b>mbrola</b> to provide pronunciation information for English words.</p>
<p>When filling and updating the database, new records are read from the standard input. When extracting data from the database, The result is printed to the standard output. This behaviour can be changed by the <b>-f</b> switch.</p> <h2>OPTIONS</h2>
<p>When no options are specified, the program reads it's standard input and stores it's content in the database.</p>
<p>All options recognized in the command line are described below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print summary of options and exit. This option discards all other command line specifications. It is the only case when the database path is not required.</dd> 
<dt><b>-l</b></dt> 
<dd>List database content in textual form.</dd> 
<dt><b>-s &lt;word&gt;</b></dt> 
<dd>Search specified word in the lexical database. If the word is found program exits successfully and outputs it's pronunciation string, <br/> otherwise prints nothing and exits with non-zero exit code.</dd> 
<dt><b>-d &lt;word&gt;</b></dt> 
<dd>Delete record for specified word.</dd> 
<dt><b>-f &lt;file&gt;</b></dt> 
<dd>Use specified file instead of standard input or output.</dd> 
<dt><b>-r</b></dt> 
<dd>Replace mode. This mode causes that the new records replace existing ones with the same key. By default such records are ignored.</dd> 
<dt><b>-q</b></dt> 
<dd>Be more quiet than usual: don't print warnings about ignoring duplicate records when filling the database.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>freephone</b>(1), <b>mbrola</b>(1).</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;</p>
