---
title: "DBM_Filter::encode(3)"
name: "dbm_filter-encode"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter-encode/"
description: "DBM_Filter::encode – filter for DBM_Filter"
---

<p>DBM_Filter::encode – filter for DBM_Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, ODBM_File
    use DBM_Filter ;
    $db = tie %hash, ...
    $db-&gt;Filter_Push('encode' =&gt; 'iso-8859-16');</code></pre><h2>DESCRIPTION</h2>
<p>This DBM filter allows you to choose the character encoding will be store in the DBM file. The usage is</p>

<pre>    $db-&gt;Filter_Push('encode' =&gt; ENCODING);
</pre>
<p>where &quot;ENCODING&quot; must be a valid encoding name that the Encode module recognises.</p>
<p>A fatal error will be thrown if:</p>
<dl> 
<dt>1.</dt> 
<dd>The Encode module is not available.</dd> 
<dt>2.</dt> 
<dd>The encoding requested is not supported by the Encode module.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DBM_Filter, perldbmfilter, Encode</p> <h2>AUTHOR</h2>
<p>Paul Marquess pmqs@cpan.org</p>
