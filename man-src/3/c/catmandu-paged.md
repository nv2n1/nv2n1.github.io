---
title: "Catmandu::Paged(3)"
name: "catmandu-paged"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-paged/"
description: "Catmandu::Paged – Base class for packages that need paging result sets"
---

<p>Catmandu::Paged – Base class for packages that need paging result sets</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a package that needs page calculation
    package MyPackage;
    use Moo;
    with 'Catmandu::Paged';
    sub start {
        12; # Starting result
    }
    sub limit  {
        10; # Number of results per page
    }
    sub total {
        131237128371; # Total number of results;
    }
    package main;
    my $x = MyPackage-&gt;new;
    printf "Start page: %s\n" , $x-&gt;first_page;
    printf "Last page: %s\n" , $x-&gt;last_page;
    printf "Current page: %s\n" , $x-&gt;page;
    printf "Next page: %s\n" , $x-&gt;next_page;</code></pre><h2>DESCRIPTION</h2>
<p>Packages that use Catmandu::Paged as base class and implement the methods &quot;start&quot;, &quot;limit&quot; and &quot;total&quot; get for free methods that can be used to do page calculation.</p> <h2>OVERWRITE METHODS</h2>
<dl> 
<dt><b>start()</b></dt> 
<dd>Returns the index of the first item in a result page.</dd> 
<dt><b>limit()</b></dt> 
<dd>Returns the number of results in a page.</dd> 
<dt><b>total()</b></dt> 
<dd>Returns the total number of search results.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>first_page</dt> 
<dd>Returns the index the first page in a search result containing 0 or more pages.</dd> 
<dt>last_page</dt> 
<dd>Returns the index of the last page in a search result containing 0 or more pages.</dd> 
<dt>page_size</dt> 
<dd>Returns the number items on the current page.</dd> 
<dt>page</dt> 
<dd>Returns the current page index.</dd> 
<dt>previous_page</dt> 
<dd>Returns the previous page index.</dd> 
<dt>next_page</dt> 
<dd>Returns the next page index.</dd> 
<dt>first_on_page</dt> 
<dd>Returns the result index of the first result on the page.</dd> 
<dt>page_ranges</dt> 
 
<dt>pages_in_spread</dt> 
<dd>Returns the previous pages and next pages, depending on the current position in the result set.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Hits</p>
