---
title: "Data::Fake(3)"
name: "data-fake"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake/"
description: "Data::Fake – Declaratively generate fake structured data for testing"
---

<p>Data::Fake – Declaratively generate fake structured data for testing</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake qw/Core Names Text Dates/;
    my $hero_generator = fake_hash(
        {
            name      =&gt; fake_name(),
            battlecry =&gt; fake_sentences(1),
            birthday  =&gt; fake_past_datetime("%Y-%m-%d"),
            friends   =&gt; fake_array( fake_int(2,4), fake_name() ),
            gender    =&gt; fake_pick(qw/Male Female Other/),
        }
    );
    my $hero = $hero_generator-&gt;();
    ### example output ###
    # {
    #    'name'      =&gt; 'Antonio Nicholas Preston'
    #    'battlecry' =&gt; 'Est ipsum corrupti quia voluptatibus.',
    #    'birthday'  =&gt; '2004-04-21',
    #    'friends'   =&gt; [
    #                     'Jaylin Lillianna Morgan',
    #                     'Colin Noel Estes',
    #                     'Justice Aron Hale',
    #                     'Franco Zane Oneil'
    #                   ],
    #    'gender'    =&gt; 'Male',
    # };</code></pre><h2>DESCRIPTION</h2>
<p>This module generates randomized, fake structured data using declarative syntax.</p>
<p>&quot;Data::Fake&quot; is built on higher-order programming principles. It provides users with &quot;factory&quot; functions, which create &quot;generator&quot; functions for specific pieces of data.</p>
<p>Wherever randomized, fake data is desired, a generator code reference is used as a placeholder for the desired output. Each time the top-level generator is run, nested generators are recursively run to turn placeholders into the desired randomized data.</p>
<p>For example, the SYNOPSIS declares the desired form of a &quot;hero&quot; using the &quot;fake_hash&quot; factory function. The input is a hash-reference, with nested generators created as placeholders by the &quot;fake_name&quot;, &quot;fake_sentences&quot;, etc. factory functions:</p>

<pre>    my $hero_generator = fake_hash(
        {
            name      =&gt; fake_name(),
            battlecry =&gt; fake_sentences(1),
            birthday  =&gt; fake_past_datetime(&quot;%Y-%m-%d&quot;),
            friends   =&gt; fake_array( fake_int(2,4), fake_name() ),
            gender    =&gt; fake_pick(qw/Male Female Other/),
        }
    );
</pre>
<p>Every time $hero_generator is run, a new hash is generated based on the template and nested generators.</p> <h2>USAGE</h2> <h3>Loading the right submodules</h3>
<p>Factory functions are exported by submodules, loosely grouped by topic:</p>
<ul> <li>Data::Fake::Core – general purpose generators: hashes, arrays, numeric values, string templates</li> <li>Data::Fake::Company – company name, job title</li> <li>Data::Fake::Dates – past and future dates</li> <li>Data::Fake::Internet – domain names, email addresses</li> <li>Data::Fake::Names – first and last names</li> <li>Data::Fake::Text – characters, words, sentences, paragraphs</li>
</ul>
<p>Submodules can be loaded directly, to control exactly which functions are exported, or they can be loaded by the &quot;Data::Fake&quot; import function like so:</p>

<pre>    use Data::Fake qw/Core Company Dates Names/;
</pre>
<p>In this case, the listed submodules are loaded and all their functions are imported.</p> <h3>Constructing the desired output</h3>
<p>Use the factory functions to construct a generator for your data. Start with the highest level structure using fake_hash or fake_array. Use other factory functions to create placeholders with specific data types.</p>
<p>For example, a hash generator with placeholders for phone numbers:</p>

<pre>    $hash_generator = fake_hash(
        {
            home =&gt; fake_digits(&quot;###-###-####&quot;),
            work =&gt; fake_digits(&quot;###-###-####&quot;),
            cell =&gt; fake_digits(&quot;###-###-####&quot;),
        }
    );
</pre>
<p>Or build them up piece by piece. For example, an array of 100 of the previous hash references:</p>

<pre>    $array_generator = fake_array( 100, $hash_generator );
</pre>
<p>Then generate the hundred instances, each with three fake phone numbers:</p>

<pre>    $aoh = $array_generator-&gt;();
</pre>
<p>See Data::Fake::Examples for ideas for how to use and combine generators.</p> <h3>Using custom generators</h3>
<p>Generators are just code references. You can use your own anywhere a Data::Fake generator could be used:</p>

<pre>    $generator = fake_hash(
        favorite_color =&gt; \&amp;my_favorite_color_picker,
        number_squared =&gt; sub { ( int(rand(10)) + 1 ) ** 2 },
    );
</pre>
<p>You can (and probably should) write your own factory functions for anything complex or that you'll use more than once. You can use Data::Fake generators as part of these functions.</p>

<pre>    use Data::Fake qw/Core/;
    sub fake_squared_int {
        my $max_int = shift;
        my $prng = fake_int( 1, $max_int );
        return sub { $prng-&gt;() ** 2 };
    }
    $generator = fake_hash(
        number_squared =&gt; fake_squared_int(10),
    );
</pre> <h3>Caveats and special cases</h3>
<p>Because many data structures are walked recursively looking for code-references to replace, circular references will cause an infinite loop.</p>
<p>If you need a code references as part of your output data structure, you need to wrap it in a code reference.</p>

<pre>    $generator = fake_hash(
        a_function =&gt; sub { \&amp;some_function },
    );
</pre> <h2>CONTRIBUTING</h2>
<p>If you have ideas for additional generator functions and think they would be sensible additions to the main distribution, please open a support ticket to discuss it. To be included in the main distribution, additional generator functions should add few, if any, additional dependencies.</p>
<p>If you would like to release your own distributions in the &quot;Data::Fake::*&quot; namespace, please follow the conventions of the existing modules:</p>
<ul> <li>factory function names start with &quot;fake_&quot;</li> <li>export all factory functions by default</li> <li>allow code-references where you would allow a sizing constant</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Data::Faker – similar but object oriented; doesn't do structured data; always loads all plugins</li> <li>Data::Random – generate several random types of data</li> <li>Test::Sims – generator for libraries generating random data</li> <li>Text::Lorem – just fake text</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Chloé Kekoa &lt;50083900+chloekek@users.noreply.github.com&gt;</li> <li>José Joaquín Atria &lt;jjatria@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li> <li>Stuart Skelton &lt;stuarts@broadbean.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
