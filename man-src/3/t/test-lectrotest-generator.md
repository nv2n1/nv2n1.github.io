---
title: "Test::LectroTest::Generator(3)"
name: "test-lectrotest-generator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-generator/"
description: "Test::LectroTest::Generator – Random value generators and combinators"
---

<p>Test::LectroTest::Generator – Random value generators and combinators</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code> use Test::LectroTest::Generator qw(:common :combinators);
 my $int_gen = Int;
 my $pct_gen = Int( range=&gt;[0,100] );
 my $flt_gen = Float( range=&gt;[0,1] );
 my $bln_gen = Bool;
 my $chr_gen = Char( charset=&gt;"a-z" );
 my $str_gen = String( charset=&gt;"A-Z0-9", length=&gt;[3,] );
 my $ary_gen = List( Int(sized=&gt;0) );
 my $hsh_gen = Hash( $str_gen, $pct_gen );
 my $uni_gen = Unit( "e" );  # always returns "e"
 my $elm_gen = Elements("e1", "e2", "e3", "e4");
 for my $sizing_guidance (1..100) {
     my $i = $int_gen-&gt;generate( $sizing_guidance );
     print "$i ";
 }
 print "\n";
 # generates single digits
 my $digit_gen  = Elements( 0..9 );  # or Int(range=&gt;[0,9],sized=&gt;0)
 # generates SSNs like "910-77-2236"
 my $ssn_gen    = Paste( Paste( ($digit_gen) x 3 ),
                         Paste( ($digit_gen) x 2 ),
                         Paste( ($digit_gen) x 4 ),
                         glue =&gt; "-"                );
 # print 10 SSNs
 print( map {$ssn_gen-&gt;generate($_)."\n"} 1..10 );
 my $english_dist_vowel_gen =
     Frequency( [8.167,Unit("a")], [12.702,Unit("e")],
                [6.996,Unit("i")], [ 7.507,Unit("o")],
                [2.758,Unit("u")] );
     # Source: http://www.csm.astate.edu/~rossa/datasec/frequency.html</code></pre><h2>DESCRIPTION</h2>
<p>This module provides random value generators for common data types and provides an interface and tools for creating your own generators. It also provides generator combinators that can be used to create more-complex generators by combining simple ones.</p>
<p>A generator is an object having a method &quot;generate&quot;, which takes a single argument, <i>size</i> and returns a new random value. The generated value is always a scalar. Generators that produce data structures return references to them.</p> <h3>Sizing guidance</h3>
<p>The &quot;generate&quot; method interprets its <i>size</i> argument as guidance about the complexity of the value it should create. Typically, smaller <i>size</i> values result in smaller generated numbers and shorter generated strings and lists. Some generators, for which sizing doesn't make sense, ignore sizing guidance altogether; those that do use sizing guidance can be told to ignore it via the <b>sized</b> modifier.</p>
<p>The purpose of sizing is to allow LectroTest to generate simple values at first and then, as testing progresses, to slowly ramp up the complexity. In this way, counterexamples for obvious problems will be easier for you to understand.</p> <h3>Generators</h3>
<p>The following functions create fully-formed generators, ready to use. These functions are exported into your code's namespace if you ask for &quot;:generators&quot; or &quot;:all&quot; when you &quot;use&quot; this module.</p>
<p>Each generator has a &quot;generate&quot; method that you can call to extract a new, random value from the generator.</p>
<dl> 
<dt>Int</dt> 
<dd> <pre>    my $gen = Int( range=&gt;[0,9], sized=&gt;0 );
    </pre> <p>Creates a generator for integer values, by default in the range [-32768,32767], inclusive, but this can be changed via the optional <b>range</b> modifier.</p> </dd>
</dl> <dl> 
<dt>Int( range=&gt;[<i>low</i>, <i>high</i>] )</dt> 
<dd>Causes the generated values to be constrained to the range [<i>low</i>, <i>high</i>], inclusive. By default, the range is [-32768, 32767]. <p><b>Note:</b> If your range is empty (i.e., <i>low</i> &gt; <i>high</i>), LectroTest will complain.</p> <p><b>Note:</b> If zero is not within the range you provide, sizing makes no sense because the intersection of your range and the sizing range can be empty, and thus you must turn off sizing with &quot;sized=&gt;0&quot;. If you forget, LectroTest will complain.</p> </dd> 
<dt>Int( sized=&gt;<i>bool</i> )</dt> 
<dd>If true (the default), constrains the absolute value of the generated integers to the sizing guidance provided to the &quot;generate&quot; method. Otherwise, the generated values are constrained only by the range.</dd>
</dl> 
<dl> 
<dt>Float</dt> 
<dd> <pre>    my $gen = Float( range=&gt;[-2.0,2.0], sized=&gt;1 );
    </pre> <p>Creates a generator for floating-point values, by default in the range [-32768.0,32768.0), but this can be changed via the optional <b>range</b> modifier. By default Float generators are sized.</p> </dd>
</dl> <dl> 
<dt>Float( range=&gt;[<i>low</i>, <i>high</i>] )</dt> 
<dd>Causes the generated values to be constrained to the range [<i>low</i>, <i>high</i>). By default, the range is [-32768.0,32768.0). (Note that the <i>high</i> value itself can never be generated, but values infinitesimally close to it can.) <p><b>Note:</b> If your range is empty (i.e., <i>low</i> &gt; <i>high</i>), LectroTest will complain.</p> <p><b>Note:</b> If zero is not within the range you provide, sizing makes no sense because the intersection of your range and the sizing range can be empty, and thus you must turn off sizing with &quot;sized=&gt;0&quot;. If you forget, LectroTest will complain.</p> </dd> 
<dt>Float( sized=&gt;<i>bool</i> )</dt> 
<dd>If true (the default), constrains the absolute value of the generated values to the sizing guidance provided to the &quot;generate&quot; method. Otherwise, the generated values are constrained only by the range.</dd>
</dl> 
<dl> 
<dt>Bool</dt> 
<dd> <pre>    my $gen = Bool;
    </pre> <p>Creates a generator for boolean values: 0 for false, 1 for true. The generator ignores sizing guidance.</p> </dd> 
<dt>Char</dt> 
<dd> <pre>    my $gen = Char( charset=&gt;&quot;A-Za-z0-9_&quot; );
    </pre> <p>Creates a generator for characters. By default the characters are in the ASCII range [0,127], inclusive, but this behavior can be changed with the <b>charset</b> modifier:</p> </dd>
</dl> <dl> 
<dt>Char( charset=&gt;<i>cset</i> )</dt> 
<dd>Characters will be drawn from the character set given by the character-set specification <i>cset</i>. The syntax of <i>cset</i> is similar the Perl &quot;tr&quot; built-in and is a string comprised of characters and character ranges:</dd>
</dl> <dl> 
<dt><i>c</i></dt> 
<dd>Adds the character <i>c</i> to the set.</dd> 
<dt><i>c</i>-<i>d</i></dt> 
<dd>Adds the characters in the range <i>c</i> through <i>d</i> (inclusive) to the set. Note: If <i>c</i> is lexicographically greater than <i>d</i>, the range is empty, and no characters will be added to the set.</dd>
</dl> <p>Examples:</p>
<dl> 
<dt>charset=&gt;&quot;abcdwxyz&quot;</dt> 
<dd>The characters &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;d&quot;, &quot;w&quot;, &quot;x&quot;, &quot;y&quot;, and &quot;z&quot; are in the set.</dd> 
<dt>charset=&gt;&quot;a-dx-z&quot;</dt> 
<dd>Shorter version of the previous example.</dd> 
<dt>charset=&gt;&quot;\x00-\x7f&quot;</dt> 
<dd>The ASCII character set.</dd> 
<dt>charset=&gt;&quot;-_A-Za-z0-9&quot;</dt> 
<dd>The character set contains &quot;-&quot;, &quot;_&quot;, upper- and lower-case ASCII letters, and the digits 0-9. Notice that the dash must occur first so that it is not misinterpreted as denoting a range of characters.</dd>
</dl>  
<dl> 
<dt>List(<i>elemgen</i>)</dt> 
<dd> <pre>    my $gen = List( Bool, length=&gt;[1,10] );
    </pre> <p>Creates a generator for lists (which are returned as array refs). The elements of the lists are generated by the generator given as <i>elemgen</i>. The lengths of the generated lists are constrained by sizing guidance at the time of generation. You can override the default sizing behavior using the optional <b>length</b> modifier:</p> <p>When the list generator calls the element generator, it divides the sizing guidance by the length of the list. For example, if the list being generated will have 7 elements, when the list generator calls the element generator to generate each element, it will scale the sizing guidance by 1/7. In this way the sizing guidance provides a rough constraint on the total number of elements produced, regardless of the depth of the list structure being generated.</p> </dd>
</dl> <dl> 
<dt>List( ..., length=&gt;<i>N</i> )</dt> 
<dd>Generated lists are exactly length <i>N</i>.</dd> 
<dt>List( ..., length=&gt;[<i>M</i>,] )</dt> 
<dd>Generated lists are at least length <i>M</i>. (Maximum length is constrained by sizing factor.)</dd> 
<dt>List( ..., length=&gt;[<i>M</i>,<i>N</i>] )</dt> 
<dd>Generated lists are of length between <i>M</i> and <i>N</i>, inclusive. Sizing guidance is ignored.</dd>
</dl> <p><b>Advanced Note:</b> If more than one <i>elemgen</i> is given, they will be used in turn to create successive elements. In this case, the length of the list will be multiplied by the number of generators given. For example, providing two generators will create double-length lists.</p> <dl> 
<dt>Hash(<i>keygen</i>, <i>valgen</i>)</dt> 
<dd> <pre>    my $gen = Hash( String( charset=&gt;&quot;A-Z&quot;, length=&gt;3 ),
                    Float( range=&gt;[0.0, 100.0] );
    </pre> <p>Creates a generator for hashes (which are returned as hash refs). The keys of the hash are generated by the generator given as <i>keygen</i>, and the values are generated by the generator <i>valgen</i>.</p> <p>The Hash generator takes an optional <b>length</b> modifier that specifies the desired hash length (= number of keys):</p> </dd>
</dl> <dl> 
<dt>Hash( ..., length=&gt;<i>length-spec</i> )</dt> 
<dd>Specifies the desired length of the generated hashes, using the same <i>length-spec</i> syntax as for the List generator. Note that the generated hashes may be smaller than expected because of key collision.</dd>
</dl> 
<dl> 
<dt>String</dt> 
<dd> <pre>    my $gen = String( length=&gt;[3,], charset=&gt;&quot;A-Z&quot; );
    </pre> <p>Creates a generator for strings. By default the strings will be drawn from the ASCII character set (0 through 127) and be of length constrained by the sizing factor. Both defaults can be changed using modifiers:</p> </dd>
</dl> <dl> 
<dt>String( charset=&gt;<i>cset</i> )</dt> 
<dd>Characters will be drawn from the character set given by the character-set specification <i>cset</i>. The syntax of <i>cset</i> is similar the Perl &quot;tr&quot; operator and is a string comprised of characters and character ranges. See Char for a full description.</dd> 
<dt>String( length=&gt;<i>length-spec</i> )</dt> 
<dd>Specifies the desired length of generated strings, using the same <i>length-spec</i> syntax as for the List generator.</dd>
</dl> 
<dl> 
<dt>Elements(<i>e1</i>, <i>e2</i>, ...)</dt> 
<dd> <pre>    my $gen = Elements( &quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot; );
    </pre> <p>Creates a generator that chooses among the given elements <i>e1</i>, <i>e2</i>, ... with equal probability. Each call to the &quot;generate&quot; method will return one of the element values. Sizing guidance has no effect on this generator.</p> <p><b>Note:</b> This generator builder does not accept modifiers. If you pass any, they will be interpreted as elements to be added to the pool from which the generator randomly selects, which is probably not what you want.</p> </dd> 
<dt>Unit(<i>e</i>)</dt> 
<dd> <pre>    my $gen = Unit( &quot;alpha&quot; );
    </pre> <p>Creates a generator that always returns the value <i>e</i>. Not too useful on its own but can be handy as a building block for combinators to chew on. Naturally, sizing guidance has no effect on this generator.</p> <p><b>Note:</b> This generator builder does not accept modifiers.</p> </dd>
</dl> <h3>Generator combinators</h3>
<p>The following combinators allow you to build more complicated generators from simpler ones. These combinators are exported into your code's namespace if you ask for &quot;:combinators&quot; or &quot;:all&quot; when you &quot;use&quot; this module.</p>
<dl> 
<dt>Paste(<i>gens</i>..., glue=&gt;<i>str</i>)</dt> 
<dd> <pre>    my $gen = Paste( (String(charset=&gt;&quot;0-9&quot;,length=&gt;4)) x 4,
                     glue =&gt; &quot; &quot; );
    # gens credit-card numbers like &quot;4592 9459 9023 1369&quot;
    my $lgen = Paste( List( String(charset=&gt;&quot;0-9&quot;,length=&gt;4)
                          , length=&gt;4 ), glue =&gt; &quot; &quot; );
    # another way of doing the same
    </pre> <p>Creates a combined generator that generates values by joining the values generated by each of the supplied sub-generators <i>gens</i>. (Generated list values will have their elements &quot;flattened&quot; into the rest of the generated results before joining.) The resulting string is returned.</p> <p>The values are joined using the given glue string <i>str</i>. If no <b>glue</b> modifier is provided, the default glue is the empty string.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each of the sub-generators.</p> </dd> 
<dt>OneOf(<i>gens</i>...)</dt> 
<dd> <pre>    my $gen = OneOf( Unit(0), List(Int,length=&gt;3) );
    # generates scalar 0 or a 3-element list of integers
    </pre> <p>Creates a combined generator that generates each value by selecting at random (with equal probability) one of the sub-generators in <i>gens</i> and using that generator to generate the output value.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to the selected sub-generator.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Frequency([<i>freq1</i>, <i>gen1</i>], [<i>freq2</i>, <i>gen2</i>], ...)</dt> 
<dd> <pre>    my $gen = Frequency( [50, Unit(&quot;common&quot;     )],
                         [35, Unit(&quot;less common&quot;)],
                         [15, Unit(&quot;uncommon&quot;   )] );
    # generates one of &quot;common&quot;, &quot;less common&quot;, or
    # &quot;uncommon&quot; with respective probabilities
    # 50%, 35%, and 15%.
    </pre> <p>Creates a combined generator that generates each value by selecting at random one of the generators <i>gen1</i> or <i>gen2</i> or ... and using that generator to generate the output value. Each generator is selected with probability proportional to its associated frequency. (If all of the given frequencies are the same, the Frequency combinator effectively becomes OneOf.) The frequencies can be any non-negative numerical values you want and will be normalized to a 0-to-1 scale internally. At least one frequency must be greater than zero.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to the selected sub-generator.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Each(<i>gens</i>...)</dt> 
<dd> <pre>    my $gen = Each( Unit(1), Unit(&quot;X&quot;) );
    # always generates [ 1, &quot;X&quot; ]
    </pre> <p>Creates a generator that returns a list (array ref) whose successive elements are the successive values generated by the given generators <i>gens</i>.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> <p>(Note for technical buffs: &quot;Each(...)&quot; is exactly equivalent to &quot;List(..., length=&gt;1)&quot;).</p> </dd> 
<dt>Apply(<i>fn</i>, <i>gens</i>...)</dt> 
<dd> <pre>    my $gen = Apply( sub { $_[0] x $_[1] }
                   , Unit(&quot;X&quot;), Unit(4) );
    # always generates &quot;XXXX&quot;
    </pre> <p>Creates a generator that applies the given function <i>fn</i> to arguments generated from each of the given sub-generators <i>gens</i> and returns the resulting value. Each sub-generator contributes one value, and the values are passed to <i>fn</i> as arguments in the same order as the sub-generators were given to Apply.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> The function <i>fn</i> is always evaluated in scalar context. If you need to generate an array, return it as an array reference.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Map(<i>fn</i>, <i>gens</i>...)</dt> 
<dd> <pre>    my $gen = Map( sub { &quot;X&quot; x $_[0] }
                 , Unit(4), Unit(3), Unit(0) );
    # always generates [ &quot;XXXX&quot;, &quot;XXX&quot;, &quot;&quot; ]
    </pre> <p>Creates a generator that applies the given function <i>fn</i> to the values generated by the given generators <i>gen</i> one at a time and returns a list (array ref) whose elements are each of the successive results.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> The function <i>fn</i> is always evaluated in scalar context. If you need to generate an array, return it as an array reference.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Concat(<i>gens</i>...)</dt> 
<dd> <pre>    my $gen = Concat( List( Unit(1),   length=&gt;3 )
                    , List( Unit(&quot;x&quot;), length=&gt;1 ) );
    # always generates [1, 1, 1, &quot;x&quot;]
    </pre> <p>Creates a generator that concatenates the values generated by each of its sub-generators, resulting in a list (which is returned as a array reference). The values returned by the sub-generators are expected to be lists (array refs). If a sub-generator returns a scalar value, it will be treated like a single-element list that contains the value.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> If a sub-generator returns something other than a list or scalar, you will get a run-time error.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Flatten(<i>gens</i>...)</dt> 
<dd> <pre>    my $gen = Flatten( Unit( [[[[[[ 1 ]]]]]] ) );
    # generates [1]
    </pre> <p>Flatten is just like Concat except that it recursively flattens any sublists generated by the generators <i>gen</i> and then concatenates them to generate a final a list of depth one, regardless of the depth of any sublists.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> If a sub-generator returns something other than a list or scalar, you will get a run-time error.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>ConcatMap(<i>fn</i>, <i>gens</i>)</dt> 
<dd> <pre>    sub take_odds { my $x = shift;
                    $x % 2 ? [$x] : [] }
    my $gen = ConcatMap( \&amp;take_odds
                       , Unit(1), Unit(2), Unit(3) );
    # generates [1, 3]
    </pre> <p>Creates a generator that applies the function <i>fn</i> to each of the values generated by the given generators <i>gen</i> in turn, and then concatenates the results.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> The function <i>fn</i> is always evaluated in scalar context. If you need to generate an array, return it as an array reference.</p> <p><b>Note:</b> If a sub-generator returns something other than a list or scalar, you will get a run-time error.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>FlattenMap(<i>fn</i>, <i>gens</i>)</dt> 
<dd> <pre>    my $gen = FlattenMap( sub { [ ($_[0]) x 3 ] }
                        , Unit([1]), Unit([[2]]) );
    # generates [1, 1, 1, 2, 2, 2]
    </pre> <p>Creates a generator that applies the function <i>fn</i> to each of the values generated by the given generators <i>gen</i> in turn, and then flattens and concatenates the results.</p> <p>The sizing guidance given to the combined generator will be passed unchanged to each sub-generator.</p> <p><b>Note:</b> The function <i>fn</i> is always evaluated in scalar context. If you need to generate an array, return it as an array reference.</p> <p><b>Note:</b> If a sub-generator returns something other than a list or scalar, you will get a run-time error.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd> 
<dt>Sized(<i>fn</i>, <i>gen</i>)</dt> 
<dd> <pre>    my $gen = Sized { 2 * $_[0] } List(Int);
        # ^ magnify sizing guidance by factor of two
    my $gen2 = Sized { 10 } Int;
        # ^ use constant guidance of 10
    </pre> <p>Creates a generator that adjusts sizing guidance by passing it through the function <i>fn</i>. Then it calls the generator <i>gen</i> with the adjusted guidance and returns the result.</p> <p><b>Note:</b> This combinator does not accept modifiers.</p> </dd>
</dl> <h3>Rolling your own generators</h3>
<p>You can create your own generators by creating any object that has a &quot;generate&quot; method. Your method should accept as its first argument sizing guidance <i>size</i> and, if it makes sense, adjust the complexity of the values it generates accordingly.</p>
<p>The easiest way to create a generator is by using the magic function &quot;Gen&quot;. It promotes a block of code into a generator. For example, here's a home-brew generator for times in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format that is built on top of an Int generator:</p>

<pre>  use Test::LectroTest::Generator qw( :common Gen );
  my $time_gen = Int(range=&gt;[0, 2_147_483_647], sized=&gt;0);
  my $ctime_gen = Gen {
      scalar localtime $time_gen-&gt;generate( @_ );
  };
  print($ctime_gen-&gt;generate($_), &quot;\n&quot;) for 1..5;
  # Fri Jun  2 18:13:21 1978
  # Thu Mar 28 00:55:51 1974
  # Wed Mar 26 06:41:09 2025
  # Sun Sep 11 15:39:44 2016
  # Fri Dec 26 00:39:31 1975
</pre>
<p>Alternatively, we could build the generator using the Apply combinator:</p>

<pre>  my $ctime_gen2 = Apply { localtime $_[0] } $time_gen;
</pre>
<p><b>Note:</b> &quot;Gen&quot; is not exported into your code's namespace by default. If you want to use it, you must import it by name or import &quot;:all&quot; when you use this module.</p> <h2>EXAMPLES</h2>
<p>Here are some examples to consider.</p> <h3>Simple examples</h3>
<pre> use strict;
 use Test::LectroTest::Generator qw(:common);
 show(&quot;Ints (sized by default)&quot;, Int);
 show(&quot;Floats (sized by default)&quot;, Float);
 show(&quot;Percentages (unsized)&quot;,
      Int( range=&gt;[0,100], sized=&gt;0 ));
 show(&quot;Lists (sized by default) of Ints (unsized) in [0,10]&quot;,
      List( Int( sized=&gt;0, range=&gt;[0,10] ) ));
 show(&quot;Uppercase-alpha identifiers at least 3 chars long&quot;,
      String( length=&gt;[3,], charset=&gt;&quot;A-Z&quot; ));
 show(&quot;Hashes (sized by default) of form AAA=&gt;Digit&quot;,
      Hash( String( length=&gt;3, charset=&gt;&quot;A-Z&quot; ),
            Int( sized=&gt;0, range=&gt;[0,9] ) ));
 sub show {
     print &quot;\n&quot;, shift(), &quot;\n&quot;;
     my ($gen) = @_;
     for (1..10) {
         my $val = $gen-&gt;generate($_);
         printf &quot;Size %2d:  &quot;, $_;
         if (ref $val eq &quot;HASH&quot;) {
             my @pairs = map {&quot;$_=&gt;$val-&gt;{$_}&quot;} keys %$val;
             print &quot;{ @pairs }&quot;;
         }
         elsif (ref $val eq &quot;ARRAY&quot;) {
             print &quot;[ @$val ]&quot;
         }
         else {
             print $val;
         }
         print &quot;\n&quot;;
     }
 }
</pre> <h3>Advanced examples</h3>
<p>For these examples we use &quot;Data::Dumper&quot; to inspect the data structures we generate. Also, we import not only the common generator constructors (like Int) but also the generic Gen constructor, which lets us build generators out of blocks on the fly.</p>

<pre>    use Data::Dumper;
    use Test::LectroTest::Generator qw(:common Gen);
</pre>
<p>First, here's a recipe for building a list of lists of integers:</p>

<pre>    my $loloi_gen = List( List( Int(sized=&gt;0) ) );
    print Dumper($loloi_gen-&gt;generate(10));
</pre>
<p>You may want to run the example several times to get a feel for the distribution of the generated output.</p>
<p>Now, a more complicated example. Here we build sized trees of random depth using a recursive set of generators.</p>

<pre>    my $tree_gen = do {
        my $density = 0.5;
        my $leaf_gen = Int( sized=&gt;0 );
        my $tree_helper = \1;
        my $branch_gen = List( Gen { $$tree_helper-&gt;generate(@_) } );
        $tree_helper = \Gen {
            my ($size) = @_;
            return rand($size) &lt; $density
                ? $leaf_gen-&gt;generate($size)
                : $branch_gen-&gt;generate($size + 1);
        };
        $$tree_helper;
    };
    print Dumper($tree_gen-&gt;generate(30));
</pre>
<p>We define a tree as either a leaf or a branch, and we randomly decide between the two at each node in the growing tree. Leaves are just integers and become more likely when the sizing guidance diminishes (which happens as we go deeper). The code uses $density as a control knob for leaf density. (Try re-running the above code after changing the value of $density. Try 0, 1, and 2.) Branches, on the other hand, are lists of trees. Because branches generate trees, and trees generate branches, we use a reference trick to set up the mutually recursive relationship. This we encapsulate within a <b>do</b> block for tidiness.</p> <h2>SEE ALSO</h2>
<p>Test::LectroTest gives a quick overview of automatic, specification-based testing with LectroTest.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
