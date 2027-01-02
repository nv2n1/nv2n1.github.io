---
title: "autobox::Core(3)"
name: "autobox-core"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autobox-core/"
description: "autobox::Core – Provide core functions to autoboxed scalars, arrays and hashes."
---

<p>autobox::Core – Provide core functions to autoboxed scalars, arrays and hashes.</p> <h2>SYNOPSIS</h2>
<pre><code>  use autobox::Core;
  "Hello, World\n"-&gt;uc-&gt;print;
  my @list = (1, 5, 9, 2, 0, 4, 2, 1);
  @list-&gt;sort-&gt;reverse-&gt;print;
  # works with references too!
  my $list = [1, 5, 9, 2, 0, 4, 2, 1];
  $list-&gt;sort-&gt;reverse-&gt;print;
  my %hash = (
      grass =&gt; 'green',
      apple =&gt; 'red',
      sky   =&gt; 'blue',
  );
  [10, 20, 30, 40, 50]-&gt;pop-&gt;say;
  [10, 20, 30, 40, 50]-&gt;shift-&gt;say;
  my $lala = "Lalalalala\n";
  "chomp: "-&gt;concat($lala-&gt;chomp, " ", $lala)-&gt;say;
  my $hashref = { foo =&gt; 10, bar =&gt; 20, baz =&gt; 30, qux =&gt; 40 };
  print "hash keys: ", $hashref-&gt;keys-&gt;join(' '), "\n"; # or if you prefer...
  print "hash keys: ", join ' ', $hashref-&gt;keys(), "\n"; # or
  print "hash keys: "; $hashref-&gt;keys-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>The autobox module promotes Perl's primitive types (literals (strings and numbers), scalars, arrays and hashes) into first-class objects. However, autobox does not provide any methods for these new classes.</p>
<p>autobox::CORE provides a set of methods for these new classes. It includes almost everything in perlfunc, some things from Scalar::Util and List::Util, and some Perl 5 versions of methods taken from Perl 6.</p>
<p>With <i>autobox::Core</i> one is able to change this:</p>

<pre>        print join(&quot; &quot;, reverse(split(&quot; &quot;, $string)));
</pre>
<p>to this:</p>

<pre>        use autobox::Core;
        $string-&gt;split(&quot; &quot;)-&gt;reverse-&gt;print;
</pre>
<p>Likewise you can change this:</p>

<pre>        my $array_ref = [qw(fish dog cat elephant bird)];
        push @$array_ref, qw(snake lizard giraffe mouse);
</pre>
<p>to this:</p>

<pre>        use autobox::Core;
        my $array_ref = [qw(fish dog cat elephant bird)];
        $array_ref-&gt;push( qw(snake lizard giraffe mouse));
</pre>
<p><i>autobox::Core</i> makes it easier to avoid parentheses pile ups and messy dereferencing syntaxes.</p>
<p><i>autobox::Core</i> is mostly glue. It presents existing functions with a new interface, while adding few extra. Most of the methods read like &quot;sub hex { CORE::hex($_[0]) }&quot;. In addition to built-ins from perlfunc that operate on hashes, arrays, scalars, and code references, some Perl 6-ish things have been included, and some keywords like &quot;foreach&quot; are represented too.</p> <h3>What's Implemented?</h3>
<dl> 
<dt>•</dt> 
<dd>Many of the functions listed in perlfunc under the headings:</dd>
</dl> <ul> <li>&quot;Functions for real @ARRAYs&quot;,</li> <li>&quot;Functions for real %HASHes&quot;,</li> <li>&quot;Functions for list data&quot;,</li> <li>&quot;Functions for SCALARs or strings&quot;</li>
</ul> <p>plus a few taken from other sections and documented below.</p> <ul> <li>Some methods from Scalar::Util and List::Util.</li> <li>Some things expected in Perl 6, such as &quot;last&quot; (&quot;last_idx&quot;), &quot;elems&quot;, and &quot;curry&quot;.</li> <li>&quot;flatten&quot; explicitly flattens an array.</li>
</ul>
<p><i>String Methods</i></p>
<p>String methods are of the form &quot;my $return = $string-&gt;method(@args)&quot;. Some will act on the $string and some will return a new string.</p>
<p>Many string methods are simply wrappers around core functions, but there are additional operations and modifications to core behavior.</p>
<p>Anything which takes a regular expression, such as split and m, usually take it in the form of a compiled regex (&quot;qr//&quot;). Any modifiers can be attached to the &quot;qr&quot; normally. Bare strings may be used in place of regular expressions, and Perl will compile it to a regex, as usual.</p>
<p>These built in functions are implemented for scalars, they work just like normal: chomp, chop,chr crypt, index, lc lcfirst, length, ord, pack, reverse (always in scalar context), rindex, sprintf, substr, uc ucfirst, unpack, quotemeta, vec, undef, split, system, eval.</p>
<p>In addition, so are each of the following:</p>
<p>concat</p>

<pre>   $string1-&gt;concat($string2);
</pre>
<p>Concatenates $string2 to $string1. This corresponds to the &quot;.&quot; operator used to join two strings. Returns the joined strings.</p>
<p>strip</p>
<p>Removes whitespace from the beginning and end of a string.</p>

<pre>   &quot; \t  \n  \t  foo  \t  \n  \t  &quot;-&gt;strip;    # foo
</pre>
<p>This is redundant and subtly different from &quot;trim&quot; which allows for the removal of specific characters from the beginning and end of a string.</p>
<p>trim</p>
<p>Removes whitespace from the beginning and end of a string. &quot;trim&quot; can also remove specific characters from the beginning and the end of string.</p>

<pre>   '    hello'-&gt;trim;                   # 'hello'
   '*+* hello *+*'-&gt;trim(&quot;*+&quot;);         # ' hello '
   ' *+* hello *+*'-&gt;trim(&quot;*+&quot;);        # ' *+* hello'
</pre>
<p>ltrim</p>
<p>Just like trim but it only trims the left side (start) of the string.</p>

<pre>   '    hello'-&gt;ltrim;                  # 'hello'
   '*+* hello *+*'-&gt;ltrim(&quot;*+&quot;);        # ' hello *+*'
</pre>
<p>rtrim</p>
<p>Just like trim but it only trims the right side (end) of the string.</p>

<pre>   'hello   '-&gt;rtrim;                   # 'hello'
   '*+* hello *+*'-&gt;rtrim(&quot;*+&quot;);        # '*+* hello '
</pre>
<p>split</p>

<pre>    my @split_string = $string-&gt;split(qr/.../);
    my @split_string = $string-&gt;split(' ');
</pre>
<p>A wrapper around split. It takes the regular expression as a compiled regex, or a string which Perl parses as a regex.</p>

<pre>   print &quot;10, 20, 30, 40&quot;-&gt;split(qr{, ?})-&gt;elements, &quot;\n&quot;;
   &quot;hi there&quot;-&gt;split(qr/ */);           # h i t h e r e
</pre>
<p>The limit argument is not implemented.</p>
<p>title_case</p>
<p>&quot;title_case&quot; converts the first character of each word in the string to upper case.</p>

<pre>   &quot;this is a test&quot;-&gt;title_case;        # This Is A Test
</pre>
<p>center</p>

<pre>    my $centered_string = $string-&gt;center($length);
    my $centered_string = $string-&gt;center($length, $character);
</pre>
<p>Centers $string between $character. $centered_string will be of length $length, or the length of $string, whichever is greater.</p>
<p>$character defaults to &quot; &quot;.</p>

<pre>    say &quot;Hello&quot;-&gt;center(10);        # &quot;   Hello  &quot;;
    say &quot;Hello&quot;-&gt;center(10, '-');   # &quot;---Hello--&quot;;
</pre>
<p>&quot;center()&quot; will never truncate $string. If $length is less than &quot;$string-&gt;length&quot; it will just return $string.</p>

<pre>    say &quot;Hello&quot;-&gt;center(4);        # &quot;Hello&quot;;
</pre>
<p>qx</p>

<pre>    my $output = $string-&gt;qx;
</pre>
<p>Runs $string as a command just enclosing it backticks, as in &quot;`$string`&quot;.</p>
<p>nm</p>

<pre>    if( $foo-&gt;nm(qr/bar/) ) {
        say &quot;$foo did not match 'bar'&quot;;
    }
</pre>
<p>&quot;Negative match&quot;. Corresponds to &quot;!~&quot;. Otherwise works in the same way as &quot;m()&quot;.</p>
<p>m</p>

<pre>    if( $foo-&gt;m(qr/bar/) ) {
        say &quot;$foo matched 'bar'&quot;;
    }
    my $matches = $foo-&gt;m( qr/(\d*) (\w+)/ );
    say $matches-&gt;[0];
    say $matches-&gt;[1];
</pre>
<p>Works the same as &quot;m//&quot;, but the regex must be passed in as a &quot;qr//&quot;.</p>
<p>&quot;m&quot; returns an array reference so that list functions such as &quot;map&quot; and &quot;grep&quot; may be called on the result. Use &quot;elements&quot; to turn this into a list of values.</p>

<pre>  my ($street_number, $street_name, $apartment_number) =
      &quot;1234 Robin Drive #101&quot;-&gt;m( qr{(\d+) (.*)(?: #(\d+))?} )-&gt;elements;
  print &quot;$street_number $street_name $apartment_number\n&quot;;
</pre>
<p>s</p>

<pre>  my $string = &quot;the cat sat on the mat&quot;;
  $string-&gt;s( qr/cat/, &quot;dog&quot; );
  $string-&gt;say;                 # the dog sat on the mat
</pre>
<p>String substitution. Works similarly to &quot;s///&quot;. In boolean context, it returns true/false to indicate whether the substitution succeeded. &quot;if&quot;, &quot;?:&quot;, &quot;!&quot;, and so on, all provide boolean context. It either fails or succeeds, having replaced only one occurrence on success -- it doesn't replace globally. In scalar context other than boolean context, it returns the modified string (incompatible change, new as of v 1.31).</p>
<p>undef</p>

<pre>    $string-&gt;undef;
</pre>
<p>Assigns &quot;undef&quot; to the $string.</p>
<p>defined</p>

<pre>    my $is_defined = $string-&gt;defined;
    if( not $string-&gt;defined ) {
        # give $string a value...
    }
</pre>
<p>&quot;defined&quot; tests whether a value is defined (not &quot;undef&quot;).</p>
<p>repeat</p>

<pre>    my $repeated_string = $string-&gt;repeat($n);
</pre>
<p>Like the &quot;x&quot; operator, repeats a string $n times.</p>

<pre>    print 1-&gt;repeat(5);     # 11111
    print &quot;\n&quot;-&gt;repeat(10); # ten newlines
</pre>
<p><i>I/O Methods</i></p>
<p>These are methods having to do with input and ouptut, not filehandles.</p>
<p>print</p>

<pre>    $string-&gt;print;
</pre>
<p>Prints a string or a list of strings. Returns true if successful.</p>
<p>say</p>
<p>Like print, but implicitly appends a newline to the end.</p>

<pre>     $string-&gt;say;
</pre>
<p><i>Boolean Methods</i></p>
<p>Methods related to boolean operations.</p>
<p>and</p>
<p>&quot;and&quot; corresponds to &quot;&amp;&amp;&quot;. Returns true if both operands are true.</p>

<pre>        if( $a-&gt;and($b) ) {
            ...
        }
</pre>
<p>not</p>
<p>&quot;not&quot; corresponds to &quot;!&quot;. Returns true if the subject is false.</p>

<pre>        if( $a-&gt;not ) {
            ...
        }
</pre>
<p>or</p>
<p>&quot;or&quot; corresponds to &quot;||&quot;. Returns true if at least one of the operands is true.</p>

<pre>        if( $a-&gt;or($b) ) {
            ...
        }
</pre>
<p>xor</p>
<p>&quot;xor&quot; corresponds to &quot;xor&quot;. Returns true if only one of the operands is true.</p>

<pre>        if( $a-&gt;xor($b) ) {
            ...
        }
</pre>
<p><i>Number Related Methods</i></p>
<p>Methods related to numbers.</p>
<p>The basic built in functions which operate as normal : abs, atan2, cos, exp, int, log, oct, hex, sin, and sqrt.</p>
<p>The following operators were also included:</p>
<p>dec</p>

<pre>    $number-&gt;dec();
    # $number is smaller by 1.
</pre>
<p>&quot;dec&quot; corresponds to &quot;++&quot;. Decrements subject, will decrement character strings too: 'b' decrements to 'a'.</p>
<p>inc</p>
<p>&quot;inc&quot; corresponds to &quot;++&quot;. Increments subject, will increment character strings too. 'a' increments to 'b'.</p>
<p>mod</p>
<p>&quot;mod&quot; corresponds to &quot;%&quot;.</p>

<pre>        $number-&gt;mod(5);
</pre>
<p>pow</p>
<p>&quot;pow&quot; returns $number raised to the power of the $exponent.</p>

<pre>    my $result = $number-&gt;pow($expontent);
    print 2-&gt;pow(8);  # 256
</pre>
<p>is_number</p>

<pre>    $is_a_number = $thing-&gt;is_number;
</pre>
<p>Returns true if $thing is a number as understood by Perl.</p>

<pre>    12.34-&gt;is_number;           # true
    &quot;12.34&quot;-&gt;is_number;         # also true
</pre>
<p>is_positive</p>

<pre>    $is_positive = $thing-&gt;is_positive;
</pre>
<p>Returns true if $thing is a positive number.</p>
<p>0 is not positive.</p>
<p>is_negative</p>

<pre>    $is_negative = $thing-&gt;is_negative;
</pre>
<p>Returns true if $thing is a negative number.</p>
<p>0 is not negative.</p>
<p>is_integer</p>

<pre>    $is_an_integer = $thing-&gt;is_integer;
</pre>
<p>Returns true if $thing is an integer.</p>

<pre>    12-&gt;is_integer;             # true
    12.34-&gt;is_integer;          # false
</pre>
<p>is_int</p>
<p>A synonym for is_integer.</p>
<p>is_decimal</p>

<pre>    $is_a_decimal_number = $thing-&gt;is_decimal;
</pre>
<p>Returns true if $thing is a decimal number.</p>

<pre>    12-&gt;is_decimal;             # false
    12.34-&gt;is_decimal;          # true
    &quot;.34&quot;-&gt;is_decimal;          # true
</pre>
<p><i>Reference Related Methods</i></p>
<p>The following core functions are implemented.</p>
<p>tie, tied, ref, vec.</p>
<p>&quot;tie&quot;, &quot;tied&quot;, and &quot;undef&quot; don't work on code references.</p>
<p><i>Array Methods</i></p>
<p>Array methods work on both arrays and array references:</p>

<pre>  my $arr = [ 1 .. 10 ];
  $arr-&gt;undef;
</pre>
<p>Or:</p>

<pre>  my @arr = ( 1 .. 10 );
  @arr-&gt;undef;
</pre>
<p>List context forces methods to return a list:</p>

<pre>  my @arr = ( 1 .. 10 );
  print join ' -- ', @arr-&gt;grep(sub { $_ &gt; 3 }), &quot;\n&quot;;
</pre>
<p>Likewise, scalar context forces methods to return an array reference.</p>
<p>As scalar context forces methods to return a reference, methods may be chained</p>

<pre>  my @arr = ( 1 .. 10 );
  @arr-&gt;grep(sub { $_ &gt; 3 })-&gt;min-&gt;say;  # &quot;4\n&quot;;
</pre>
<p>These built-in functions are defined as methods:</p>
<p>pop, push, shift, unshift, delete, undef, exists, bless, tie, tied, ref, grep, map, join, reverse, and sort, each.</p>
<p>As well as:</p>
<p>vdelete</p>
<p>Deletes a specified value from the array.</p>

<pre>  $a = 1-&gt;to(10);
  $a-&gt;vdelete(3);         # deletes 3
  $a-&gt;vdelete(2)-&gt;say;    # &quot;1 4 5 6 7 8 9 10\n&quot;
</pre>
<p>uniq</p>
<p>Removes all duplicate elements from an array and returns the new array with no duplicates.</p>

<pre>   my @array = qw( 1 1 2 3 3 6 6 );
   @return = @array-&gt;uniq;    # @return : 1 2 3 6
</pre>
<p>first</p>
<p>Returns the first element of an array for which a callback returns true:</p>

<pre>  $arr-&gt;first(sub { qr/5/ });
</pre>
<p>max</p>
<p>Returns the largest numerical value in the array.</p>

<pre>   $a = 1-&gt;to(10);
   $a-&gt;max;           # 10
</pre>
<p>min</p>
<p>Returns the smallest numerical value in the array.</p>

<pre>   $a = 1-&gt;to(10);
   $a-&gt;min;           # 1
</pre>
<p>mean</p>
<p>Returns the mean of elements of an array.</p>

<pre>   $a = 1-&gt;to(10);
   $a-&gt;mean;          # 55/10
</pre>
<p>var</p>
<p>Returns the variance of the elements of an array.</p>

<pre>   $a = 1-&gt;to(10);
   $a-&gt;var;           # 33/4
</pre>
<p>svar</p>
<p>Returns the standard variance.</p>

<pre>  $a = 1-&gt;to(10);
  $a-&gt;svar;                     # 55/6
</pre>
<p>at</p>
<p>Returns the element at a specified index. This function does not modify the original array.</p>

<pre>   $a = 1-&gt;to(10);
   $a-&gt;at(2);                   # 3
</pre>
<p>size, elems, length</p>
<p>&quot;size&quot;, &quot;elems&quot; and &quot;length&quot; all return the number of elements in an array.</p>

<pre>   my @array = qw(foo bar baz);
   @array-&gt;size;   # 3
</pre>
<p>elements, flatten</p>

<pre>    my @copy_of_array = $array-&gt;flatten;
</pre>
<p>Returns the elements of an array ref as an array. This is the same as &quot;@{$array}&quot;.</p>
<p>Arrays can be iterated on using &quot;for&quot; and &quot;foreach&quot;. Both take a code reference as the body of the for statement.</p>
<p>foreach</p>

<pre>    @array-&gt;foreach(\&amp;code);
</pre>
<p>Calls &amp;code on each element of the @array in order. &amp;code gets the element as its argument.</p>

<pre>    @array-&gt;foreach(sub { print $_[0] });  # print each element of the array
</pre>
<p>for</p>

<pre>    @array-&gt;for(\&amp;code);
</pre>
<p>Like foreach, but &amp;code is called with the index, the value and the array itself.</p>

<pre>    my $arr = [ 1 .. 10 ];
    $arr-&gt;for(sub {
        my($idx, $value) = @_;
        print &quot;Value #$idx is $value\n&quot;;
    });
</pre>
<p>sum</p>

<pre>    my $sum = @array-&gt;sum;
</pre>
<p>Adds together all the elements of the array.</p>
<p>count</p>
<p>Returns the number of elements in array that are &quot;eq&quot; to a specified value:</p>

<pre>  my @array = qw/one two two three three three/;
  my $num = @array-&gt;count('three');  # returns 3
</pre>
<p>to, upto, downto</p>
<p>&quot;to&quot;, &quot;upto&quot;, and &quot;downto&quot; create array references:</p>

<pre>   1-&gt;to(5);      # creates [1, 2, 3, 4, 5]
   1-&gt;upto(5);    # creates [1, 2, 3, 4, 5]
   5-&gt;downto(5);  # creates [5, 4, 3, 2, 1]
</pre>
<p>Those wrap the &quot;..&quot; operator.</p>
<p><b>Note</b> while working with negative numbers you need to use () so as to avoid the wrong evaluation.</p>

<pre>  my $range = 10-&gt;to(1);        # this works
  my $range = -10-&gt;to(10);      # wrong, interpreted as -( 10-&gt;to(10) )
  my $range = (-10)-&gt;to(10);    # this works
</pre>
<p>head</p>
<p>Returns the first element from @list. This differs from shift in that it does not change the array.</p>

<pre>    my $first = @list-&gt;head;
</pre>
<p>tail</p>
<p>Returns all but the first element from @list.</p>

<pre>    my @list = qw(foo bar baz quux);
    my @rest = @list-&gt;tail;  # [ 'bar', 'baz', 'quux' ]
</pre>
<p>Optionally, you can pass a number as argument to ask for the last $n elements:</p>

<pre>    @rest = @list-&gt;tail(2); # [ 'baz', 'quux' ]
</pre>
<p>slice</p>
<p>Returns a list containing the elements from @list at the indices @indices. In scalar context, returns an array reference.</p>

<pre>    # Return $list[1], $list[2], $list[4] and $list[8].
    my @sublist = @list-&gt;slice(1,2,4,8);
</pre>
<p>range</p>
<p>&quot;range&quot; returns a list containing the elements from @list with indices ranging from $lower_idx to $upper_idx. It returns an array reference in scalar context.</p>

<pre>    my @sublist = @list-&gt;range( $lower_idx, $upper_idx );
</pre>
<p>last_index</p>

<pre>    my $index = @array-&gt;last_index(qr/.../);
</pre>
<p>Returns the highest index whose element matches the given regular expression.</p>

<pre>    my $index = @array-&gt;last_index(\&amp;filter);
</pre>
<p>Returns the highest index for an element on which the filter returns true. The &amp;filter is passed in each value of the @array.</p>

<pre>    my @things = qw(pear poll potato tomato);
    my $last_p = @things-&gt;last_index(qr/^p/); # 2
</pre>
<p>Called with no arguments, it corresponds to $#array giving the highest index of the array.</p>

<pre>    my $index = @array-&gt;last_index;
</pre>
<p>first_index</p>
<p>Works just like last_index but it will return the index of the <i>first</i> matching element.</p>

<pre>    my $first_index = @array-&gt;first_index;    # 0
    my @things = qw(pear poll potato tomato);
    my $last_p = @things-&gt;first_index(qr/^t/); # 3
</pre>
<p>at</p>

<pre>    my $value = $array-&gt;at($index);
</pre>
<p>Equivalent to &quot;$array-&gt;[$index]&quot;.</p>
<p><i>Hash Methods</i></p>
<p>Hash methods work on both hashes and hash references.</p>
<p>The built in functions work as normal:</p>
<p>delete, exists, keys, values, bless, tie, tied, ref, undef,</p>
<p>at, get</p>

<pre>    my @values = %hash-&gt;get(@keys);
</pre>
<p>Returns the @values of @keys.</p>
<p>put</p>

<pre>    %hash-&gt;put(%other_hash);
</pre>
<p>Overlays %other_hash on top of %hash.</p>

<pre>   my $h = {a =&gt; 1, b =&gt; 2};
   $h-&gt;put(b =&gt; 99, c =&gt; 3);    # (a =&gt; 1, b =&gt; 99, c =&gt; 3)
</pre>
<p>set</p>
<p>Synonym for put.</p>
<p>each</p>
<p>Like &quot;foreach&quot; but for hash references. For each key in the hash, the code reference is invoked with the key and the corresponding value as arguments:</p>

<pre>  my $hashref = { foo =&gt; 10, bar =&gt; 20, baz =&gt; 30, quux =&gt; 40 };
  $hashref-&gt;each(sub { print $_[0], ' is ', $_[1], &quot;\n&quot; });
</pre>
<p>Or:</p>

<pre>  my %hash = ( foo =&gt; 10, bar =&gt; 20, baz =&gt; 30, quux =&gt; 40 );
  %hash-&gt;each(sub { print $_[0], ' is ', $_[1], &quot;\n&quot; });
</pre>
<p>Unlike regular &quot;each&quot;, this each will always iterate through the entire hash.</p>
<p>Hash keys appear in random order that varies from run to run (this is intentional, to avoid calculated attacks designed to trigger algorithmic worst case scenario in &quot;perl&quot;'s hash tables).</p>
<p>You can get a sorted &quot;foreach&quot; by combining &quot;keys&quot;, &quot;sort&quot;, and &quot;foreach&quot;:</p>

<pre>   %hash-&gt;keys-&gt;sort-&gt;foreach(sub {
      print $_[0], ' is ', $hash{$_[0]}, &quot;\n&quot;;
   });
</pre>
<p>lock_keys</p>

<pre>    %hash-&gt;lock_keys;
</pre>
<p>Works as &quot;lock_keys&quot; in Hash::Util. No more keys may be added to the hash.</p>
<p>slice</p>
<p>Takes a list of hash keys and returns the corresponding values e.g.</p>

<pre>  my %hash = (
      one   =&gt; 'two',
      three =&gt; 'four',
      five  =&gt; 'six'
  );
  print %hash-&gt;slice(qw(one five))-&gt;join(' and '); # prints &quot;two and six&quot;
</pre>
<p>flip</p>
<p>Exchanges values for keys in a hash:</p>

<pre>    my %things = ( foo =&gt; 1, bar =&gt; 2, baz =&gt; 5 );
    my %flipped = %things-&gt;flip; # { 1 =&gt; foo, 2 =&gt; bar, 5 =&gt; baz }
</pre>
<p>If there is more than one occurrence of a certain value, any one of the keys may end up as the value. This is because of the random ordering of hash keys.</p>

<pre>    # Could be { 1 =&gt; foo }, { 1 =&gt; bar }, or { 1 =&gt; baz }
    { foo =&gt; 1, bar =&gt; 1, baz =&gt; 1 }-&gt;flip;
</pre>
<p>Because references cannot usefully be keys, it will not work where the values are references.</p>

<pre>    { foo =&gt; [ 'bar', 'baz' ] }-&gt;flip; # dies
</pre>
<p>flatten</p>

<pre>    my %hash = $hash_ref-&gt;flatten;
</pre>
<p>Dereferences a hash reference.</p>
<p><i>Code Methods</i></p>
<p>Methods which work on code references.</p>
<p>These are simple wrappers around the Perl core functions. bless, ref,</p>
<p>Due to Perl's precedence rules, some autoboxed literals may need to be parenthesized. For instance, this works:</p>

<pre>  my $curried = sub { ... }-&gt;curry();
</pre>
<p>This does not:</p>

<pre>  my $curried = \&amp;foo-&gt;curry();
</pre>
<p>The solution is to wrap the reference in parentheses:</p>

<pre>  my $curried = (\&amp;foo)-&gt;curry();
</pre>
<p>curry</p>

<pre>    my $curried_code = $code-&gt;curry(5);
</pre>
<p>Currying takes a code reference and provides the same code, but with the first argument filled in.</p>

<pre>    my $greet_world = sub {
        my($greeting, $place) = @_;
        return &quot;$greeting, $place!&quot;;
    };
    print $greet_world-&gt;(&quot;Hello&quot;, &quot;world&quot;);  # &quot;Hello, world!&quot;
    my $howdy_world = $greet_world-&gt;curry(&quot;Howdy&quot;);
    print $howdy_world-&gt;(&quot;Texas&quot;);           # &quot;Howdy, Texas!&quot;
</pre> <h3>What's Missing?</h3>
<ul> <li>File and socket operations are already implemented in an object-oriented fashion care of IO::Handle, IO::Socket::INET, and IO::Any.</li> <li>Functions listed in the perlfunc headings</li>
</ul> <ul> <li>&quot;System V interprocess communication functions&quot;,</li> <li>&quot;Fetching user and group info&quot;,</li> <li>&quot;Fetching network info&quot;,</li> <li>&quot;Keywords related to perl modules&quot;,</li> <li>&quot;Functions for processes and process groups&quot;,</li> <li>&quot;Keywords related to scoping&quot;,</li> <li>&quot;Time-related functions&quot;,</li> <li>&quot;Keywords related to the control flow of your perl program&quot;,</li> <li>&quot;Functions for filehandles, files, or directories&quot;,</li> <li>&quot;Input and output functions&quot;.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>(Most) binary operators</dd>
</dl>
<p>These things are likely implemented in an object oriented fashion by other CPAN modules, are keywords and not functions, take no arguments, or don't make sense as part of the string, number, array, hash, or code API.</p> <h3>Autoboxing</h3>
<p><i>This section quotes four pages from the manuscript of Perl 6 Now: The</i> <i>Core Ideas Illustrated with Perl 5 by Scott Walters. The text appears in</i> <i>the book starting at page 248. This copy lacks the benefit of copyedit -</i> <i>the finished product is of higher quality.</i></p>
<p>A <i>box</i> is an object that contains a primitive variable. Boxes are used to endow primitive types with the capabilities of objects which essential in strongly typed languages but never strictly required in Perl. Programmers might write something like &quot;my $number = Int-&gt;new(5)&quot;. This is manual boxing. To <i>autobox</i> is to convert a simple type into an object type automatically, or only conceptually. This is done by the language.</p>
<p><i>autobox</i>ing makes a language look to programmers as if everything is an object while the interpreter is free to implement data storage however it pleases. Autoboxing is really making simple types such as numbers, strings, and arrays appear to be objects.</p>
<p>&quot;int&quot;, &quot;num&quot;, &quot;bit&quot;, &quot;str&quot;, and other types with lower case names, are primitives. They're fast to operate on, and require no more memory to store than the data held strictly requires. &quot;Int&quot;, &quot;Num&quot;, &quot;Bit&quot;, &quot;Str&quot;, and other types with an initial capital letter, are objects. These may be subclassed (inherited from) and accept traits, among other things. These objects are provided by the system for the sole purpose of representing primitive types as objects, though this has many ancillary benefits such as making &quot;is&quot; and &quot;has&quot; work. Perl provides &quot;Int&quot; to encapsulate an &quot;int&quot;, &quot;Num&quot; to encapsulate a &quot;num&quot;, &quot;Bit&quot; to encapsulate a &quot;bit&quot;, and so on. As Perl's implementations of hashes and dynamically expandable arrays store any type, not just objects, Perl programmers almost never are required to box primitive types in objects. Perl's power makes this feature less essential than it is in other languages.</p>
<p><i>autobox</i>ing makes primitive objects and they're boxed versions equivalent. An &quot;int&quot; may be used as an &quot;Int&quot; with no constructor call, no passing, nothing. This applies to constants too, not just variables. This is a more Perl 6 way of doing things.</p>

<pre>  # Perl 6 - autoboxing associates classes with primitives types:
  print 4.sqrt, &quot;\n&quot;;
  print [ 1 .. 20 ].elems, &quot;\n&quot;;
</pre>
<p>The language is free to implement data storage however it wishes but the programmer sees the variables as objects.</p>
<p>Expressions using autoboxing read somewhat like Latin suffixes. In the autoboxing mind-set, you might not say that something is &quot;made more mnemonic&quot;, but has been &quot;mnemonicified&quot;.</p>
<p>Autoboxing may be mixed with normal function calls. In the case where the methods are available as functions and the functions are available as methods, it is only a matter of personal taste how the expression should be written:</p>

<pre>  # Calling methods on numbers and strings, these three lines are equivalent
  # Perl 6
  print sqrt 4;
  print 4.sqrt;
  4.sqrt.print;
</pre>
<p>The first of these three equivalents assumes that a global &quot;sqrt()&quot; function exists. This first example would fail to operate if this global function were removed and only a method in the &quot;Num&quot; package was left.</p>
<p>Perl 5 had the beginnings of autoboxing with filehandles:</p>

<pre>  use IO::Handle;
  open my $file, '&lt;', 'file.txt' or die $!;
  $file-&gt;read(my $data, -s $file);
</pre>
<p>Here, &quot;read&quot; is a method on a filehandle we opened but <i>never blessed</i>. This lets us say things like &quot;$file-&gt;print(...)&quot; rather than the often ambagious &quot;print $file ...&quot;.</p>
<p>To many people, much of the time, it makes more conceptual sense as well.</p>
<p><i>Reasons to Box Primitive Types</i></p>
<p>What good is all of this?</p>
<ul> <li>Makes conceptual sense to programmers used to object interfaces as <i>the</i> way to perform options.</li> <li>Alternative idiom. Doesn't require the programmer to write or read expressions with complex precedence rules or strange operators.</li> <li>Many times that parenthesis would otherwise have to span a large expression, the expression may be rewritten such that the parenthesis span only a few primitive types.</li> <li>Code may often be written with fewer temporary variables.</li> <li>Autoboxing provides the benefits of boxed types without the memory bloat of actually using objects to represent primitives. Autoboxing &quot;fakes it&quot;.</li> <li>Strings, numbers, arrays, hashes, and so on, each have their own API. Documentation for an &quot;exists&quot; method for arrays doesn't have to explain how hashes are handled and vice versa.</li> <li>Perl tries to accommodate the notion that the &quot;subject&quot; of a statement should be the first thing on the line, and autoboxing furthers this agenda.</li>
</ul>
<p>Perl is an idiomatic language and this is an important idiom.</p>
<p><i>Subject First: An Aside</i></p>
<p>Perl's design philosophy promotes the idea that the language should be flexible enough to allow programmers to place the subject of a statement first. For example, &quot;die $! unless read $file, 60&quot; looks like the primary purpose of the statement is to &quot;die&quot;.</p>
<p>While that might be the programmers primary goal, when it isn't, the programmer can communicate his real primary intention to programmers by reversing the order of clauses while keeping the exact same logic: &quot;read $file, 60 or die $!&quot;.</p>
<p>Autoboxing is another way of putting the subject first.</p>
<p>Nouns make good subjects, and in programming, variables, constants, and object names are the nouns. Function and method names are verbs. &quot;$noun-&gt;verb()&quot; focuses the readers attention on the thing being acted on rather than the action being performed. Compare to &quot;$verb($noun)&quot;.</p>
<p><i>Autoboxing and Method Results</i></p>
<p>Let's look at some examples of ways an expression could be written.</p>

<pre>  # Various ways to do the same thing:
  print(reverse(sort(keys(%hash))));          # Perl 5 - pathological parenthetic
  print reverse sort keys %hash;              # Perl 5 - no unneeded parenthesis
  print(reverse(sort(%hash,keys))));          # Perl 6 - pathological
  print reverse sort %hash.keys;              # Perl 6 - no unneeded parenthesis
  %hash.keys ==&gt; sort ==&gt; reverse ==&gt; print;  # Perl 6 - pipeline operator
  %hash.keys.sort.reverse.print;              # Perl 6 - autobox
  %hash-&gt;keys-&gt;sort-&gt;reverse-&gt;print;          # Perl 5 - autobox
</pre>
<p>This section deals with the last two of these equivalents. These are method calls</p>

<pre>  use autobox::Core;
  use Perl6::Contexts;
  my %hash = (foo =&gt; 'bar', baz =&gt; 'quux');
  %hash-&gt;keys-&gt;sort-&gt;reverse-&gt;print;          # Perl 5 - autobox
  # prints &quot;foo baz&quot;
</pre>
<p>Each method call returns an array reference, in this example. Another method call is immediately performed on this value. This feeding of the next method call with the result of the previous call is the common mode of use of autoboxing. Providing no other arguments to the method calls, however, is not common.</p>
<p>&quot;Perl6::Contexts&quot; recognizes object context as provided by &quot;-&gt;&quot; and coerces %hash and @array into references, suitable for use with &quot;autobox&quot;. (Note that &quot;autobox&quot; also does this automatically as of version 2.40.)</p>
<p>&quot;autobox&quot; associates primitive types, such as references of various sorts, with classes. &quot;autobox::Core&quot; throws into those classes methods wrapping Perl's built-in functions. In the interest of full disclosure, &quot;Perl6::Contexts&quot; and &quot;autobox::Core&quot; are my creations.</p>
<p><i>Autobox to Simplify Expressions</i></p>
<p>One of my pet peeves in programming is parenthesis that span large expression. It seems like about the time I'm getting ready to close the parenthesis I opened on the other side of the line, I realize that I've forgotten something, and I have to arrow back over or grab the mouse.</p>
<p>When the expression is too long to fit on a single line, it gets broken up, then I must decide how to indent it if it grows to 3 or more lines.</p>

<pre>  # Perl 5 - a somewhat complex expression
  print join(&quot;\n&quot;, map { CGI::param($_) } @cgi_vars), &quot;\n&quot;;
  # Perl 5 - again, using autobox:
  @cgi_vars-&gt;map(sub { CGI::param($_[0]) })-&gt;join(&quot;\n&quot;)-&gt;concat(&quot;\n&quot;)-&gt;print;
</pre>
<p>The autoboxed version isn't shorter, but it reads from left to right, and the parenthesis from the &quot;join()&quot; don't span nearly as many characters. The complex expression serving as the value being &quot;join()&quot;ed in the non-autoboxed version becomes, in the autoboxed version, a value to call the &quot;join()&quot; method on.</p>
<p>This &quot;print&quot; statement takes a list of CGI parameter names, reads the values for each parameter, joins them together with newlines, and prints them with a newline after the last one.</p>
<p>Pretending that this expression were much larger and it had to be broken to span several lines, or pretending that comments are to be placed after each part of the expression, you might reformat it as such:</p>

<pre>  @cgi_vars-&gt;map(sub { CGI::param($_[0]) })  # turn CGI arg names into values
           -&gt;join(&quot;\n&quot;)                      # join with newlines
           -&gt;concat(&quot;\n&quot;)                    # give it a trailing newline
           -&gt;print;                          # print them all out
</pre>
<p><i>Here ends the text quoted from the Perl 6 Now manuscript.</i></p> <h2>BUGS</h2>
<p>Yes. Report them to the author, scott@slowass.net, or post them to GitHub's bug tracker at &lt;https://github.com/scrottie/autobox-Core/issues&gt;.</p>
<p>The API is not yet stable -- Perl 6-ish things and local extensions are still being renamed.</p> <h2>HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009, 2010, 2011 by Scott Walters and various contributors listed (and unlisted) below.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.9 or, at your option, any later version of Perl 5 you may have available.</p>
<p>This library is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>autobox</dt> 
 
<dt>Moose::Autobox</dt> 
 
<dt>Perl6::Contexts</dt> 
 
<dt>&lt;http://github.com/gitpan/autobox-Core&gt;</dt> 
 
<dt>IO::Any</dt> 
 
<dt>Perl 6: &lt;http://dev.perl.org/perl6/apocalypse/&gt;.</dt> 

</dl> <h2>AUTHORS</h2>
<p>Scott Walters, scott@slowass.net.</p>
<p>Tomasz Konojacki has been assisting with maint.</p>
<p>Jacinta Richardson improved documentation and tidied up the interface.</p>
<p>Michael Schwern and the perl5i contributors for tests, code, and feedback.</p>
<p>JJ contributed a &quot;strip&quot; method for scalars - thanks JJ!</p>
<p>Ricardo SIGNES contributed patches.</p>
<p>Thanks to Matt Spear, who contributed tests and definitions for numeric operations.</p>
<p>Mitchell N Charity reported a bug and sent a fix.</p>
<p>Thanks to chocolateboy for autobox and for the encouragement.</p>
<p>Thanks to Bruno Vecchi for bug fixes and many, many new tests going into version 0.8.</p>
<p>Thanks to &lt;http://github.com/daxim&gt; daxim/Lars DIECKOW pushing in fixes and patches from the RT queue along with fixes to build and additional doc examples.</p>
<p>Thanks to Johan Lindstrom for bug reports.</p>
<p>Thanks to everyone else who sent fixes or suggestions -- apologies if I failed to include you here!</p>
