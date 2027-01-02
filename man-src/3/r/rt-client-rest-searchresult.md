---
title: "RT::Client::REST::SearchResult(3)"
name: "rt-client-rest-searchresult"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-searchresult/"
description: "RT::Client::REST::SearchResult – search results object."
---

<p>RT::Client::REST::SearchResult – search results object.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  my $iterator = $search-&gt;get_iterator;
  my $count = $iterator-&gt;count;
  while (defined(my $obj = &amp;$iterator)) {
    # do something with the $obj
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a representation of a search result. This is the type of the object you get back when you call method search() on RT::Client::REST::Object-derived objects. It makes it easy to iterate over results and find out just how many there are.</p> <h2>METHODS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>Returns the number of search results. This number will always be the same unless you stick your fat dirty fingers into the object and abuse it. This number is not affected by calls to get_iterator().</dd> 
<dt><b>get_iterator</b></dt> 
<dd>Returns a reference to a subroutine which is used to iterate over the results. <p>Evaluating it in scalar context, returns the next object or &quot;undef&quot; if all the results have already been iterated over. Note that for each object to be instantiated with correct values, <b>retrieve()</b> method is called on the object before returning it to the caller.</p> <p>Evaluating the subroutine reference in list context returns a list of all results fully instantiated. WARNING: this may be expensive, as each object is issued <b>retrieve()</b> method. Subsequent calls to the iterator result in empty list.</p> <p>You may safely mix calling the iterator in scalar and list context. For example:</p>  <pre>  $iterator = $search-&gt;get_iterator;
  $first = &amp;$iterator;
  $second = &amp;$iterator;
  @the_rest = &amp;$iterator;
    </pre> <p>You can get as many iterators as you want -- they will not step on each other's toes.</p> </dd> 
<dt><b>new</b></dt> 
<dd>You should not have to call it yourself, but just for the sake of completeness, here are the arguments:  <pre>  my $search = RT::Client::REST::SearchResult-&gt;new(
    ids =&gt; [1 .. 10],
    object =&gt; sub {       # Yup, that's a closure.
      RT::Client::REST::Ticket-&gt;new(
        id =&gt; shift,
        rt =&gt; $rt,
      );
    },
  );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST::Object, RT::Client::REST.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
