---
title: "Data::Pageset(3)"
name: "data-pageset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-pageset/"
description: "Data::Pageset – Page numbering and page sets"
---

<p>Data::Pageset – Page numbering and page sets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Pageset;
  my $page_info = Data::Pageset-&gt;new({
    'total_entries'       =&gt; $total_entries, 
    'entries_per_page'    =&gt; $entries_per_page, 
    # Optional, will use defaults otherwise.
    'current_page'        =&gt; $current_page,
    'pages_per_set'       =&gt; $pages_per_set,
    'mode'                =&gt; 'fixed', # default, or 'slide'
  });
  # General page information
  print "         First page: ", $page_info-&gt;first_page, "\n";
  print "          Last page: ", $page_info-&gt;last_page, "\n";
  print "          Next page: ", $page_info-&gt;next_page, "\n";
  print "      Previous page: ", $page_info-&gt;previous_page, "\n";
  # Results on current page
  print "First entry on page: ", $page_info-&gt;first, "\n";
  print " Last entry on page: ", $page_info-&gt;last, "\n";
  # Can add in the pages per set after the object is created
  $page_info-&gt;pages_per_set($pages_per_set);
  
  # Page set information
  print "First page of previous page set: ",  $page_info-&gt;previous_set, "\n";
  print "    First page of next page set: ",  $page_info-&gt;next_set, "\n";
  
  # Print the page numbers of the current set
  foreach my $page (@{$page_info-&gt;pages_in_set()}) {
    if($page == $page_info-&gt;current_page()) {
      print "&lt;b&gt;$page&lt;/b&gt; ";
    } else {
      print "$page ";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>The object produced by Data::Pageset can be used to create page navigation, it inherits from Data::Page and has access to all methods from this object.</p>
<p>In addition it also provides methods for dealing with set of pages, so that if there are too many pages you can easily break them into chunks for the user to browse through.</p>
<p>You can even choose to view page numbers in your set in a 'sliding' fassion.</p>
<p>The object can easily be passed to a templating system such as Template Toolkit or be used within a script.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use Data::Pageset;
  my $page_info = Data::Pageset-&gt;new({
    'total_entries'       =&gt; $total_entries, 
    'entries_per_page'    =&gt; $entries_per_page, 
    # Optional, will use defaults otherwise.
    'current_page'        =&gt; $current_page,
    'pages_per_set'       =&gt; $pages_per_set,
    'mode'                =&gt; 'slide', # default fixed
  });
</pre>
<p>This is the constructor of the object, it requires an anonymous hash containing the 'total_entries', how many data units you have, and the number of 'entries_per_page' to display. Optionally the 'current_page' (defaults to page 1) and pages_per_set (how many pages to display, defaults to 10) can be added.</p>
<p>The mode (which defaults to 'fixed') determins how the paging will work, for example with 10 pages_per_set and the current_page set to 18 you will get the following results:</p>
<p><i>Fixed:</i></p>
<dl> 
<dt>Pages in set:</dt> 
<dd>11,12,13,14,15,16,17,18,19,20</dd> 
<dt>Previous page set:</dt> 
<dd>1</dd> 
<dt>Next page set:</dt> 
<dd>21</dd>
</dl>
<p><i>Slide:</i></p>
<dl> 
<dt>Pages in set:</dt> 
<dd>14,15,16,17,18,19,20,21,22,23</dd> 
<dt>Previous page set:</dt> 
<dd>9</dd> 
<dt>Next page set:</dt> 
<dd>24</dd>
</dl>
<p>You can not change modes once the object is created.</p> <h3><b>current_page()</b></h3>
<pre>  $page_info-&gt;current_page($page_num);
</pre>
<p>This method sets the current_page to the argument supplied, it can also be set in the constructor, but you may want to reuse the object if printing out multiple pages. It will then return the page number once set.</p>
<p>If this method is called without any arguments it returns the current page number.</p> <h3><b>pages_per_set()</b></h3>
<pre>  $page_info-&gt;pages_per_set($number_of_pages_per_set);
</pre>
<p>Calling this method initalises the calculations required to use the paging methods below. The value can also be passed into the constructor method <b>new()</b>.</p>
<p>If called without any arguments it will return the current number of pages per set.</p> <h3><b>previous_set()</b></h3>
<pre>  print &quot;Back to previous set which starts at &quot;, $page_info-&gt;previous_set(), &quot;\n&quot;;
</pre>
<p>This method returns the page number at the start of the previous page set. undef is return if pages_per_set has not been set.</p> <h3><b>next_set()</b></h3>
<pre>  print &quot;Next set starts at &quot;, $page_info-&gt;next_set(), &quot;\n&quot;;
</pre>
<p>This method returns the page number at the start of the next page set. undef is return if pages_per_set has not been set.</p> <h3><b>pages_in_set()</b></h3>
<pre>  foreach my $page_num (@{$page_info-&gt;pages_in_set()}) {
    print &quot;Page: $page_num \n&quot;;
  }
</pre>
<p>This method returns an array ref of the the page numbers within the current set. undef is return if pages_per_set has not been set.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Leo Lapworth &quot;&lt;LLAP@cuckoo.org&gt;&quot;</p> <h2>REPOSITORY</h2>
<p>http://github.com/ranguard/data-pageset</p> <h2>CONTRIBUTORS</h2>
<p>Ryan D Johnson &quot;&lt;ryan@innerfence.com&gt;&quot; PLOBBES</p> <h2>SEE ALSO</h2>
<p>Data::Page.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007, Leo Lapworth</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
