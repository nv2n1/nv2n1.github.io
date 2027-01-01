---
title: "Readonly(3)"
name: "readonly"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readonly/"
description: "Readonly – Facility for creating read-only scalars, arrays, hashes"
---

<p>Readonly – Facility for creating read-only scalars, arrays, hashes</p> <h2>Synopsis</h2>
<pre><code>    use Readonly;
    # Deep Read-only scalar
    Readonly::Scalar    $sca =&gt; $initial_value;
    Readonly::Scalar my $sca =&gt; $initial_value;
    # Deep Read-only array
    Readonly::Array    @arr =&gt; @values;
    Readonly::Array my @arr =&gt; @values;
    # Deep Read-only hash
    Readonly::Hash    %has =&gt; (key =&gt; value, key =&gt; value, ...);
    Readonly::Hash my %has =&gt; (key =&gt; value, key =&gt; value, ...);
    # or:
    Readonly::Hash    %has =&gt; {key =&gt; value, key =&gt; value, ...};
    # You can use the read-only variables like any regular variables:
    print $sca;
    $something = $sca + $arr[2];
    next if $has{$some_key};
    # But if you try to modify a value, your program will die:
    $sca = 7;
    push @arr, 'seven';
    delete $has{key};
    # The error message is "Modification of a read-only value attempted"
    # Alternate form (Perl 5.8 and later)
    Readonly    $sca =&gt; $initial_value;
    Readonly my $sca =&gt; $initial_value;
    Readonly    @arr =&gt; @values;
    Readonly my @arr =&gt; @values;
    Readonly    %has =&gt; (key =&gt; value, key =&gt; value, ...);
    Readonly my %has =&gt; (key =&gt; value, key =&gt; value, ...);
    Readonly my $sca; # Implicit undef, readonly value
    # Alternate form (for Perls earlier than v5.8)
    Readonly    \$sca =&gt; $initial_value;
    Readonly \my $sca =&gt; $initial_value;
    Readonly    \@arr =&gt; @values;
    Readonly \my @arr =&gt; @values;
    Readonly    \%has =&gt; (key =&gt; value, key =&gt; value, ...);
    Readonly \my %has =&gt; (key =&gt; value, key =&gt; value, ...);</code></pre><h2>Description</h2>
<p>This is a facility for creating non-modifiable variables. This is useful for configuration files, headers, etc. It can also be useful as a development and debugging tool for catching updates to variables that should not be changed.</p> <h2>Variable Depth</h2>
<p>Readonly has the ability to create both deep and shallow readonly variables.</p>
<p>If you pass a $ref, an @array or a %hash to corresponding functions &quot;::Scalar()&quot;, &quot;::Array()&quot; and &quot;::Hash()&quot;, then those functions recurse over the data structure, marking everything as readonly. The entire structure is then non-modifiable. This is normally what you want.</p>
<p>If you want only the top level to be readonly, use the alternate (and poorly named) &quot;::Scalar1()&quot;, &quot;::Array1()&quot;, and &quot;::Hash1()&quot; functions.</p>
<p>Plain &quot;Readonly()&quot; creates what the original author calls a &quot;shallow&quot; readonly variable, which is great if you don't plan to use it on anything but only one dimensional scalar values.</p>
<p>&quot;Readonly::Scalar()&quot; makes the variable 'deeply' readonly, so the following snippet kills over as you expect:</p>

<pre> use Readonly;
 Readonly::Scalar my $ref =&gt; { 1 =&gt; 'a' };
 $ref-&gt;{1} = 'b';
 $ref-&gt;{2} = 'b';
</pre>
<p>While the following snippet does <b>not</b> make your structure 'deeply' readonly:</p>

<pre> use Readonly;
 Readonly my $ref =&gt; { 1 =&gt; 'a' };
 $ref-&gt;{1} = 'b';
 $ref-&gt;{2} = 'b';
</pre> <h2></h2> <h2>The Past</h2>
<p>The following sections are updated versions of the previous authors documentation.</p> <h3>Comparison with &quot;use constant&quot;</h3>
<p>Perl provides a facility for creating constant values, via the constant pragma. There are several problems with this pragma.</p>
<ul> <li>The constants created have no leading sigils.</li> <li>These constants cannot be interpolated into strings.</li> <li>Syntax can get dicey sometimes. For example:  <pre>    use constant CARRAY =&gt; (2, 3, 5, 7, 11, 13);
    $a_prime = CARRAY[2];        # wrong!
    $a_prime = (CARRAY)[2];      # right -- MUST use parentheses
    </pre> </li> <li>You have to be very careful in places where barewords are allowed. <p>For example:</p>  <pre>    use constant SOME_KEY =&gt; 'key';
    %hash = (key =&gt; 'value', other_key =&gt; 'other_value');
    $some_value = $hash{SOME_KEY};        # wrong!
    $some_value = $hash{+SOME_KEY};       # right
    </pre> <p>(who thinks to use a unary plus when using a hash to scalarize the key?)</p> </li> <li>&quot;use constant&quot; works for scalars and arrays, not hashes.</li> <li>These constants are global to the package in which they're declared; cannot be lexically scoped.</li> <li>Works only at compile time.</li> <li>Can be overridden:  <pre>    use constant PI =&gt; 3.14159;
    ...
    use constant PI =&gt; 2.71828;
    </pre> <p>(this does generate a warning, however, if you have warnings enabled).</p> </li> <li>It is very difficult to make and use deep structures (complex data structures) with &quot;use constant&quot;.</li>
</ul> <h2>Comparison with typeglob constants</h2>
<p>Another popular way to create read-only scalars is to modify the symbol table entry for the variable by using a typeglob:</p>

<pre>    *a = \'value';
</pre>
<p>This works fine, but it only works for global variables (&quot;my&quot; variables have no symbol table entry). Also, the following similar constructs do <b>not</b> work:</p>

<pre>    *a = [1, 2, 3];      # Does NOT create a read-only array
    *a = { a =&gt; 'A'};    # Does NOT create a read-only hash
</pre> <h3>Pros</h3>
<p>Readonly.pm, on the other hand, will work with global variables and with lexical (&quot;my&quot;) variables. It will create scalars, arrays, or hashes, all of which look and work like normal, read-write Perl variables. You can use them in scalar context, in list context; you can take references to them, pass them to functions, anything.</p>
<p>Readonly.pm also works well with complex data structures, allowing you to tag the whole structure as nonmodifiable, or just the top level.</p>
<p>Also, Readonly variables may not be reassigned. The following code will die:</p>

<pre>    Readonly::Scalar $pi =&gt; 3.14159;
    ...
    Readonly::Scalar $pi =&gt; 2.71828;
</pre> <h3>Cons</h3>
<p>Readonly.pm used to impose a performance penalty. It was pretty slow. How slow? Run the &quot;eg/benchmark.pl&quot; script that comes with Readonly. On my test system, &quot;use constant&quot; (const), typeglob constants (tglob), regular read/write Perl variables (normal/literal), and the new Readonly (ro/ro_simple) are all about the same speed, the old, tie based Readonly.pm constants were about 1/22 the speed.</p>
<p>However, there is relief. There is a companion module available, Readonly::XS. You won't need this if you're using Perl 5.8.x or higher.</p>
<p>I repeat, you do not need Readonly::XS if your environment has perl 5.8.x or higher. Please see section entitled Internals for more.</p> <h2>Functions</h2>
<dl> 
<dt>Readonly::Scalar $var =&gt; $value;</dt> 
<dd>Creates a nonmodifiable scalar, $var, and assigns a value of $value to it. Thereafter, its value may not be changed. Any attempt to modify the value will cause your program to die. <p>A value <i>must</i> be supplied. If you want the variable to have &quot;undef&quot; as its value, you must specify &quot;undef&quot;.</p> <p>If $value is a reference to a scalar, array, or hash, then this function will mark the scalar, array, or hash it points to as being Readonly as well, and it will recursively traverse the structure, marking the whole thing as Readonly. Usually, this is what you want. However, if you want only the $value marked as Readonly, use &quot;Scalar1&quot;.</p> <p>If $var is already a Readonly variable, the program will die with an error about reassigning Readonly variables.</p> </dd> 
<dt>Readonly::Array @arr =&gt; (value, value, ...);</dt> 
<dd>Creates a nonmodifiable array, @arr, and assigns the specified list of values to it. Thereafter, none of its values may be changed; the array may not be lengthened or shortened or spliced. Any attempt to do so will cause your program to die. <p>If any of the values passed is a reference to a scalar, array, or hash, then this function will mark the scalar, array, or hash it points to as being Readonly as well, and it will recursively traverse the structure, marking the whole thing as Readonly. Usually, this is what you want. However, if you want only the hash %@arr itself marked as Readonly, use &quot;Array1&quot;.</p> <p>If @arr is already a Readonly variable, the program will die with an error about reassigning Readonly variables.</p> </dd> 
<dt>Readonly::Hash %h =&gt; (key =&gt; value, key =&gt; value, ...);</dt> 
 
<dt>Readonly::Hash %h =&gt; {key =&gt; value, key =&gt; value, ...};</dt> 
<dd>Creates a nonmodifiable hash, %h, and assigns the specified keys and values to it. Thereafter, its keys or values may not be changed. Any attempt to do so will cause your program to die. <p>A list of keys and values may be specified (with parentheses in the synopsis above), or a hash reference may be specified (curly braces in the synopsis above). If a list is specified, it must have an even number of elements, or the function will die.</p> <p>If any of the values is a reference to a scalar, array, or hash, then this function will mark the scalar, array, or hash it points to as being Readonly as well, and it will recursively traverse the structure, marking the whole thing as Readonly. Usually, this is what you want. However, if you want only the hash %h itself marked as Readonly, use &quot;Hash1&quot;.</p> <p>If %h is already a Readonly variable, the program will die with an error about reassigning Readonly variables.</p> </dd> 
<dt>Readonly $var =&gt; $value;</dt> 
 
<dt>Readonly @arr =&gt; (value, value, ...);</dt> 
 
<dt>Readonly %h =&gt; (key =&gt; value, ...);</dt> 
 
<dt>Readonly %h =&gt; {key =&gt; value, ...};</dt> 
 
<dt>Readonly $var;</dt> 
<dd>The &quot;Readonly&quot; function is an alternate to the &quot;Scalar&quot;, &quot;Array&quot;, and &quot;Hash&quot; functions. It has the advantage (if you consider it an advantage) of being one function. That may make your program look neater, if you're initializing a whole bunch of constants at once. You may or may not prefer this uniform style. <p>It has the disadvantage of having a slightly different syntax for versions of Perl prior to 5.8. For earlier versions, you must supply a backslash, because it requires a reference as the first parameter.</p>  <pre>    Readonly \$var =&gt; $value;
    Readonly \@arr =&gt; (value, value, ...);
    Readonly \%h   =&gt; (key =&gt; value, ...);
    Readonly \%h   =&gt; {key =&gt; value, ...};
    </pre> <p>You may or may not consider this ugly.</p> <p>Note that you can create implicit undefined variables with this function like so &quot;Readonly my $var;&quot; while a verbose undefined value must be passed to the standard &quot;Scalar&quot;, &quot;Array&quot;, and &quot;Hash&quot; functions.</p> </dd> 
<dt>Readonly::Scalar1 $var =&gt; $value;</dt> 
 
<dt>Readonly::Array1 @arr =&gt; (value, value, ...);</dt> 
 
<dt>Readonly::Hash1 %h =&gt; (key =&gt; value, key =&gt; value, ...);</dt> 
 
<dt>Readonly::Hash1 %h =&gt; {key =&gt; value, key =&gt; value, ...};</dt> 
<dd>These alternate functions create shallow Readonly variables, instead of deep ones. For example:  <pre>    Readonly::Array1 @shal =&gt; (1, 2, {perl=&gt;'Rules', java=&gt;'Bites'}, 4, 5);
    Readonly::Array  @deep =&gt; (1, 2, {perl=&gt;'Rules', java=&gt;'Bites'}, 4, 5);
    $shal[1] = 7;           # error
    $shal[2]{APL}='Weird';  # Allowed! since the hash isn't Readonly
    $deep[1] = 7;           # error
    $deep[2]{APL}='Weird';  # error, since the hash is Readonly
    </pre> </dd>
</dl> <h2>Cloning</h2>
<p>When cloning using Storable or Clone you will notice that the value stays readonly, which is correct. If you want to clone the value without copying the readonly flag, use the &quot;Clone&quot; function:</p>

<pre>    Readonly::Scalar my $scalar =&gt; {qw[this that]};
    # $scalar-&gt;{'eh'} = 'foo'; # Modification of a read-only value attempted
    my $scalar_clone = Readonly::Clone $scalar;
    $scalar_clone-&gt;{'eh'} = 'foo';
    # $scalar_clone is now {this =&gt; 'that', eh =&gt; 'foo'};
</pre>
<p>The new variable ($scalar_clone) is a mutable clone of the original $scalar.</p> <h2>Examples</h2>
<p>These are a few very simple examples:</p> <h3>Scalars</h3>
<p>A plain old read-only value</p>

<pre>    Readonly::Scalar $a =&gt; &quot;A string value&quot;;
</pre>
<p>The value need not be a compile-time constant:</p>

<pre>    Readonly::Scalar $a =&gt; $computed_value;
</pre> <h3>Arrays/Lists</h3>
<p>A read-only array:</p>

<pre>    Readonly::Array @a =&gt; (1, 2, 3, 4);
</pre>
<p>The parentheses are optional:</p>

<pre>    Readonly::Array @a =&gt; 1, 2, 3, 4;
</pre>
<p>You can use Perl's built-in array quoting syntax:</p>

<pre>    Readonly::Array @a =&gt; qw/1 2 3 4/;
</pre>
<p>You can initialize a read-only array from a variable one:</p>

<pre>    Readonly::Array @a =&gt; @computed_values;
</pre>
<p>A read-only array can be empty, too:</p>

<pre>    Readonly::Array @a =&gt; ();
    Readonly::Array @a;        # equivalent
</pre> <h3>Hashes</h3>
<p>Typical usage:</p>

<pre>    Readonly::Hash %a =&gt; (key1 =&gt; 'value1', key2 =&gt; 'value2');
</pre>
<p>A read-only hash can be initialized from a variable one:</p>

<pre>    Readonly::Hash %a =&gt; %computed_values;
</pre>
<p>A read-only hash can be empty:</p>

<pre>    Readonly::Hash %a =&gt; ();
    Readonly::Hash %a;        # equivalent
</pre>
<p>If you pass an odd number of values, the program will die:</p>

<pre>    Readonly::Hash %a =&gt; (key1 =&gt; 'value1', &quot;value2&quot;);
    # This dies with &quot;May not store an odd number of values in a hash&quot;
</pre> <h2>Exports</h2>
<p>Historically, this module exports the &quot;Readonly&quot; symbol into the calling program's namespace by default. The following symbols are also available for import into your program, if you like: &quot;Scalar&quot;, &quot;Scalar1&quot;, &quot;Array&quot;, &quot;Array1&quot;, &quot;Hash&quot;, and &quot;Hash1&quot;.</p> <h2>Internals</h2>
<p>Some people simply do not understand the relationship between this module and Readonly::XS so I'm adding this section. Odds are, they still won't understand but I like to write so...</p>
<p>In the past, Readonly's &quot;magic&quot; was performed by &quot;tie()&quot;-ing variables to the &quot;Readonly::Scalar&quot;, &quot;Readonly::Array&quot;, and &quot;Readonly::Hash&quot; packages (not to be confused with the functions of the same names) and acting on &quot;WRITE&quot;, &quot;READ&quot;, et. al. While this worked well, it was slow. Very slow. Like 20-30 times slower than accessing variables directly or using one of the other const-related modules that have cropped up since Readonly was released in 2003.</p>
<p>To 'fix' this, Readonly::XS was written. If installed, Readonly::XS used the internal methods &quot;SvREADONLY&quot; and &quot;SvREADONLY_on&quot; to lock simple scalars. On the surface, everything was peachy but things weren't the same behind the scenes. In edge cases, code performed very differently if Readonly::XS was installed and because it wasn't a required dependency in most code, it made downstream bugs very hard to track.</p>
<p>In the years since Readonly::XS was released, the then private internal methods have been exposed and can be used in pure perl. Similar modules were written to take advantage of this and a patch to Readonly was created. We no longer need to build and install another module to make Readonly useful on modern builds of perl.</p>
<ul> <li>You do not need to install Readonly::XS.</li> <li>You should stop listing Readonly::XS as a dependency or expect it to be installed.</li> <li>Stop testing the $Readonly::XSokay variable!</li>
</ul> <h2>Requirements</h2>
<p>Please note that most users of Readonly no longer need to install the companion module Readonly::XS which is recommended but not required for perl 5.6.x and under. Please do not force it as a requirement in new code and do not use the package variable $Readonly::XSokay in code/tests. For more, see &quot;Internals&quot; in the section on Readonly's new internals.</p>
<p>There are no non-core requirements.</p> <h2>Bug Reports</h2>
<p>If email is better for you, my address is mentioned below but I would rather have bugs sent through the issue tracker found at http://github.com/sanko/readonly/issues.</p> <h2>Acknowledgements</h2>
<p>Thanks to Slaven Rezic for the idea of one common function (Readonly) for all three types of variables (13 April 2002).</p>
<p>Thanks to Ernest Lergon for the idea (and initial code) for deeply-Readonly data structures (21 May 2002).</p>
<p>Thanks to Damian Conway for the idea (and code) for making the Readonly function work a lot smoother under perl 5.8+.</p> <h2>Author</h2>
<p>Sanko Robinson &lt;sanko@cpan.org&gt; - http://sankorobinson.com/</p>
<p>CPAN ID: SANKO</p>
<p>Original author: Eric J. Roode, roode@cpan.org</p> <h2>License and Legal</h2>
<p>Copyright (C) 2013-2016 by Sanko Robinson &lt;sanko@cpan.org&gt;</p>
<p>Copyright (c) 2001-2004 by Eric J. Roode. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
