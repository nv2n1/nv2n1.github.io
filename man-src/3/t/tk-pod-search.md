---
title: "Tk::Pod::Search(3)"
name: "tk-pod-search"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-search/"
description: "Tk::Pod::Search – Widget to access perlindex Pod full text index"
---

<p>Tk::Pod::Search – Widget to access perlindex Pod full text index</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pod::Search;
    ...
    $widget = $parent-&gt;PodSearch( ... );
    ...
    $widget-&gt;configure( -search =&gt; WORDS_TO_SEARCH );</code></pre><h2>DESCRIPTION</h2>
<p>GUI interface to the full Pod text indexer <b>perlindex</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>Class:</b> Search</dt> 
 
<dt><b>Member:</b> search</dt> 
 
<dt><b>Option:</b> -search</dt> 
<dd>Expects a list of words (or a whitespace separated list).</dd> 
<dt><b>Class:</b> undef</dt> 
 
<dt><b>Member:</b> undef</dt> 
 
<dt><b>Option:</b> -command</dt> 
<dd>Defines a call back that is called when the use selects a Pod file. It gets the full path name of the Pod file as argument.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$widget</i><i></i>-&gt;<b>method1</b><i>(...,?...?)</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p>Tk::Pod::Text, tkpod, perlindex, Tk::Pod, Tk::Pod::Search_db</p> <h2>KEYWORDS</h2>
<p>widget, tk, pod, search, full text</p> <h2>AUTHOR</h2>
<p>Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt;</p>
<p>Current maintainer is Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1997-1998 Achim Bohnet. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
