---
title: "List::Compare::Functional(3)"
name: "list-compare-functional"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-compare-functional/"
description: "List::Compare::Functional – Compare elements of two or more lists"
---

<p>List::Compare::Functional – Compare elements of two or more lists</p> <h2>VERSION</h2>
<p>This document refers to version 0.55 of List::Compare::Functional. This version was released August 16 2020. The first released version of List::Compare::Functional was v0.21. Its version numbers are set to be consistent with the other parts of the List::Compare distribution.</p> <h3>Notice of Interface Changes</h3>
<p>Certain significant changes to the interface to List::Compare::Functional were made with the introduction of Version 0.25 in April 2004. The documentation immediately below reflects those changes, so if you are first using this module with that or a later version, simply read and follow the documentation below. If, however, you used List::Compare::Functional prior to that version, see the discussion of interface changes farther below: April 2004 Change of Interface.</p> <h2>SYNOPSIS</h2>
<h3>Getting Started</h3><p>List::Compare::Functional exports no subroutines by default.</p><pre><code>    use List::Compare::Functional qw(:originals :aliases);</code></pre><p>will import all publicly available subroutines from List::Compare::Functional. The model for importing just one subroutine from List::Compare::Functional is:</p><pre><code>    use List::Compare::Functional qw( get_intersection );</code></pre><p>It will probably be most convenient for the user to import functions by using one of the two following export tags:</p><pre><code>    use List::Compare::Functional qw(:main :mainrefs);</code></pre><p>The assignment of the various comparison functions to export tags is discussed below.</p><p>For clarity, we shall begin by discussing comparisons of just two lists at a time. Farther below, we shall discuss comparisons among three or more lists at a time.</p><h3>Comparing Two Lists Held in Arrays</h3><ul> <li>Given two lists:  <pre>    @Llist = qw(abel abel baker camera delta edward fargo golfer);
    @Rlist = qw(baker camera delta delta edward fargo golfer hilton);
    </pre> </li> <li>Get those items which appear at least once in both lists (their intersection).  <pre>    @intersection = get_intersection( [ \@Llist, \@Rlist ] );
    </pre> <p>Note that you could place the references to the lists being compared into a named array and then pass &quot;get_intersection()&quot; a reference to that array.</p>  <pre>    @to_be_compared = ( \@Llist, \@Rlist );
    @intersection = get_intersection( \@to_be_compared );
    </pre> <p>Beginning with version 0.29 (May 2004), List::Compare::Functional now offers an additional way of passing arguments to its various functions. If you prefer to see a more explicit delineation among the types of arguments passed to a function, pass a single hash reference which holds the lists being compared in an anonymous array which is the value corresponding to key &quot;lists&quot;:</p>  <pre>    @intersection = get_intersection( {
       lists =&gt; [ \@Llist, \@Rlist ],
    } );
    </pre> </li> <li>Get those items which appear at least once in either list (their union).  <pre>    @union = get_union( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    @union = get_union( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Get those items which appear (at least once) only in the first list.  <pre>    @Lonly = get_unique( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    @Lonly = get_unique( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Get those items which appear (at least once) only in the second list.  <pre>    @Ronly = get_complement( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    @Ronly = get_complement( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>   <pre>    @LorRonly = get_symmetric_difference( [ \@Llist, \@Rlist ] );
    @LorRonly = get_symdiff( [ \@Llist, \@Rlist ] );       # alias
    </pre> <p>or</p>  <pre>    @LorRonly = get_symmetric_difference( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Make a bag of all those items in both lists. The bag differs from the union of the two lists in that it holds as many copies of individual elements as appear in the original lists.  <pre>    @bag = get_bag( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    @bag = get_bag( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>An alternative approach to the above functions: If you do not immediately require an array as the return value of the function call, but simply need a <i>reference</i> to an (anonymous) array, use one of the following parallel functions:  <pre>    $intersection_ref = get_intersection_ref(         [ \@Llist, \@Rlist ] );
    $union_ref        = get_union_ref(                [ \@Llist, \@Rlist ] );
    $Lonly_ref        = get_unique_ref(               [ \@Llist, \@Rlist ] );
    $Ronly_ref        = get_complement_ref(           [ \@Llist, \@Rlist ] );
    $LorRonly_ref     = get_symmetric_difference_ref( [ \@Llist, \@Rlist ] );
    $LorRonly_ref     = get_symdiff_ref(              [ \@Llist, \@Rlist ] );
                            # alias
    $bag_ref          = get_bag_ref(                  [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    $intersection_ref =
        get_intersection_ref(         { lists =&gt; [ \@Llist, \@Rlist ] } );
    $union_ref        =
        get_union_ref(                { lists =&gt; [ \@Llist, \@Rlist ] } );
    $Lonly_ref        =
        get_unique_ref(               { lists =&gt; [ \@Llist, \@Rlist ] } );
    $Ronly_ref        =
        get_complement_ref(           { lists =&gt; [ \@Llist, \@Rlist ] } );
    $LorRonly_ref     =
        get_symmetric_difference_ref( { lists =&gt; [ \@Llist, \@Rlist ] } );
    $LorRonly_ref     =
        get_symdiff_ref(              { lists =&gt; [ \@Llist, \@Rlist ] } );
        # alias
    $bag_ref          =
        get_bag_ref(                  { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Return a true value if the first list ('L' for 'left') is a subset of the second list ('R' for 'right').  <pre>    $LR = is_LsubsetR( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    $LR = is_LsubsetR( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Return a true value if R is a subset of L.  <pre>    $RL = is_RsubsetL( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    $RL = is_RsubsetL( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Return a true value if L and R are equivalent, <i>i.e.,</i> if every element in L appears at least once in R and <i>vice versa</i>.  <pre>    $eqv = is_LequivalentR( [ \@Llist, \@Rlist ] );
    $eqv = is_LeqvlntR( [ \@Llist, \@Rlist ] );            # alias
    </pre> <p>or</p>  <pre>    $eqv = is_LequivalentR( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Return a true value if L and R are disjoint, <i>i.e.,</i> if L and R have no common elements.  <pre>    $disj = is_LdisjointR( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    $disj = is_LdisjointR( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Pretty-print a chart showing whether one list is a subset of the other.  <pre>    print_subset_chart( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    print_subset_chart( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Pretty-print a chart showing whether the two lists are equivalent (same elements found at least once in both).  <pre>    print_equivalence_chart( [ \@Llist, \@Rlist ] );
    </pre> <p>or</p>  <pre>    print_equivalence_chart( { lists =&gt; [ \@Llist, \@Rlist ] } );
    </pre> </li> <li>Determine in <i>which</i> (if any) of the lists a given string can be found. In list context, return a list of those indices in the argument list corresponding to lists holding the string being tested.  <pre>    @memb_arr = is_member_which( [ \@Llist, \@Rlist ] , [ 'abel' ] );
    </pre> <p>or</p>  <pre>    @memb_arr = is_member_which( {
        lists =&gt; [ \@Llist, \@Rlist ],  # value is array reference
        item  =&gt; 'abel',                # value is string
    } );
    </pre> <p>In the example above, @memb_arr will be:</p>  <pre>    ( 0 )
    </pre> <p>because 'abel' is found only in @Al which holds position 0 in the list of arguments passed to &quot;new()&quot;.</p> </li> <li>As with other List::Compare::Functional functions which return a list, you may wish the above function returned a (scalar) reference to an array holding the list:  <pre>    $memb_arr_ref = is_member_which_ref( [ \@Llist, \@Rlist ] , [ 'baker' ] );
    </pre> <p>or</p>  <pre>    $memb_arr_ref = is_member_which_ref( {
        lists =&gt; [ \@Llist, \@Rlist ],  # value is array reference
        item  =&gt; 'baker',               # value is string
    } );
    </pre> <p>In the example above, $memb_arr_ref will be:</p>  <pre>    [ 0, 1 ]
    </pre> <p>because 'baker' is found in @Llist and @Rlist, which hold positions 0 and 1, respectively, in the list of arguments passed to &quot;new()&quot;.</p> <p><b>Note:</b> functions &quot;is_member_which()&quot; and &quot;is_member_which_ref&quot; test only one string at a time and hence take only one argument. To test more than one string at a time see the next function, &quot;are_members_which()&quot;.</p> </li> <li>Determine in &quot;which&quot; (if any) of the lists passed as arguments one or more given strings can be found. The lists beings searched are placed in an array, a reference to which is the first argument passed to &quot;are_members_which()&quot;. The strings to be tested are also placed in an array, a reference to which is the second argument passed to that function.  <pre>    $memb_hash_ref =
        are_members_which( [ \@Llist, \@Rlist ] ,
                           [ qw| abel baker fargo hilton zebra | ]
                         );
    </pre> <p>or</p>  <pre>    $memb_hash_ref = are_members_which( {
        lists =&gt; [ \@Llist, \@Rlist ],                    # value is arrayref
        items =&gt; [ qw| abel baker fargo hilton zebra | ], # value is arrayref
    } );
    </pre> <p>The return value is a reference to a hash of arrays. The key for each element in this hash is the string being tested. Each element's value is a reference to an anonymous array whose elements are those indices in the constructor's argument list corresponding to lists holding the strings being tested. In the examples above, $memb_hash_ref will be:</p>  <pre>    {
         abel     =&gt; [ 0    ],
         baker    =&gt; [ 0, 1 ],
         fargo    =&gt; [ 0, 1 ],
         hilton   =&gt; [    1 ],
         zebra    =&gt; [      ],
    };
    </pre> <p><b>Note:</b> &quot;are_members_which()&quot; can take more than one argument; &quot;is_member_which()&quot; and &quot;is_member_which_ref()&quot; each take only one argument. Unlike those functions, &quot;are_members_which()&quot; returns a hash reference.</p> </li> <li>Determine whether a given string can be found in <i>any</i> of the lists passed as arguments. Return 1 if a specified string can be found in any of the lists and 0 if not.  <pre>    $found = is_member_any( [ \@Llist, \@Rlist ] , [ 'abel' ] );
    </pre> <p>or</p>  <pre>    $found = is_member_any( {
        lists =&gt; [ \@Llist, \@Rlist ], # value is array reference
        item  =&gt; 'abel',               # value is string
    } );
    </pre> <p>In the example above, $found will be 1 because 'abel' is found in one or more of the lists passed as arguments to &quot;new()&quot;.</p> </li> <li>Determine whether a specified string or strings can be found in <i>any</i> of the lists passed as arguments. The lists beings searched are placed in an array, a reference to which is the first argument passed to &quot;are_members_any()&quot;. The strings to be tested are also placed in an array, a reference to which is the second argument passed to that function.  <pre>    $memb_hash_ref =
        are_members_any( [ \@Llist, \@Rlist ] ,
                         [ qw| abel baker fargo hilton zebra | ]
                       );
    </pre> <p>or</p>  <pre>    $memb_hash_ref = are_members_any( {
        lists =&gt; [ \@Llist, \@Rlist ],                    # value is arrayref
        items =&gt; [ qw| abel baker fargo hilton zebra | ], # value is arrayref
    } );
    </pre> <p>The return value is a reference to a hash where an element's key is the string being tested and the element's value is 1 if the string can be found in <i>any</i> of the lists and 0 if not. In the examples above, $memb_hash_ref will be:</p>  <pre>    {
         abel     =&gt; 1,
         baker    =&gt; 1,
         fargo    =&gt; 1,
         hilton   =&gt; 1,
         zebra    =&gt; 0,
    };
    </pre> <p>&quot;zebra&quot;'s value is 0 because &quot;zebra&quot; is not found in either of the lists passed as arguments to &quot;are_members_any()&quot;.</p> </li> <li>Return current List::Compare::Functional version number.  <pre>    $vers = get_version;
    </pre> </li>
</ul><h3>Comparing Three or More Lists Held in Arrays</h3><p>Given five lists:</p><pre><code>    @Al     = qw(abel abel baker camera delta edward fargo golfer);
    @Bob    = qw(baker camera delta delta edward fargo golfer hilton);
    @Carmen = qw(fargo golfer hilton icon icon jerky kappa);
    @Don    = qw(fargo icon jerky);
    @Ed     = qw(fargo icon icon jerky);</code></pre><ul> <li>Get those items which appear at least once in <i>each</i> list (their intersection).  <pre>    @intersection = get_intersection( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    @intersection = get_intersection( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>Get those items which appear at least once in <i>any</i> of the lists (their union).  <pre>    @union = get_union( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or <br/> @union = get_union( { <br/> lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], <br/> } );</p> </li> <li>To get those items which are unique to a particular list, provide &quot;get_unique()&quot; with two array references. The first holds references to the arrays which in turn hold the individual lists being compared. The second holds the index position in the first reference of the particular list under consideration. Example: To get elements unique to @Carmen:  <pre>    @Lonly = get_unique(
                 [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                 [ 2 ]
             );
    </pre> <p>or</p>  <pre>    @Lonly = get_unique( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        item  =&gt; 2,                                      # value is number
    } );
    </pre> <p>If no index position is passed to &quot;get_unique()&quot; it will default to 0 and report items unique to the first list passed to the function. Hence,</p>  <pre>    @Lonly = get_unique( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>is same as:</p>  <pre>    @Lonly = get_unique( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], [ 0 ] );
    </pre> </li> <li>Should you need to identify the items unique to <i>each</i> of the lists under consideration, call &quot;get_unique_all&quot; and get a reference to an array of array references:  <pre>    $unique_all_ref = get_unique_all(
        [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ]
    );
    </pre> <p>or</p>  <pre>    $unique_all_ref = get_unique_all( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>To get those items which appear only in lists <i>other than</i> one particular list, pass two array references to the &quot;get_complement()&quot; function. The first holds references to the arrays which in turn hold the individual lists being compared. The second holds the index position in the first reference of the particular list under consideration. Example: to get all the elements found in lists other than @Don:  <pre>    @Ronly = get_complement(
                 [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                 [ 3 ]
             );
    </pre> <p>or</p>  <pre>    @Ronly = get_complement( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        item  =&gt; 3,                                      # value is number
    } );
    </pre> <p>If no index position is passed to &quot;get_complement()&quot; it will default to 0 and report items found in all lists <i>other than</i> the first list passed to &quot;get_complement()&quot;.</p>  <pre>    @Lonly = get_complement( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>is same as:</p>  <pre>    @Lonly = get_complement( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], [ 0 ] );
    </pre> </li> <li>Should you need to identify the items not found in <i>each</i> of the lists under consideration, call &quot;get_complement_all&quot; and get a reference to an array of array references:  <pre>    $complement_all_ref = get_complement_all(
        [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ]
    );
    </pre> <p>or</p>  <pre>    $complement_all_ref = get_complement_all( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>Get those items which do <i>not</i> appear in <i>more than one</i> of several lists (their symmetric_difference);  <pre>    @LorRonly = get_symmetric_difference( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    @LorRonly = get_symdiff( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] ); # alias
    </pre> <p>or</p>  <pre>    @LorRonly = get_symmetric_difference( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>Get those items found in <i>any</i> of several lists which do <i>not</i> appear in &quot;all&quot; of the lists (<i>i.e.,</i> all items except those found in the intersection of the lists):  <pre>    @nonintersection = get_nonintersection(
                           [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    @nonintersection = get_nonintersection( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>Get those items which appear in <i>more than one</i> of several lists (<i>i.e.,</i> all items except those found in their symmetric difference);  <pre>    @shared = get_shared( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    @shared = get_shared( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>Make a bag of every item found in every list. The bag differs from the union of the two lists in that it holds as many copies of individual elements as appear in the original lists.  <pre>    @bag = get_bag( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    @bag = get_bag( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
    } );
    </pre> </li> <li>An alternative approach to the above functions: If you do not immediately require an array as the return value of the function, but simply need a <i>reference</i> to an array, use one of the following parallel functions:  <pre>    $intersection_ref    = get_intersection_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $union_ref           = get_union_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $Lonly_ref           = get_unique_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $Ronly_ref           = get_complement_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $LorRonly_ref        = get_symmetric_difference_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $LorRonly_ref        = get_symdiff_ref(            # alias
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $nonintersection_ref = get_nonintersection_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $shared_ref          = get_shared_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    $bag_ref             = get_bag_ref(
                             [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> </li> <li>To determine whether one particular list is a subset of another of the lists passed to the function, pass to &quot;is_LsubsetR()&quot; two array references. The first of these is a reference to an array of array references, the arrays holding the lists under consideration. The second is a reference to a two-element array consisting of the index of the presumed subset, followed by the index position of the presumed superset. A true value (1) is returned if the first (left-hand) element in the second reference list is a subset of the second (right-hand) element; a false value (0) is returned otherwise. <p>Example: To determine whether @Ed is a subset of @Carmen, call:</p>  <pre>    $LR = is_LsubsetR(
              [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
              [ 4, 2 ]
          );
    </pre> <p>or</p>  <pre>    $LR = is_LsubsetR( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        pair  =&gt; [ 4, 2 ],                               # value is arrayref
    } );
    </pre> <p>If only the first reference (to the array of lists) is passed to &quot;is_LsubsetR&quot;, then the function's second argument defaults to &quot;(0,1)&quot; and compares the first two lists passed to the constructor. So,</p>  <pre>    $LR = is_LsubsetR([ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>... is equivalent to:</p>  <pre>    $LR = is_LsubsetR([ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], [0,1] );
    </pre> </li> <li>To reverse the order in which the particular lists are evaluated for superset/subset status, call &quot;is_RsubsetL&quot;:  <pre>    $RL = is_RsubsetL([ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], [2,4] );
    </pre> <p>or</p>  <pre>    $RL = is_RsubsetL( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
        pair  =&gt; [ 2, 4 ],
    } );
    </pre> </li> <li>List::Compare::Functional considers two lists to be equivalent if every element in one list appears at least once in R and <i>vice versa</i>. To determine whether one particular list passed to the function is equivalent to another of the lists passed to the function, provide &quot;is_LequivalentR()&quot; with two array references. The first is a reference to an array of array references, the arrays holding the lists under consideration. The second of these is a reference to a two-element array consisting of the two lists being tested for equivalence. A true value (1) is returned if the lists are equivalent; a false value (0) is returned otherwise. <p>Example: To determine whether @Don and @Ed are equivalent, call:</p>  <pre>    $eqv = is_LequivalentR(
               [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
               [3,4]
           );
    $eqv = is_LeqvlntR(                                # alias
               [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
               [3,4]
           );
    </pre> <p>or</p>  <pre>    $eqv = is_LequivalentR( {
        items =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
        pair  =&gt; [3,4],
    } );
    </pre> <p>If no arguments are passed, &quot;is_LequivalentR&quot; defaults to &quot;[0,1]&quot; and compares the first two lists passed to the function. So,</p>  <pre>    $eqv = is_LequivalentR( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>... translates to:</p>  <pre>    $eqv = is_LequivalentR( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], [0,1] );
    </pre> </li> <li>To determine whether any two of the lists passed to the function are disjoint from one another (<i>i.e.,</i> have no common members), provide &quot;is_LdisjointR()&quot; with two array references. The first is a reference to an array of array references, the arrays holding the lists under consideration. The second of these is a reference to a two-element array consisting of the two lists being tested for disjointedness. A true value (1) is returned if the lists are disjoint; a false value (0) is returned otherwise. <p>Example: To determine whether @Don and @Ed are disjoint, call:</p>  <pre>    $disj = is_LdisjointR(
               [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
               [3,4]
           );
    </pre> <p>or</p>  <pre>    $disj = is_LdisjointR( {
        items =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
        pair  =&gt; [3,4]
    } );
    </pre> </li> <li>Pretty-print a chart showing the subset relationships among the various source lists:  <pre>    print_subset_chart( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    print_subset_chart( { lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] } );
    </pre> </li> <li>Pretty-print a chart showing the equivalence relationships among the various source lists:  <pre>    print_equivalence_chart( [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] );
    </pre> <p>or</p>  <pre>    print_equivalence_chart( { lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ] } );
    </pre> </li> <li>Determine in <i>which</i> (if any) of several lists a given string can be found. Pass two array references, the first of which holds references to arrays holding the lists under consideration, and the second of which holds a single-item list consisting of the string being tested.  <pre>    @memb_arr = is_member_which(
                    [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                    [ 'abel' ]
                );
    </pre> <p>or</p>  <pre>    @memb_arr = is_member_which( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        item  =&gt; 'abel',                                 # value is string
    } );
    </pre> <p>In list context, return a list of those indices in the function's argument list corresponding to lists holding the string being tested. In the example above, @memb_arr will be:</p>  <pre>    ( 0 )
    </pre> <p>because 'abel' is found only in @Al which holds position 0 in the list of arguments passed to &quot;is_member_which()&quot;.</p> </li> <li>As with other List::Compare::Functional functions which return a list, you may wish the above function returned a reference to an array holding the list:  <pre>    $memb_arr_ref = is_member_which_ref(
                        [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                        [ 'jerky' ]
                    );
    </pre> <p>or</p>  <pre>    $memb_arr_ref = is_member_which_ref( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        item  =&gt; 'jerky',                                # value is string
    } );
    </pre> <p>In the example above, $memb_arr_ref will be:</p>  <pre>    [ 3, 4 ]
    </pre> <p>because 'jerky' is found in @Don and @Ed, which hold positions 3 and 4, respectively, in the list of arguments passed to &quot;is_member_which()&quot;.</p> <p><b>Note:</b> functions &quot;is_member_which()&quot; and &quot;is_member_which_ref&quot; test only one string at a time and hence take only one element in the second array reference argument. To test more than one string at a time see the next function, &quot;are_members_which()&quot;.</p> </li> <li>Determine in &quot;which&quot; (if any) of several lists one or more given strings can be found. Pass two array references, the first of which holds references to arrays holding the lists under consideration, and the second of which holds a list of the strings being tested.  <pre>    $memb_hash_ref = are_members_which(
                         [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                         [ qw| abel baker fargo hilton zebra | ]
                     );
    </pre> <p>or</p>  <pre>    $memb_hash_ref = are_members_which( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],  # value is arrayref
        items =&gt; [ qw| abel baker fargo hilton zebra | ], # value is arrayref
    } );
    </pre> <p>The return valus is a reference to a hash of arrays. In this hash, each element's value is a reference to an anonymous array whose elements are those indices in the argument list corresponding to lists holding the strings being tested. In the two examples above, $memb_hash_ref will be:</p>  <pre>    {
         abel     =&gt; [ 0             ],
         baker    =&gt; [ 0, 1          ],
         fargo    =&gt; [ 0, 1, 2, 3, 4 ],
         hilton   =&gt; [    1, 2       ],
         zebra    =&gt; [               ],
    };
    </pre> <p><b>Note:</b> &quot;are_members_which()&quot; tests more than one string at a time. Hence, its second array reference argument can take more than one element. &quot;is_member_which()&quot; and &quot;is_member_which_ref()&quot; each take only one element in their second array reference arguments. &quot;are_members_which()&quot; returns a hash reference; the other functions return either a list or a reference to an array holding that list, depending on context.</p> </li> <li>Determine whether a given string can be found in <i>any</i> of several lists. Pass two array references, the first of which holds references to arrays holding the lists under consideration, and the second of which holds a single-item list of the string being tested.  <pre>    $found = is_member_any(
                    [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                    [ 'abel' ]
                );
    </pre> <p>or</p>  <pre>    $found = is_member_any( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ], # value is arrayref
        item  =&gt; 'abel',                                 # value is string
    } );
    </pre> <p>The return value is 1 if a specified string can be found in <i>any</i> of the lists and 0 if not. In the example above, $found will be 1 because &quot;abel&quot; is found in one or more of the lists passed as arguments to &quot;is_member_any()&quot;.</p> </li> <li>Determine whether a specified string or strings can be found in <i>any</i> of several lists. Pass two array references, the first of which holds references to arrays holding the lists under consideration, and the second of which holds a list of the strings being tested.  <pre>    $memb_hash_ref = are_members_any(
                         [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],
                         [ qw| abel baker fargo hilton zebra | ]
                     );
    </pre> <p>or</p>  <pre>    $memb_hash_ref = are_members_any( {
        lists =&gt; [ \@Al, \@Bob, \@Carmen, \@Don, \@Ed ],  # value is arrayref
        items =&gt; [ qw| abel baker fargo hilton zebra | ], # value is arrayref
    } );
    </pre> <p>The return value is a reference to a hash where an element's key is the string being tested and the element's value is 1 if the string can be found in any of the lists and 0 if not. In the example above, $memb_hash_ref will be:</p>  <pre>    {
         abel     =&gt; 1,
         baker    =&gt; 1,
         fargo    =&gt; 1,
         hilton   =&gt; 1,
         zebra    =&gt; 0,
    };
    </pre> <p>&quot;zebra&quot;'s value is 0 because &quot;zebra&quot; is not found in any of the lists passed as arguments to &quot;are_members_any()&quot;.</p> </li> <li>Return current List::Compare::Functional version number:  <pre>    $vers = get_version;
    </pre> </li>
</ul><h3>Comparing Lists Held in Seen-Hashes</h3><p>What is a seen-hash? A seen-hash is a typical Perl implementation of a look-up table: a hash where the value for a given element represents the number of times the element's key is observed in a list. For the purposes of List::Compare::Functional, what is crucial is whether an item is observed in a list or not; how many times the item occurs in a list is, with one exception, irrelevant. (That exception is the "get_bag()" function and its fraternal twin "get_bag_ref()". In this case only, the key in each element of the seen-hash is placed in the bag the number of times indicated by the value of that element.) The value of an element in a List::Compare seen-hash must be a positive integer, but whether that integer is 1 or 1,000,001 is immaterial for all List::Compare::Functional functions except forming a bag.</p><p>The two lists compared above were represented by arrays; references to those arrays were passed to the various List::Compare::Functional functions. They could, however, have been represented by seen-hashes such as the following and passed in exactly the same manner to the various functions.</p><pre><code>    %Llist = (
        abel   =&gt; 2,
        baker  =&gt; 1,
        camera =&gt; 1,
        delta  =&gt; 1,
        edward =&gt; 1,
        fargo  =&gt; 1,
        golfer =&gt; 1,
    );
    %Rlist = (
        baker  =&gt; 1,
        camera =&gt; 1,
        delta  =&gt; 2,
        edward =&gt; 1,
        fargo  =&gt; 1,
        golfer =&gt; 1,
        hilton =&gt; 1,
    );
    @intersection = get_intersection( [ \%Llist, \%Rlist ] );
    @union        = get_union(        [ \%Llist, \%Rlist ] );
    @complement   = get_complement(   [ \%Llist, \%Rlist ] );</code></pre><p>and so forth.</p><p>To compare three or more lists simultaneously, provide the appropriate List::Compare::Functional function with a first array reference holding a list of three or more references to seen-hashes. Thus,</p><pre><code>    @union = get_intersection( [ \%Alpha, \%Beta, \%Gamma ] );</code></pre><p>The 'single hashref' format for List::Compare::Functional functions is also available when passing seen-hashes as arguments. Examples:</p><pre><code>    @intersection = get_intersection( {
        lists =&gt; [ \%Alpha, \%Beta, \%Gamma ],
    } );
    @Ronly = get_complement( {
        lists =&gt; [ \%Alpha, \%Beta, \%Gamma ],
        item  =&gt; 3,
    } );
    $LR = is_LsubsetR( {
        lists =&gt; [ \%Alpha, \%Beta, \%Gamma ],
        pair  =&gt; [ 4, 2 ],
    } );
    $memb_hash_ref = are_members_any( {
        lists =&gt; [ \%Alpha, \%Beta, \%Gamma ],
        items =&gt; [ qw| abel baker fargo hilton zebra | ],
    } );</code></pre><h3>Faster Results with the Unsorted Option</h3><p>By default, List::Compare::Function functions return lists sorted in Perl's default ASCII-betical mode. Sorting entails a performance cost, and if you do not need a sorted list and do not wish to pay this performance cost, you may call the following List::Compare::Function functions with the 'unsorted' option:</p><pre><code>    @intersection = get_intersection(        '-u',  [ \@Llist, \@Rlist ] );
    @union        = get_union(               '-u',  [ \@Llist, \@Rlist ] );
    @Lonly        = get_unique(              '-u',  [ \@Llist, \@Rlist ] );
    @Ronly        = get_complement(          '-u',  [ \@Llist, \@Rlist ] );
    @LorRonly     = get_symmetric_difference('-u',  [ \@Llist, \@Rlist ] );
    @bag          = get_bag(                 '-u',  [ \@Llist, \@Rlist ] );</code></pre><p>For greater readability, the option may be spelled out:</p><pre><code>    @intersection = get_intersection('--unsorted',  [ \@Llist, \@Rlist ] );</code></pre><p>or</p><pre><code>    @intersection = get_intersection( {
        unsorted =&gt; 1,
        lists    =&gt; [ \@Llist, \@Rlist ],
    } );</code></pre><p>Should you need a reference to an unsorted list as the return value, you may call the unsorted option as follows:</p><pre><code>    $intersection_ref = get_intersection_ref(
                            '-u',         [ \@Llist, \@Rlist ] );
    $intersection_ref = get_intersection_ref(
                            '--unsorted', [ \@Llist, \@Rlist ] );</code></pre><h2>DISCUSSION</h2> <h3>General Comments</h3>
<p>List::Compare::Functional is a non-object-oriented implementation of very common Perl code used to determine interesting relationships between two or more lists at a time. List::Compare::Functional is based on the same author's List::Compare module found in the same CPAN distribution. List::Compare::Functional is closely modeled on the ''Accelerated'' mode in List::Compare.</p>
<p>For a discussion of the antecedents of this module, see the discussion of the history and development of this module in the documentation to List::Compare.</p> <h3>List::Compare::Functional's Export Tag Groups</h3>
<p>By default, List::Compare::Functional exports no functions. You may import individual functions into your main package but may find it more convenient to import via export tag groups. Four such groups are currently defined:</p>

<pre>    use List::Compare::Functional qw(:main)
    use List::Compare::Functional qw(:mainrefs)
    use List::Compare::Functional qw(:originals)
    use List::Compare::Functional qw(:aliases)
</pre>
<ul> <li>Tag group &quot;:main&quot; includes what, in the author's opinion, are the six List::Compare::Functional subroutines mostly likely to be used:  <pre>    get_intersection()
    get_union()
    get_unique()
    get_complement()
    get_symmetric_difference()
    is_LsubsetR()
    </pre> </li> <li>Tag group &quot;:mainrefs&quot; includes five of the six subroutines found in &quot;:main&quot; -- all except &quot;is_LsubsetR()&quot; -- in the form in which they return references to arrays rather than arrays proper:  <pre>    get_intersection_ref()
    get_union_ref()
    get_unique_ref()
    get_complement_ref()
    get_symmetric_difference_ref()
    </pre> </li> <li>Tag group &quot;:originals&quot; includes all List::Compare::Functional subroutines in their 'original' form, <i>i.e.</i>, no aliases for those subroutines:  <pre>    get_intersection
    get_intersection_ref
    get_union
    get_union_ref
    get_unique
    get_unique_ref
    get_unique_all
    get_complement
    get_complement_ref
    get_complement_all
    get_symmetric_difference
    get_symmetric_difference_ref
    get_shared
    get_shared_ref
    get_nonintersection
    get_nonintersection_ref
    is_LsubsetR
    is_RsubsetL
    is_LequivalentR
    is_LdisjointR
    is_member_which
    is_member_which_ref
    are_members_which
    is_member_any
    are_members_any
    print_subset_chart
    print_equivalence_chart
    get_bag
    get_bag_ref
    </pre> </li> <li>Tag group &quot;:aliases&quot; contains all List::Compare::Functional subroutines which are aliases for subroutines found in tag group &quot;:originals&quot;. These are provided simply for less typing.  <pre>    get_symdiff
    get_symdiff_ref
    is_LeqvlntR
    </pre> </li>
</ul> <h3>April 2004 Change of Interface</h3>
<p><b>Note:</b> You can skip this section unless you used List::Compare::Functional prior to the release of Version 0.25 in April 2004.</p>
<p>Version 0.25 initiated a significant change in the interface to this module's various functions. In order to be able to accommodate comparisons among more than two lists, it was necessary to change the type of arguments passed to the various functions. Whereas previously a typical List::Compare::Functional function would be called like this:</p>

<pre>    @intersection = get_intersection( \@Llist, \@Rlist ); # SUPERSEDED
</pre>
<p>... now the references to the lists being compared must now be placed within a wrapper array (anonymous or named), a reference to which is now passed to the function, like so:</p>

<pre>    @intersection = get_intersection( [ \@Llist, \@Rlist ] );
</pre>
<p>... or, alternatively:</p>

<pre>    @to_be_compared = (\@Llist, \@Rlist);
    @intersection = get_intersection( \@to_be_compared );
</pre>
<p>In a similar manner, List::Compare::Functional functions could previously take arguments in the form of references to 'seen-hashes' instead of references to arrays:</p>

<pre>    @intersection = get_intersection( \%h0, \%h1 );
</pre>
<p>(See above for discussion of seen-hashes.) Now, those references to seen-hashes must be placed within a wrapper array (anonymous or named), a reference to which is passed to the function, like so:</p>

<pre>    @intersection = get_intersection( [ \%h0, \%h1 ] );
</pre>
<p>Also, in a similar manner, some List::Compare::Functional functions previously took arguments in addition to the lists being compared. These arguments were simply passed as scalars, like this:</p>

<pre>    @memb_arr = is_member_which(\@Llist, \@Rlist, 'abel');
</pre>
<p>Now these arguments must also be placed within a wrapper array (anonymous or named), a reference to which is now passed to the function, like so:</p>

<pre>    @memb_arr = is_member_which( [ \@Llist, \@Rlist ], [ 'abel' ] );
</pre>
<p>... or, alternatively:</p>

<pre>    @to_be_compared = (\@Llist, \@Rlist);
    @opts = ( 'abel' );
    @memb_arr = is_member_which( \@to_be_compared, \@opts );
</pre>
<p>As in previous versions, for a speed boost the user may provide the '-u' or '--unsorted' option as the <i>first</i> argument to some List::Compare::Functional functions. Using this option, the &quot;get_intersection()&quot; function above would appear as:</p>

<pre>    @intersection = get_intersection( '-u', [ \@Llist, \@Rlist ] );
</pre>
<p>... or, alternatively:</p>

<pre>    @intersection = get_intersection( '--unsorted', [ \@Llist, \@Rlist ] );
</pre>
<p>The arguments to <i>any</i> List::Compare::Functional function will therefore consist possibly of the unsorted option, and then of either one or two references to arrays, the first of which is a reference to an array of arrays or an array of seen-hashes.</p> <h2>AUTHOR</h2>
<p>James E. Keenan (jkeenan@cpan.org). When sending correspondence, please include 'List::Compare::Functional' or 'List-Compare-Functional' in your subject line.</p>
<p>Creation date: May 20, 2002. Last modification date: August 16 2020. Copyright (c) 2002-20 James E. Keenan. United States. All rights reserved. This is free software and may be distributed under the same terms as Perl itself.</p>
