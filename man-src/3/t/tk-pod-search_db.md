---
title: "Tk::Pod::Search_db(3)"
name: "tk-pod-search_db"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-search_db/"
description: "Tk::Pod::Search_db – dirty OO wrapper for \"perlindex\"'s search functionality"
---

<p>Tk::Pod::Search_db – dirty OO wrapper for &quot;perlindex&quot;'s search functionality</p> <h2>SYNOPSIS</h2>
<pre><code>    ** THIS IS ALPHA SOFTWARE everything may and should change **
    **   stuff here is more a scratch pad than docomentation!  **
    use Tk::Pod::Search_db;
    ...
    $idx = Tk::Pod::Search_db-&gt;new?(INDEXDIR)?;
    ...
    @hits = $idx-&gt;searchWords(WORD1,...); # @hits is a list of
                                             # relpath1,score1,...  where
                                             # score is increasing
    $prefix = $idx-&gt;prefix();
    @word = Tk::Pod::Search_db::normalize(STRING1,...);</code></pre><h2>DESCRIPTION</h2>
<p>Module to search Pod documentation. Before you can use the module one should create the indices with &quot;perlindex -index&quot;.</p> <h2>MISSING</h2>
<p>Enable options like -maxhits (currently = 15). Solve PREFIX dependency. Interface for @stop and @unknown also as methods return lists for last searchWords call?</p>
<p>Lots more ...</p> <h2>METHODS</h2>
<dl> 
<dt>$idx = Tk::Pod::Search_db-&gt;new(INDEXDIR)</dt> 
<dd>Interface may change to support options like -maxhits</dd> 
<dt>$idx-&gt;seachWords(WORD1?,...?)</dt> 
<dd>search for WORD(s). Return a list of  <pre>  relpath1, score1, relpath2, score2, ...
    </pre> <p>or empty list if no match is found.</p> </dd> 
<dt>$pathprefix = $idx-&gt;<b>pathprefix()</b></dt> 
<dd>The return path prefix and $relpath give together the full path name of the Pod documentation.  <pre>        $fullpath = $patchprefix . '/' . $relpath
    </pre> <p><b>Note:</b> Should make it easy to use Tk::Pod::Search with perlindex but index specific prefix handling is a mess up to know.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>tkpod, perlindex, perlpod, Tk::Pod::Search</p> <h2>AUTHORS</h2>
<p>Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt;</p>
<p>Most of the code here is borrowed from perlindex written by Ulrich Pfeifer &lt;<i>Ulrich.Pfeifer@de.uu.net</i>&gt;.</p>
<p>Current maintainer is Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1997-1998 Achim Bohnet. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
