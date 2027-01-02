---
title: "perlindex(1)"
name: "perlindex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlindex/"
description: "perlindex – index and query perl manual pages"
---

<p>perlindex – index and query perl manual pages</p> <h2>SYNOPSIS</h2>
<pre><code>    perlindex -index
    perlindex tell me where the flowers are</code></pre><h2>DESCRIPTION</h2>
<p>&quot;&quot;perlindex -index&quot;&quot; generates an AnyDBM_File index which can be searched with free text queries &quot;&quot;perlindex&quot; <i>a verbose query</i>&quot;.</p>
<p>Each word of the query is searched in the index and a score is generated for each document containing it. Scores for all words are added and the documents with the highest score are printed. All words are stemed with Porters algorithm (see Text::English) before indexing and searching happens.</p>
<p>The score is computed as:</p>

<pre>    $score{$document} += $tf{$word,$document}/$maxtf{$document}
                         * log ($N/$n{$word});
</pre>
<p>where</p>
<dl> 
<dt>$N</dt> 
<dd>is the number of documents in the index,</dd> 
<dt>$n{$word}</dt> 
<dd>is the number of documents containing the <i>word</i>,</dd> 
<dt>$tf{$word,$document}</dt> 
<dd>is the number of occurrences of <i>word</i> in the <i>document</i>, and</dd> 
<dt>$maxtf{$document}</dt> 
<dd>is the maximum frequency of any word in <i>document</i>.</dd>
</dl> <h2>OPTIONS</h2>
<p>All options may be abbreviated.</p>
<dl> 
<dt><b>-maxhits</b> maxhits</dt> 
<dd>Maximum numer of hits to display. Default is 15.</dd> 
<dt><b>-menu</b></dt> 
 
<dt><b>-nomenu</b></dt> 
<dd>Use the matches as menu for calling &quot;man&quot;. Default is <b>-menu</b>.q</dd> 
<dt><b>-cbreak</b></dt> 
 
<dt><b>-nocbreak</b></dt> 
<dd>Switch to cbreak in menu mode or don't. <b>-cbreak</b> is the default.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Generates additional information which query words have been not found in the database and which words of the query are stopwords.</dd> 
<dt><b>-conf</b></dt> 
<dd>Use another config than the default config (/etc/perlindex/config).</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    perlindex foo bar
    1  3.735 lib/pod/perlbot.pod
    2  2.640 lib/pod/perlsec.pod
    3  2.153 lib/pod/perldata.pod
    4  1.920 lib/Symbol.pm
    5  1.802 lib/pod/perlsub.pod
    6  1.586 lib/Getopt/Long.pm
    7  1.190 lib/File/Path.pm
    8  1.042 lib/pod/perlop.pod
    9  0.857 lib/pod/perlre.pod
    a  0.830 lib/Shell.pm
    b  0.691 lib/strict.pm
    c  0.691 lib/Carp.pm
    d  0.680 lib/pod/perlpod.pod
    e  0.680 lib/File/Find.pm
    f  0.626 lib/pod/perlsyn.pod
    Enter Number or 'q'&gt;
</pre>
<p>Hitting the keys 1 to &quot;f&quot; will display the corresponding manual page. Hitting &quot;q&quot; quits. All other keys display this manual page.</p> <h2>FILES</h2>
<p>The index will be generated in your man directory. Strictly speaking in &quot;$Config{man1direxp}/..&quot;</p>

<pre>    The following files will be generated:
    index_fn           # docid -&gt; (max frequency, filename)
    index_idf          # term  -&gt; number of documents containing term
    index_if           # term  -&gt; (docid, frequency)*
    index_seen         # fn    -&gt; indexed?
</pre> <h2>AUTHOR</h2>
<p>Ulrich Pfeifer &lt;<i>pfeifer@ls6.informatik.uni-dortmund.de</i>&gt;</p>
