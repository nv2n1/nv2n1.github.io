---
title: "Data::Fake::Core(3)"
name: "data-fake-core"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-core/"
description: "Data::Fake::Core – General purpose generators"
---

<p>Data::Fake::Core – General purpose generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Core;
    $generator = fake_hash(
        {
            ssn             =&gt; fake_digits("###-##-###"),
            phrase          =&gt; fake_template(
                                "%s world", fake_pick(qw/hello goodbye/)
                               ),
            die_rolls       =&gt; fake_array( 3, fake_int(1, 6) ),
            temperature     =&gt; fake_float(-20.0, 120.0),
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a general-purpose set of fake data functions to generate structured data, numeric data, structured strings, and weighted alternatives.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_hash</h3>
<pre>    $generator = fake_hash(
        {
            name =&gt; fake_name,
            pet =&gt; fake_pick(qw/dog cat frog/),
        }
    );
    $generator = fake_hash( @hash_or_hash_generators );
</pre>
<p>The &quot;fake_hash&quot; function returns a code reference that, when run, generates a hash reference.</p>
<p>The simplest way to use it is to provide a hash reference with some values replaced with &quot;fake_*&quot; generator functions. When the generator runs, the hash will be walked recursively and any code reference found will be replaced with its output.</p>
<p>If more than one argument is provided, when the generator runs, they will be merged according to the following rules:</p>
<ul> <li>code references will be replaced with their outputs</li> <li>after replacement, if any arguments aren't hash references, an exception will be thrown</li> <li>hash references will be shallow-merged</li>
</ul>
<p>This merging allows for generating sections of hashes differently or generating hashes that have missing keys (e.g. using &quot;fake_binomial&quot;):</p>

<pre>    # 25% of the time, generate a hash with a 'spouse' key
    $factory = fake_hash(
        { ... },
        fake_binomial( 0.25, { spouse =&gt; fake_name() }, {} ),
    );
</pre> <h3>fake_array</h3>
<pre>    $generator = fake_array( 5, fake_digits(&quot;###-###-####&quot;) );
</pre>
<p>The &quot;fake_array&quot; takes a positive integer size and source argument and returns a generator that returns an array reference with each element built from the source.</p>
<p>If the size is a code reference, it will be run and can set a different size for every array generated:</p>

<pre>    # arrays from size 1 to size 6
    $generator = fake_array( fake_int(1,6), fake_digits(&quot;###-###-###&quot;) );
</pre>
<p>If the source is a code reference, it will be run; if the source is a hash or array reference, it will be recursively evaluated like &quot;fake_hash&quot;.</p> <h3>fake_pick</h3>
<pre>    $generator = fake_pick( qw/one two three/ );
    $generator = fake_pick( @generators );
</pre>
<p>Given literal values or code references, returns a generator that randomly selects one of them with equal probability. If the choice is a code reference, it will be run; if the choice is a hash or array reference, it will be recursively evaluated like &quot;fake_hash&quot; or &quot;fake_array&quot; would do.</p> <h3>fake_binomial</h3>
<pre>    $generator = fake_binomial(
        0.90,
        { name =&gt; fake_name() }, # 90% likely
        {},                      # 10% likely
    );
    $generator = fake_binomial( $prob, $lte_outcome, $gt_outcome );
</pre>
<p>The &quot;fake_binomial&quot; function takes a probability and two outcomes. The probability (between 0 and 1.0) indicates the likelihood that the return value will the first outcome. The rest of the time, the return value will be the second outcome. If the outcome is a code reference, it will be run; if the outcome is a hash or array reference, it will be recursively evaluated like &quot;fake_hash&quot; or &quot;fake_array&quot; would do.</p> <h3>fake_weighted</h3>
<pre>    $generator = fake_weighted(
        [ 'a_choice',          1 ],
        [ 'ten_times_likely', 10 ],
        [ $another_generator,  1 ],
    );
</pre>
<p>Given a list of array references, each containing a value and a non-negative weight, returns a generator that randomly selects a value according to the relative weights.</p>
<p>If the value is a code reference, it will be run; if it is a hash or array reference, it will be recursively evaluated like &quot;fake_hash&quot; or &quot;fake_array&quot; would do.</p> <h3>fake_int</h3>
<pre>    $generator = fake_int(1, 6);
</pre>
<p>Given a minimum and a maximum value as inputs, returns a generator that will produce a random integer in that range.</p> <h3>fake_float</h3>
<pre>    $generator = fake_float(1.0, 6.0);
</pre>
<p>Given a minimum and a maximum value as inputs, returns a generator that will produce a random floating point value in that range.</p> <h3>fake_digits</h3>
<pre>    $generator = fake_digits('###-####'); # &quot;555-1234&quot;
    $generator = fake_digits('\###');     # &quot;#12&quot;
</pre>
<p>Given a text pattern, returns a generator that replaces all occurrences of the sharp character (&quot;#&quot;) with a randomly selected digit. To have a literal sharp character, escape it with a backslash (do it in a single-quoted string to avoid having to double your backslash to get a backslash in the string.).</p>
<p>Use this for phone numbers, currencies, or whatever else needs random digits:</p>

<pre>    fake_digits('###-##-####');     # US Social Security Number
    fake_digits('(###) ###-####');  # (800) 555-1212
</pre> <h3>fake_template</h3>
<pre>    $generator = fake_template(&quot;Hello, %s&quot;, fake_name());
</pre>
<p>Given a sprintf-style text pattern and a list of generators, returns a generator that, when run, executes the generators and returns the string populated with the output.</p>
<p>Use this for creating custom generators from other generators.</p> <h3>fake_join</h3>
<pre>    $generator = fake_join(&quot; &quot;, fake_first_name(), fake_surname() );
</pre>
<p>Given a character to join on a list of literals or generators, returns a generator that, when run, executes any generators and returns them concatenated together, separated by the separator character.</p>
<p>The separator itself may also be a generator if you want that degree of randomness as well.</p>

<pre>    $generator = fake_join( fake_pick( q{}, q{ }, q{,} ), @args );
</pre> <h3>fake_flatten</h3>
<pre>    $flatten_generator = fake_flatten( fake_array( 3, fake_first_name() ) );
    @array_of_names = $flatten_generator-&gt;();
</pre>
<p>Given a generator that returns an array ref (such as fake_array) or a hash ref (fake_hash), fake_flatten returns a generator that, when run, executes the generators and returns their result in a dereferenced state.</p>
<p>This is particularly useful when the return value is used directly as input to another function, for example within a fake_join.</p>

<pre>    $generator = fake_join( &quot; &quot;, $flatten_generator );
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
