---

title: "perllol(1)"
name: "perllol"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perllol/"
description: "perllol – Manipulating Arrays of Arrays in Perl"
---

<p>perllol – Manipulating Arrays of Arrays in Perl</p> <h2>DESCRIPTION</h2> <h3>Declaration and Access of Arrays of Arrays</h3>
<p>The simplest two-level data structure to build in Perl is an array of arrays, sometimes casually called a list of lists. It's reasonably easy to understand, and almost everything that applies here will also be applicable later on with the fancier data structures.</p>
<p>An array of an array is just a regular old array @AoA that you can get at with two subscripts, like &quot;$AoA[3][2]&quot;. Here's a declaration of the array:</p>

<pre>    use v5.10;  # so we can use say()
    # assign to our array, an array of array references
    @AoA = (
           [ &quot;fred&quot;, &quot;barney&quot;, &quot;pebbles&quot;, &quot;bambam&quot;, &quot;dino&quot;, ],
           [ &quot;george&quot;, &quot;jane&quot;, &quot;elroy&quot;, &quot;judy&quot;, ],
           [ &quot;homer&quot;, &quot;bart&quot;, &quot;marge&quot;, &quot;maggie&quot;, ],
    );
    say $AoA[2][1];
  bart
</pre>
<p>Now you should be very careful that the outer bracket type is a round one, that is, a parenthesis. That's because you're assigning to an @array, so you need parentheses. If you wanted there <i>not</i> to be an @AoA, but rather just a reference to it, you could do something more like this:</p>

<pre>    # assign a reference to array of array references
    $ref_to_AoA = [
        [ &quot;fred&quot;, &quot;barney&quot;, &quot;pebbles&quot;, &quot;bambam&quot;, &quot;dino&quot;, ],
        [ &quot;george&quot;, &quot;jane&quot;, &quot;elroy&quot;, &quot;judy&quot;, ],
        [ &quot;homer&quot;, &quot;bart&quot;, &quot;marge&quot;, &quot;maggie&quot;, ],
    ];
    say $ref_to_AoA-&gt;[2][1];
  bart
</pre>
<p>Notice that the outer bracket type has changed, and so our access syntax has also changed. That's because unlike C, in perl you can't freely interchange arrays and references thereto. $ref_to_AoA is a reference to an array, whereas @AoA is an array proper. Likewise, $AoA[2] is not an array, but an array ref. So how come you can write these:</p>

<pre>    $AoA[2][2]
    $ref_to_AoA-&gt;[2][2]
</pre>
<p>instead of having to write these:</p>

<pre>    $AoA[2]-&gt;[2]
    $ref_to_AoA-&gt;[2]-&gt;[2]
</pre>
<p>Well, that's because the rule is that on adjacent brackets only (whether square or curly), you are free to omit the pointer dereferencing arrow. But you cannot do so for the very first one if it's a scalar containing a reference, which means that $ref_to_AoA always needs it.</p> <h3>Growing Your Own</h3>
<p>That's all well and good for declaration of a fixed data structure, but what if you wanted to add new elements on the fly, or build it up entirely from scratch?</p>
<p>First, let's look at reading it in from a file. This is something like adding a row at a time. We'll assume that there's a flat file in which each line is a row and each word an element. If you're trying to develop an @AoA array containing all these, here's the right way to do that:</p>

<pre>    while (&lt;&gt;) {
        @tmp = split;
        push @AoA, [ @tmp ];
    }
</pre>
<p>You might also have loaded that from a function:</p>

<pre>    for $i ( 1 .. 10 ) {
        $AoA[$i] = [ somefunc($i) ];
    }
</pre>
<p>Or you might have had a temporary variable sitting around with the array in it.</p>

<pre>    for $i ( 1 .. 10 ) {
        @tmp = somefunc($i);
        $AoA[$i] = [ @tmp ];
    }
</pre>
<p>It's important you make sure to use the &quot;[ ]&quot; array reference constructor. That's because this wouldn't work:</p>

<pre>    $AoA[$i] = @tmp;   # WRONG!
</pre>
<p>The reason that doesn't do what you want is because assigning a named array like that to a scalar is taking an array in scalar context, which means just counts the number of elements in @tmp.</p>
<p>If you are running under &quot;use strict&quot; (and if you aren't, why in the world aren't you?), you'll have to add some declarations to make it happy:</p>

<pre>    use strict;
    my(@AoA, @tmp);
    while (&lt;&gt;) {
        @tmp = split;
        push @AoA, [ @tmp ];
    }
</pre>
<p>Of course, you don't need the temporary array to have a name at all:</p>

<pre>    while (&lt;&gt;) {
        push @AoA, [ split ];
    }
</pre>
<p>You also don't have to use <b>push()</b>. You could just make a direct assignment if you knew where you wanted to put it:</p>

<pre>    my (@AoA, $i, $line);
    for $i ( 0 .. 10 ) {
        $line = &lt;&gt;;
        $AoA[$i] = [ split &quot; &quot;, $line ];
    }
</pre>
<p>or even just</p>

<pre>    my (@AoA, $i);
    for $i ( 0 .. 10 ) {
        $AoA[$i] = [ split &quot; &quot;, &lt;&gt; ];
    }
</pre>
<p>You should in general be leery of using functions that could potentially return lists in scalar context without explicitly stating such. This would be clearer to the casual reader:</p>

<pre>    my (@AoA, $i);
    for $i ( 0 .. 10 ) {
        $AoA[$i] = [ split &quot; &quot;, scalar(&lt;&gt;) ];
    }
</pre>
<p>If you wanted to have a $ref_to_AoA variable as a reference to an array, you'd have to do something like this:</p>

<pre>    while (&lt;&gt;) {
        push @$ref_to_AoA, [ split ];
    }
</pre>
<p>Now you can add new rows. What about adding new columns? If you're dealing with just matrices, it's often easiest to use simple assignment:</p>

<pre>    for $x (1 .. 10) {
        for $y (1 .. 10) {
            $AoA[$x][$y] = func($x, $y);
        }
    }
    for $x ( 3, 7, 9 ) {
        $AoA[$x][20] += func2($x);
    }
</pre>
<p>It doesn't matter whether those elements are already there or not: it'll gladly create them for you, setting intervening elements to &quot;undef&quot; as need be.</p>
<p>If you wanted just to append to a row, you'd have to do something a bit funnier looking:</p>

<pre>    # add new columns to an existing row
    push $AoA[0]-&gt;@*, &quot;wilma&quot;, &quot;betty&quot;;   # explicit deref
</pre> <h3>Access and Printing</h3>
<p>Now it's time to print your data structure out. How are you going to do that? Well, if you want only one of the elements, it's trivial:</p>

<pre>    print $AoA[0][0];
</pre>
<p>If you want to print the whole thing, though, you can't say</p>

<pre>    print @AoA;         # WRONG
</pre>
<p>because you'll get just references listed, and perl will never automatically dereference things for you. Instead, you have to roll yourself a loop or two. This prints the whole structure, using the shell-style <b>for()</b> construct to loop across the outer set of subscripts.</p>

<pre>    for $aref ( @AoA ) {
        say &quot;\t [ @$aref ],&quot;;
    }
</pre>
<p>If you wanted to keep track of subscripts, you might do this:</p>

<pre>    for $i ( 0 .. $#AoA ) {
        say &quot;\t elt $i is [ @{$AoA[$i]} ],&quot;;
    }
</pre>
<p>or maybe even this. Notice the inner loop.</p>

<pre>    for $i ( 0 .. $#AoA ) {
        for $j ( 0 .. $#{$AoA[$i]} ) {
            say &quot;elt $i $j is $AoA[$i][$j]&quot;;
        }
    }
</pre>
<p>As you can see, it's getting a bit complicated. That's why sometimes is easier to take a temporary on your way through:</p>

<pre>    for $i ( 0 .. $#AoA ) {
        $aref = $AoA[$i];
        for $j ( 0 .. $#{$aref} ) {
            say &quot;elt $i $j is $AoA[$i][$j]&quot;;
        }
    }
</pre>
<p>Hmm... that's still a bit ugly. How about this:</p>

<pre>    for $i ( 0 .. $#AoA ) {
        $aref = $AoA[$i];
        $n = @$aref - 1;
        for $j ( 0 .. $n ) {
            say &quot;elt $i $j is $AoA[$i][$j]&quot;;
        }
    }
</pre>
<p>When you get tired of writing a custom &quot;print&quot; for your data structures, you might look at the standard Dumpvalue or Data::Dumper modules. The former is what the Perl debugger uses, while the latter generates parsable Perl code. For example:</p>

<pre> use v5.14;     # using the + prototype, new to v5.14
 sub show(+) {
        require Dumpvalue;
    state $prettify = Dumpvalue-&gt;new(
        tick        =&gt; q(&quot;),
        compactDump =&gt; 1,  # comment these two lines out
        veryCompact =&gt; 1,  # if you want a bigger dump
    );
        $prettify-&gt;dumpValue(@_);
 }
 # Assign a list of array references to an array.
 my @AoA = (
           [ &quot;fred&quot;, &quot;barney&quot; ],
           [ &quot;george&quot;, &quot;jane&quot;, &quot;elroy&quot; ],
           [ &quot;homer&quot;, &quot;marge&quot;, &quot;bart&quot; ],
 );
 push $AoA[0]-&gt;@*, &quot;wilma&quot;, &quot;betty&quot;;
 show @AoA;
</pre>
<p>will print out:</p>

<pre>    0  0..3  &quot;fred&quot; &quot;barney&quot; &quot;wilma&quot; &quot;betty&quot;
    1  0..2  &quot;george&quot; &quot;jane&quot; &quot;elroy&quot;
    2  0..2  &quot;homer&quot; &quot;marge&quot; &quot;bart&quot;
</pre>
<p>Whereas if you comment out the two lines I said you might wish to, then it shows it to you this way instead:</p>

<pre>    0  ARRAY(0x8031d0)
       0  &quot;fred&quot;
       1  &quot;barney&quot;
       2  &quot;wilma&quot;
       3  &quot;betty&quot;
    1  ARRAY(0x803d40)
       0  &quot;george&quot;
       1  &quot;jane&quot;
       2  &quot;elroy&quot;
    2  ARRAY(0x803e10)
       0  &quot;homer&quot;
       1  &quot;marge&quot;
       2  &quot;bart&quot;
</pre> <h3>Slices</h3>
<p>If you want to get at a slice (part of a row) in a multidimensional array, you're going to have to do some fancy subscripting. That's because while we have a nice synonym for single elements via the pointer arrow for dereferencing, no such convenience exists for slices.</p>
<p>Here's how to do one operation using a loop. We'll assume an @AoA variable as before.</p>

<pre>    @part = ();
    $x = 4;
    for ($y = 7; $y &lt; 13; $y++) {
        push @part, $AoA[$x][$y];
    }
</pre>
<p>That same loop could be replaced with a slice operation:</p>

<pre>    @part = $AoA[4]-&gt;@[ 7..12 ];
</pre>
<p>Now, what if you wanted a <i>two-dimensional slice</i>, such as having $x run from 4..8 and $y run from 7 to 12? Hmm... here's the simple way:</p>

<pre>    @newAoA = ();
    for ($startx = $x = 4; $x &lt;= 8; $x++) {
        for ($starty = $y = 7; $y &lt;= 12; $y++) {
            $newAoA[$x - $startx][$y - $starty] = $AoA[$x][$y];
        }
    }
</pre>
<p>We can reduce some of the looping through slices</p>

<pre>    for ($x = 4; $x &lt;= 8; $x++) {
        push @newAoA, [ $AoA[$x]-&gt;@[ 7..12 ] ];
    }
</pre>
<p>If you were into Schwartzian Transforms, you would probably have selected map for that</p>

<pre>    @newAoA = map { [ $AoA[$_]-&gt;@[ 7..12 ] ] } 4 .. 8;
</pre>
<p>Although if your manager accused you of seeking job security (or rapid insecurity) through inscrutable code, it would be hard to argue. :-) If I were you, I'd put that in a function:</p>

<pre>    @newAoA = splice_2D( \@AoA, 4 =&gt; 8, 7 =&gt; 12 );
    sub splice_2D {
        my $lrr = shift;        # ref to array of array refs!
        my ($x_lo, $x_hi,
            $y_lo, $y_hi) = @_;
        return map {
            [ $lrr-&gt;[$_]-&gt;@[ $y_lo .. $y_hi ] ]
        } $x_lo .. $x_hi;
    }
</pre> <h2>SEE ALSO</h2>
<p>perldata, perlref, perldsc</p> <h2>AUTHOR</h2>
<p>Tom Christiansen &lt;<i>tchrist@perl.com</i>&gt;</p>
<p>Last update: Tue Apr 26 18:30:55 MDT 2011</p>
