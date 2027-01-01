---
title: "Algorithm::Dependency(3)"
name: "algorithm-dependency"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency/"
description: "Algorithm::Dependency – Base class for implementing various dependency trees"
---

<p>Algorithm::Dependency – Base class for implementing various dependency trees</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>SYNOPSIS</h2>
<p>Typical Usage: Ordering based on dependency requirements</p><pre><code>  use Algorithm::Dependency::Ordered;
  use Algorithm::Dependency::Source::HoA;
  
  my $deps = {
    core  =&gt; [ ],
    a     =&gt; [ 'core' ],
    b     =&gt; [ 'a' ]
    this  =&gt; [ ],
    that  =&gt; [ ],
  };
  my $deps_source = Algorithm::Dependency::Source::HoA-&gt;new( $deps );
  my $dep = Algorithm::Dependency::Ordered-&gt;new(
    source   =&gt; $deps_source,
    selected =&gt; [ 'this', 'that' ], # Items we have processed elsewhere or have already satisfied
  )
  or die 'Failed to set up dependency algorithm';
  my $also = $dep-&gt;schedule_all();
  # Returns: ['core', 'a', 'b'] -- ie: installation-order. Whereas using base
  # Algorithm::Dependency would return sorted ['a', 'b', 'core']
  my $also = $dep-&gt;schedule( 'b' );
  # Returns: ['core', 'a', 'b'] -- installation order, including ourselves
  my $also = $dep-&gt;depends( 'b' );
  # Returns: ['a', 'core'] -- sorted order, not including ourselves</code></pre><p>Base Classes</p><pre><code>  use Algorithm::Dependency;
  use Algorithm::Dependency::Source::File;
  
  # Load the data from a simple text file
  my $data_source = Algorithm::Dependency::Source::File-&gt;new( 'foo.txt' );
  
  # Create the dependency object, and indicate the items that are already
  # selected/installed/etc in the database
  my $dep = Algorithm::Dependency-&gt;new(
      source   =&gt; $data_source,
      selected =&gt; [ 'This', 'That' ]
  ) or die 'Failed to set up dependency algorithm';
  
  # For the item 'Foo', find out the other things we also have to select.
  # This WON'T include the item we selected, 'Foo'.
  my $also = $dep-&gt;depends( 'Foo' );
  print $also
        ? "By selecting 'Foo', you are also selecting the following items: "
                . join( ', ', @$also )
        : "Nothing else to select for 'Foo'";
  
  # Find out the order we need to act on the items in.
  # This WILL include the item we selected, 'Foo'.
  my $schedule = $dep-&gt;schedule( 'Foo' );</code></pre><h2>DESCRIPTION</h2>
<p>Algorithm::Dependency is a framework for creating simple read-only dependency hierarchies, where you have a set of items that rely on other items in the set, and require actions on them as well.</p>
<p>Despite the most visible of these being software installation systems like the CPAN installer, or Debian apt-get, they are useful in other situations. This module intentionally uses implementation-neutral words, to avoid confusion.</p> <h3>Terminology</h3>
<p>The term &quot;ITEM&quot; refers to a single entity, such as a single software package, in the overall set of possible entities. Internally, this is a fairly simple object. See Algorithm::Dependency::Item for details.</p>
<p>The term &quot;SELECT&quot; means that a particular item, for your purposes, has already been acted up in the required way. For example, if the software package had already been installed, and didn't need to be re-installed, it would be &quot;SELECTED&quot;.</p>
<p>The term &quot;SOURCE&quot; refers to a location that contains the master set of items. This will be very application specific, and might be a flat file, some form of database, the list of files in a folder, or generated dynamically.</p> <h3>General Description</h3>
<p>Algorithm::Dependency implements algorithms relating to dependency hierarchies. To use this framework, all you need is a source for the master list of all the items, and a list of those already selected. If your dependency hierarchy doesn't require the concept of items that are already selected, simply don't pass anything to the constructor for it.</p>
<p>Please note that the class Algorithm::Dependency does NOT implement an ordering, for speed and simplicity reasons. That is, the &quot;schedule&quot; it provides is not in any particular order. If item 'A' depends on item 'B', it will not place B before A in the schedule. This makes it unsuitable for things like software installers, as they typically would need B to be installed before A, or the installation of A would fail.</p>
<p>For dependency hierarchies requiring the items to be acted on in a particular order, either top down or bottom up, see Algorithm::Dependency::Ordered. It should be more applicable for your needs. This is the the subclass you would probably use to implement a simple ( non-versioned ) package installation system. Please note that an ordered hierarchy has additional constraints. For example, circular dependencies ARE legal in a non-ordered hierarchy, but ARE NOT legal in an ordered hierarchy.</p> <h3>Extending</h3>
<p>A module for creating a source from a simple flat file is included. For details see Algorithm::Dependency::Source::File. Information on creating a source for your particular use is in Algorithm::Dependency::Source.</p> <h2>METHODS</h2> <h3>new %args</h3>
<p>The constructor creates a new context object for the dependency algorithms to act in. It takes as argument a series of options for creating the object.</p>
<dl> 
<dt>source =&gt; $Source</dt> 
<dd>The only compulsory option is the source of the dependency items. This is an object of a subclass of Algorithm::Dependency::Source. In practical terms, this means you will create the source object before creating the Algorithm::Dependency object.</dd> 
<dt>selected =&gt; [ 'A', 'B', 'C', etc... ]</dt> 
<dd>The &quot;selected&quot; option provides a list of those items that have already been 'selected', acted upon, installed, or whatever. If another item depends on one in this list, we don't have to include it in the output of the &quot;schedule&quot; or &quot;depends&quot; methods.</dd> 
<dt>ignore_orphans =&gt; 1</dt> 
<dd>Normally, the item source is expected to be largely perfect and error free. An 'orphan' is an item name that appears as a dependency of another item, but doesn't exist, or has been deleted. <p>By providing the &quot;ignore_orphans&quot; flag, orphans are simply ignored. Without the &quot;ignore_orphans&quot; flag, an error will be returned if an orphan is found.</p> </dd>
</dl>
<p>The &quot;new&quot; constructor returns a new Algorithm::Dependency object on success, or &quot;undef&quot; on error.</p> <h3>source</h3>
<p>The &quot;source&quot; method retrieves the Algorithm::Dependency::Source object for the algorithm context.</p> <h3>selected_list</h3>
<p>The &quot;selected_list&quot; method returns, as a list and in alphabetical order, the list of the names of the selected items.</p> <h3>selected $name</h3>
<p>Given an item name, the &quot;selected&quot; method will return true if the item is selected, false is not, or &quot;undef&quot; if the item does not exist, or an error occurs.</p> <h3>item $name</h3>
<p>The &quot;item&quot; method fetches and returns the item object, as specified by the name argument.</p>
<p>Returns an Algorithm::Dependency::Item object on success, or &quot;undef&quot; if an item does not exist for the argument provided.</p> <h3>depends $name1, ..., $nameN</h3>
<p>Given a list of one or more item names, the &quot;depends&quot; method will return a reference to an array containing a list of the names of all the OTHER items that also have to be selected to meet dependencies.</p>
<p>That is, if item A depends on B and C then the &quot;depends&quot; method would return a reference to an array with B and C. ( &quot;[ 'B', 'C' ]&quot; )</p>
<p>If multiple item names are provided, the same applies. The list returned will not contain duplicates.</p>
<p>The method returns a reference to an array of item names on success, a reference to an empty array if no other items are needed, or &quot;undef&quot; on error.</p>
<p>NOTE: The result of &quot;depends&quot; is ordered by an internal &quot;sort&quot; irrespective of the ordering provided by the dependency handler. Use Algorithm::Dependency::Ordered and &quot;schedule&quot; to use the most common ordering (process sequence)</p> <h3>schedule $name1, ..., $nameN</h3>
<p>Given a list of one or more item names, the &quot;depends&quot; method will return, as a reference to an array, the ordered list of items you should act upon in whichever order this particular dependency handler uses - see Algorithm::Dependency::Ordered for one that implements the most common ordering (process sequence).</p>
<p>This would be the original names provided, plus those added to satisfy dependencies, in the preferred order of action. For the normal algorithm, where order it not important, this is alphabetical order. This makes it easier for someone watching a program operate on the items to determine how far you are through the task and makes any logs easier to read.</p>
<p>If any of the names you provided in the arguments is already selected, it will not be included in the list.</p>
<p>The method returns a reference to an array of item names on success, a reference to an empty array if no items need to be acted upon, or &quot;undef&quot; on error.</p> <h3>schedule_all;</h3>
<p>The &quot;schedule_all&quot; method acts the same as the &quot;schedule&quot; method, but returns a schedule that selected all the so-far unselected items.</p> <h2>TO DO</h2>
<p>Add the &quot;check_source&quot; method, to verify the integrity of the source.</p>
<p>Possibly add Algorithm::Dependency::Versions, to implement an ordered dependency tree with versions, like for perl modules.</p>
<p>Currently readonly. Make the whole thing writable, so the module can be used as the core of an actual dependency application, as opposed to just being a tool.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency::Ordered, Algorithm::Dependency::Item, Algorithm::Dependency::Source, Algorithm::Dependency::Source::File</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mark Murawski &lt;markm@intellasoft.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
