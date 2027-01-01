---
title: "PPI::Find(3)"
name: "ppi-find"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-find/"
description: "PPI::Find – Object version of the Element->find method"
---

<p>PPI::Find – Object version of the Element-&gt;find method</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create the Find object
  my $Find = PPI::Find-&gt;new( \&amp;wanted );
  
  # Return all matching Elements as a list
  my @found = $Find-&gt;in( $Document );
  
  # Can we find any matching Elements
  if ( $Find-&gt;any_matches($Document) ) {
        print "Found at least one matching Element";
  }
  
  # Use the object as an iterator
  $Find-&gt;start($Document) or die "Failed to execute search";
  while ( my $token = $Find-&gt;match ) {
        ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>PPI::Find is the primary PDOM searching class in the core PPI package.</p> <h3>History</h3>
<p>It became quite obvious during the development of PPI that many of the modules that would be built on top of it were going to need large numbers of saved, storable or easily creatable search objects that could be reused a number of times.</p>
<p>Although the internal -&gt;find method provides a basic ability to search, it is by no means thorough. PPI::Find attempts to resolve this problem.</p> <h3>Structure and Style</h3>
<p>PPI::Find provides a similar API to the popular File::Find::Rule module for file searching, but without the ability to assemble queries.</p>
<p>The implementation of a separate PPI::Find::Rule sub-class that does provide this ability is left as an exercise for the reader.</p> <h3>The &amp;wanted function</h3>
<p>At the core of each PPI::Find object is a &quot;wanted&quot; function that is passed a number of arguments and returns a value which controls the flow of the search.</p>
<p>As the search executes, each Element will be passed to the wanted function in depth-first order.</p>
<p>It will be provided with two arguments. The current Element to test as $_[0], and the top-level Element of the search as $_[1].</p>
<p>The &amp;wanted function is expected to return 1 (positive) if the Element matches the condition, 0 (false) if it does not, and undef (undefined) if the condition does not match, and the Find search should not descend to any of the current Element's children.</p>
<p>Errors should be reported from the &amp;wanted function via die, which will be caught by the Find object and returned as an error.</p> <h2>METHODS</h2> <h3>new &amp;wanted</h3>
<p>The &quot;new&quot; constructor takes a single argument of the &amp;wanted function, as described above and creates a new search.</p>
<p>Returns a new PPI::Find object, or &quot;undef&quot; if not passed a CODE reference.</p> <h3>clone</h3>
<p>The &quot;clone&quot; method creates another instance of the same Find object.</p>
<p>The cloning is done safely, so if your existing Find object is in the middle of an iteration, the cloned Find object will not also be in the iteration and can be safely used independently.</p>
<p>Returns a duplicate PPI::Find object.</p> <h3>in $Document [, array_ref =&gt; 1 ]</h3>
<p>The &quot;in&quot; method starts and completes a full run of the search.</p>
<p>It takes as argument a single PPI::Element object which will serve as the top of the search process.</p>
<p>Returns a list of PPI::Element objects that match the condition described by the &amp;wanted function, or the null list on error.</p>
<p>You should check the -&gt;errstr method for any errors if you are returned the null list, which may also mean simply that no Elements were found that matched the condition.</p>
<p>Because of this need to explicitly check for errors, an alternative return value mechanism is provide. If you pass the &quot;array_ref =&gt; 1&quot; parameter to the method, it will return the list of matched Elements as a reference to an ARRAY. The method will return false if no elements were matched, or &quot;undef&quot; on error.</p>
<p>The -&gt;errstr method can still be used to get the error message as normal.</p> <h3>start $Element</h3>
<p>The &quot;start&quot; method lets the Find object act as an iterator. The method is passed the parent PPI::Element object as for the &quot;in&quot; method, but does not accept any parameters.</p>
<p>To simplify error handling, the entire search is done at once, with the results cached and provided as-requested.</p>
<p>Returns true if the search completes, and false on error.</p> <h3>match</h3>
<p>The &quot;match&quot; method returns the next matching Element in the iteration.</p>
<p>Returns a PPI::Element object, or &quot;undef&quot; if there are no remaining Elements to be returned.</p> <h3>finish</h3>
<p>The &quot;finish&quot; method provides a mechanism to end iteration if you wish to stop the iteration prematurely. It resets the Find object and allows it to be safely reused.</p>
<p>A Find object will be automatically finished when &quot;match&quot; returns false. This means you should only need to call &quot;finish&quot; when you stop iterating early.</p>
<p>You may safely call this method even when not iterating and it will return without failure.</p>
<p>Always returns true</p> <h3>errstr</h3>
<p>The &quot;errstr&quot; method returns the error messages when a given PPI::Find object fails any action.</p>
<p>Returns a string, or &quot;undef&quot; if there is no error.</p> <h2>TO DO</h2>
<p>- Implement the PPI::Find::Rule class</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
