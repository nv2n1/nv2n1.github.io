---
title: "Lintian::Data::JoinedLines(3)"
name: "lintian-data-joinedlines"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-data-joinedlines/"
description: "Lintian::Data::JoinedLines – Lintian interface to query lists of keywords"
---

<p>Lintian::Data::JoinedLines – Lintian interface to query lists of keywords</p> <h2>SYNOPSIS</h2>
<pre><code>    my $keyword;
    my $list = Lintian::Data::JoinedLines-&gt;new('type');
    if ($list-&gt;recognizes($keyword)) {
        # do something ...
    }
    my $hash = Lintian::Data::JoinedLines-&gt;new('another-type', qr{\s++});
    if ($hash-&gt;value($keyword) &gt; 1) {
        # do something ...
    }
    if ($list-&gt;value($keyword) &gt; 1) {
        # do something ...
    }
    my @keywords = $list-&gt;all_entries;
    if ($list-&gt;matches_any($keyword)) {
        # do something ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Data::JoinedLines provides a way of loading a list of keywords or key/value pairs from a file in the Lintian root and then querying that list. The lists are stored in the <i>data</i> directory of the Lintian root and consist of one keyword or key/value pair per line. Blank lines and lines beginning with &quot;#&quot; are ignored. Leading and trailing whitespace is stripped.</p>
<p>If requested, the lines are split into key/value pairs with a given separator regular expression. Otherwise, keywords are taken verbatim as they are listed in the file and may include spaces.</p>
<p>This module allows lists such as menu sections, doc-base sections, obsolete packages, package fields, and so forth to be stored in simple, easily editable files.</p>
<p>NB: By default Lintian::Data::JoinedLines is lazy and defers loading of the data file until it is actually needed.</p> <h3>Interface for the CODE argument</h3>
<p>This section describes the interface between for the CODE argument for the class method new.</p>
<p>The sub will be called once for each key/pair with three arguments, KEY, VALUE and CURVALUE. The first two are the key/value pair parsed from the data file and CURVALUE is current value associated with the key. CURVALUE will be &quot;undef&quot; the first time the sub is called with that KEY argument.</p>
<p>The sub can then modify VALUE in some way and return the new value for that KEY. If CURVALUE is not &quot;undef&quot;, the sub may return &quot;undef&quot; to indicate that the current value should still be used. It is not permissible for the sub to return &quot;undef&quot; if CURVALUE is &quot;undef&quot;.</p>
<p>Where Perl semantics allow it, the sub can modify CURVALUE and the changes will be reflected in the result. As an example, if CURVALUE is a hashref, new keys can be inserted etc.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>dataset</dt> 
 
<dt>&quot;keyorder&quot;</dt> 
 
<dt>all_entries</dt> 
<dd>Returns all keywords listed in the data file as a list in original order. In a scalar context, returns the number of keywords.</dd> 
<dt>recognizes (KEY)</dt> 
<dd>Returns true if KEY was listed in the data file represented by this Lintian::Data::JoinedLines instance and false otherwise.</dd> 
<dt>resembles (KEY)</dt> 
<dd>Returns true if the data file contains a key that is a case-insensitive match to KEY, and false otherwise.</dd> 
<dt>value (KEY)</dt> 
<dd>Returns the value attached to KEY if it was listed in the data file represented by this Lintian::Data::JoinedLines instance and the undefined value otherwise.</dd> 
<dt>matches_any(KEYWORD[, MODIFIERS])</dt> 
<dd>Returns true if KEYWORD matches any regular expression listed in the data file. The optional MODIFIERS serve as modifiers on all regexes.</dd> 
<dt>load</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt>LINTIAN_INCLUDE_DIR/data</dt> 
<dd>The files loaded by this module must be located in this directory. Relative paths containing a &quot;/&quot; are permitted, so files may be organized in subdirectories in this directory. <p>Note that lintian supports multiple LINTIAN_INCLUDE_DIRs.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), &lt;https://lintian.debian.org/manual/section-2.6.html&gt;</p>
