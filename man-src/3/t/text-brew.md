---
title: "Text::Brew(3)"
name: "text-brew"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-brew/"
description: "Text::Brew – An implementation of the Brew edit distance"
---

<p>Text::Brew – An implementation of the Brew edit distance</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::Brew qw(distance);
 my ($distance,$arrayref_edits)=distance("four","foo");
 my $sequence=join",",@$arrayref_edits;
 print "The Brew distance for (four,foo) is $distance\n";
 print "obtained with the edits: $sequence\n\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Brew edit distance that is very close to the dynamic programming technique used for the Wagner-Fischer (and so for the Levenshtein) edit distance. Please look at the module references below. For more information about the Brew edit distance see: &lt;http://ling.ohio-state.edu/~cbrew/795M/string-distance.html&gt;</p>
<p>The difference here is that you have separated costs for the DELetion and INSertion operations (but with the default to 1 for both, you obtain the Levenshtein edit distance). But the most interesting feature is that you can obtain the description of the edits needed to transform the first string into the second one (not vice versa: here DELetions are separated from INSertions). The difference from the original algorithm by Chris Brew is that I have added the SUBST operation, making it different from MATCH operation.</p>
<p>The symbols used here are:</p>

<pre> INITIAL that is the INITIAL operation (i.e. NO operation)
 MATCH   that is the MATCH operation (0 is the default cost)
 SUBST   that is the SUBSTitution operation (1 is the default cost)
 DEL     that is the DELetion operation (1 is the default cost)
 INS     that is the INSertion operation (1 is the default cost)
</pre>
<p>and you can change the default costs (see below).</p>
<p>You can make INS and DEL the same operation in a simple way:</p>

<pre> 1) give both the same cost
 2) change the output string DEL to INS/DEL (o whatever)
 3) change the output string INS to INS/DEL (o whatever)
</pre> <h3>USAGE</h3>
<pre> use strict;
 use Text::Brew qw(distance);
 my ($distance,$arrayref_edits)=distance(&quot;four&quot;,&quot;foo&quot;);
 my $sequence=join&quot;,&quot;,@$arrayref_edits;
 print &quot;The Brew distance for (four,foo) is $distance\n&quot;;
 print &quot;obtained with the edits: $sequence\n\n&quot;;
 my $string1=&quot;foo&quot;;
 my @strings=(&quot;four&quot;,&quot;foo&quot;,&quot;bar&quot;);
 my (@dist,@edits);
 foreach my $string2 (@strings) {
        my ($dist,$edits)=distance($string1,$string2);
        push @dist,$dist;
        push @edits,(join &quot;,&quot;,@$edits);
 }
 foreach my $i (0 .. $#strings) {
        print &quot;The Brew distance for ($string1,$strings[$i]) is $dist[$i]\n&quot;;
        print &quot;obtained with the edits: $edits[$i]\n\n&quot;;
 }
</pre> <h3>OPTIONAL PARAMETERS</h3>
<pre> distance($string1,$string2,{-cost=&gt;[0,2,1,1],-output=&gt;'edits'});
 -output
 accepted values are:   
        distance        means that the distance returns 
                        only the numeric distance
                                        
        both    the distance returns both the 
                numeric distance and the array of the edits
        edits   means that the distance returns only the 
                array of the edits
 Default output is 'both'.
 -cost
 accepted value is an array with 4 elements: 
 1st is the cost for the MATCH
 2nd is the cost for the INS (INSertion)
 3rd is the cost for the DEL (DELetion)
 4th is the cost for the SUBST (SUBSTitution)
 Default array is [0,1,1,1] .
 Examples are:
 my $distance=distance(&quot;four&quot;,&quot;foo&quot;,{-output=&gt;'distance'});
 print &quot;The Brew distance for (four,foo) is $distance\n\n&quot;;
 my $arrayref_edits=distance(&quot;four&quot;,&quot;foo&quot;,{-output=&gt;'edits'});
 my $sequence=join&quot;,&quot;,@$arrayref_edits;
 print &quot;The Brew sequence for (four,foo) is $sequence\n\n&quot;;
 my ($distance,$arrayref_edits)=distance(&quot;four&quot;,&quot;foo&quot;,{-cost=&gt;[0,2,1,1]});
 my $sequence=join&quot;,&quot;,@$arrayref_edits;
 print &quot;The Brew distance for (four,foo) is $distance\n&quot;;
 print &quot;obtained with the edits: $sequence\n\n&quot;;
 ($distance,$arrayref_edits)=distance(&quot;foo&quot;,&quot;four&quot;,{-cost=&gt;[0,2,1,1]});
 $sequence=join&quot;,&quot;,@$arrayref_edits;
 print &quot;The Brew distance for (foo,four) is $distance\n&quot;;
 print &quot;obtained with the edits: $sequence\n\n&quot;;
</pre> <h2>CREDITS</h2>
<p>All the credits goes to Chris Brew the author of the algorithm.</p> <h2>THANKS</h2>
<p>Many thanks to Stefano L. Rodighiero &lt;<i>larsen at perlmonk.org</i>&gt; for the suggestions.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 Dree Mistrut &lt;<i>dree@friuli.to</i>&gt;</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. You can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;Text::Levenshtein&quot;, &quot;Text::WagnerFischer&quot;</p>
