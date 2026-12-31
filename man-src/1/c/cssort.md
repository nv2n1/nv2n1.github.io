---

title: "cssort(1)"
name: "cssort"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cssort/"
description: "cssort – Czech sort"
---

<p>cssort -- Czech sort</p> <h2>FORMAT</h2>
<p>cssort [ &quot;-c&quot;<b>list</b> | &quot;-f&quot;<b>list</b> [&quot;-d&quot;<b>regexp</b>]] [files ...]</p> <h2>SYNOPSIS</h2>
<pre><code>        cssort -c10-15,50-,25-45 &lt; file 
        cssort -f3,5-6 &lt; file 
        cssort -f3,5-6 -s: &lt; file</code></pre><h2>DESCRIPTION</h2>
<p>Cssort is a utility that sorts input lines according to rules used in the Czech language. You can run it without any options, then it just uses whole lines for sorting. With the options, it's possible to specify parts of the lines to be used for comparison.</p>
<dl> 
<dt><b>list</b></dt> 
<dd>A comma-separated list of integer field numbers or field ranges. The are indexed from 1 and if a range is open (eg. &quot;5-&quot;), it means all remaining fields from the starting number.</dd> 
<dt><b>-c</b></dt> 
<dd>Stands for columns and the list that follows specifies byte ranges on the line. You will probably use this option to sort data with fixed width fields.</dd> 
<dt><b>-f</b></dt> 
<dd>Fields that will be used for sort.</dd> 
<dt><b>-d</b></dt> 
<dd>Delimiter that separates fields in the <b>-f</b> option. It is a Perl regular expression, the default is &quot;[ \t]+&quot;, which means any number of spaces or tabs in a row.</dd>
</dl>
<p>The program assumes ISO-8859-2 encoding. Some way to specify another input encoding will come in the next versions. If you need to sort files with different encodings, you might want to check the <b>cstocs</b> conversion utility.</p> <h2>SEE ALSO</h2>
<p><b>Cz::Sort</b>(3), <b>cstocs</b>(1).</p> <h2>AUTHOR</h2>
<p>Jan Pazdziora</p>
