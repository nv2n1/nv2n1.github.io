---
title: "Pod::Index::Search(3)"
name: "pod-index-search"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-index-search/"
description: "Pod::Index::Search – Search for keywords in an indexed pod"
---

<p>Pod::Index::Search – Search for keywords in an indexed pod</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Index::Search;
    my $q = Pod::Index::Search-&gt;new;
    my @results = $q-&gt;search('getprotobyname');
    for my $r (@results) {
        printf "%s\t%s\n", $r-&gt;podname, $r-&gt;line;
        print $r-&gt;pod;
    }
    my @subtopics = $q-&gt;subtopics('operator');</code></pre><h2>DESCRIPTION</h2>
<p>This module searches an index created by Pod::Index::Builder. Search results are returned as Pod::Index::Entry objects.</p>
<p>It is also possible to search for subtopics for a keyword. For example, a search for &quot;operator&quot; might return things like</p>

<pre>    operator, conditional
    operator, filetest
    operator, logical
    operator, precedence
    operator, relational
</pre>
<p>The subtopics returned are simple strings.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $q = Pod::Index::Search-&gt;new(%args);
    </pre> <p>Create a new search object. Possible arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;fh&quot;</dt> 
<dd>The filehandle of the index to use. If omitted, &quot;perlindex::DATA&quot; is used.</dd> 
<dt>&quot;filename&quot;</dt> 
<dd>The filename of the index to use. Note that you can specify either &quot;fh&quot; or filename, but not both.</dd> 
<dt>&quot;filemap&quot;</dt> 
<dd>A subroutine reference that takes a podname and returns a filename. A simple example might be:  <pre>    sub {
        my $podname = shift;
        return &quot;/usr/lib/perl5/5.8.7/pod/$podname.pod&quot;;
    }
    </pre> <p>The podname is in colon-delimited Perl package syntax.</p> <p>The default &quot;filemap&quot; returns the first file in @INC that seems to have the proper documentation (either a .pod or .pm file).</p> </dd> 
<dt>&quot;nocase&quot;</dt> 
<dd>If true, the search will be case-insensitive.</dd>
</dl> 
<dl> 
<dt>search($keyword)</dt> 
<dd>Do the actual search in the index. Returns a list of search results, as Pod::Index::Entry objects.</dd> 
<dt>subtopics($keyword, %options)</dt> 
<dd> <pre>    my @topics = $q-&gt;subtopics('operator');
    my @topics = $q-&gt;subtopics('operator', deep =&gt; 1);
    </pre> <p>Lists the subtopics for a given keyword. If &quot;deep&quot; is given, it includes all subtopics; otherwise, only the first level of subtopics is included.</p> </dd>
</dl> <h2>VERSION</h2>
<p>0.14</p> <h2>SEE ALSO</h2>
<p>Pod::Index::Entry, Pod::Index::Builder</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
