---
title: "trietool(1)"
name: "trietool"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trietool/"
description: "trietool – trie manipulation tool"
---

<p>trietool – trie manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>trietool [ options ] trie command arg ...</code></pre><h2>DESCRIPTION</h2>
<p><b>trietool</b> is the command-line tool for manipulating double-array trie data. It can be used to query, add and remove words in a trie.</p> <h3>The Trie</h3>
<p>The <i>trie</i> argument specifies the name of the trie to manipulate. A trie is stored in a file with `.tri' extension. However, to create a new trie, one needs to prepare a file with `.abm' extension, describing the Unicode ranges of alphabet set of the trie. The ABM defines a set of vectors that map Unicode characters into a continuous range of integers. The mapped integers will be used as internal alphabet for the trie. Such mapping can improve the space allocation within the trie data, regardless of non-continuity of the character set being used, as the mapped range is always continuous.</p>
<p>The ABM file is a plain text file, with each line listing a range of 32-bit Unicodes to be added to the alphabet set, in the format:</p>
<dl> 
 
<dd>[0xSSSS,0xTTTT]</dd>
</dl>
<p>where `0xSSSS' and `0xTTTT' are hexadecimal values of starting and ending character code for the range, respectively.</p>
<p>For example, for a dictionary that contains only English words witout any punctuations, one may prepare `<i>trie</i>.abm' as:</p>
<dl> 
 
<dd>[0x0041,0x005a] <br/> [0x0061,0x007a]</dd>
</dl>
<p>The first line lists the ASCII codes for A-Z, and the second for a-z.</p>
<p>No more than 255 alphabets are allowed in a trie.</p>
<p>The created `.tri' file will incorporate the ABM data. So, the `.abm' file is not required after the first creation, and will be ignored.</p> <h2>COMMANDS</h2>
<p>Available commands are:</p>
<dl> 
<dt><b>add</b> <i>word data</i> ...</dt> 
<dd>Add <i>word</i> to trie, associated with integer <i>data</i>. Arbitrary number of words-data pairs can be given. Two arguments will be read at a time, the first will be treated as <i>word</i>, and the second as <i>data</i>.</dd> 
<dt><b>add-list</b> [ <i>options</i> ] <i>list-file</i></dt> 
<dd>Add words with associated data listed in <i>list-file</i> to trie. The <i>list-file</i> must be a text file listing one word per line. The associated data can be put after the word in the same line, separated with tab (`\t') character. If the data field is omitted, a default value (-1) will be used instead.</dd> 
<dt><b> </b></dt> 
<dd><i>Options</i> are available for this command:</dd>
</dl> <dl> 
<dt><b>-e, --encoding <i>enc</i></b></dt> 
<dd>Specify character encoding of the <i>list-file</i> contents, such as `UTF-8'. If omitted, current locale codeset is assumed.</dd>
</dl> <dl> 
<dt><b>delete</b> <i>word</i> ...</dt> 
<dd>Delete <i>word</i> from trie. Arbitrary number of words to delete can be given.</dd> 
<dt><b>delete-list</b> [ <i>options</i> ] <i>list-file</i></dt> 
<dd>Delete words listed in <i>list-file</i> from trie. The <i>list-file</i> must be a text file listing one word per line.</dd> 
<dt><b> </b></dt> 
<dd><i>Options</i> are available for this command:</dd>
</dl> <dl> 
<dt><b>-e, --encoding <i>enc</i></b></dt> 
<dd>Specify character encoding of the <i>list-file</i> contents, such as `UTF-8'. If omitted, current locale codeset is assumed.</dd>
</dl> <dl> 
<dt><b>query</b> <i>word</i></dt> 
<dd>Search for <i>word</i> in trie. If <i>word</i> exists, its associated data is printed to standard output. Otherwise, error message is printed to standard error, with nothing printed to standard output.</dd> 
<dt><b>list</b></dt> 
<dd>List all words in trie to standard output. The output lists one word-data pair per line, separated with tab (`\t') character, the format appropriate for being <i>list-file</i> for the <b>add-list</b> command.</dd>
</dl> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`--'). A summary of options is included below.</p>
<dl> 
<dt><b>-p, --path <i>dir</i></b></dt> 
<dd>Set trie directory to <i>dir</i> [default=`.']</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>AUTHOR</h2>
<p>libdatrie was written by Theppitak Karoonboonyanan.</p>
<p>This manual page was written by Theppitak Karoonboonyanan &lt;theppitak@gmail.com&gt;.</p>
