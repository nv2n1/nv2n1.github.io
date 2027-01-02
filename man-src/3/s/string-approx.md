---
title: "String::Approx(3)"
name: "string-approx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-approx/"
description: "String::Approx – Perl extension for approximate matching (fuzzy matching)"
---

<p>String::Approx – Perl extension for approximate matching (fuzzy matching)</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::Approx 'amatch';
  print if amatch("foobar");
  my @matches = amatch("xyzzy", @inputs);
  my @catches = amatch("plugh", ['2'], @inputs);</code></pre><h2>DESCRIPTION</h2>
<p>String::Approx lets you match and substitute strings approximately. With this you can emulate errors: typing errors, spelling errors, closely related vocabularies (colour color), genetic mutations (GAG ACT), abbreviations (McScot, MacScot).</p>
<p>NOTE: String::Approx suits the task of <b>string matching</b>, not <b>string comparison</b>, and it works for <b>strings</b>, not for <b>text</b>.</p>
<p>If you want to compare strings for similarity, you probably just want the Levenshtein edit distance (explained below), the Text::Levenshtein and Text::LevenshteinXS modules in CPAN. See also Text::WagnerFischer and Text::PhraseDistance. (There are functions for this in String::Approx, e.g. <b>adist()</b>, but their results sometimes differ from the bare Levenshtein et al.)</p>
<p>If you want to compare things like text or source code, consisting of <b>words</b> or <b>tokens</b> and <b>phrases</b> and <b>sentences</b>, or <b>expressions</b> and <b>statements</b>, you should probably use some other tool than String::Approx, like for example the standard UNIX <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) tool, or the Algorithm::Diff module from CPAN.</p>
<p>The measure of <b>approximateness</b> is the <i>Levenshtein edit distance</i>. It is the total number of &quot;edits&quot;: insertions,</p>

<pre>        word world
</pre>
<p>deletions,</p>

<pre>        monkey money
</pre>
<p>and substitutions</p>

<pre>        sun fun
</pre>
<p>required to transform a string to another string. For example, to transform <i>&quot;lead&quot;</i> into <i>&quot;gold&quot;</i>, you need three edits:</p>

<pre>        lead gead goad gold
</pre>
<p>The edit distance of &quot;lead&quot; and &quot;gold&quot; is therefore three, or 75%.</p>
<p><b>String::Approx</b> uses the Levenshtein edit distance as its measure, but String::Approx is not well-suited for comparing strings of different length, in other words, if you want a &quot;fuzzy eq&quot;, see above. String::Approx is more like regular expressions or <b>index()</b>, it finds substrings that are close matches.&gt;</p> <h2>MATCH</h2>
<pre>        use String::Approx 'amatch';
        $matched     = amatch(&quot;pattern&quot;) 
        $matched     = amatch(&quot;pattern&quot;, [ modifiers ])
        $any_matched = amatch(&quot;pattern&quot;, @inputs) 
        $any_matched = amatch(&quot;pattern&quot;, [ modifiers ], @inputs)
        @match       = amatch(&quot;pattern&quot;) 
        @match       = amatch(&quot;pattern&quot;, [ modifiers ])
        @matches     = amatch(&quot;pattern&quot;, @inputs) 
        @matches     = amatch(&quot;pattern&quot;, [ modifiers ], @inputs)
</pre>
<p>Match <b>pattern</b> approximately. In list context return the matched <b>@inputs</b><b></b>. If no inputs are given, match against the <b></b><b>$_</b><b></b>. In scalar context return true if <i>any</i> of the inputs match, false if none match.</p>
<p>Notice that the pattern is a string. Not a regular expression. None of the regular expression notations (^, ., *, and so on) work. They are characters just like the others. Note-on-note: some limited form of <i>&quot;regular expressionism&quot;</i> is planned in future: for example character classes ([abc]) and <i>any-chars</i> (.). But that feature will be turned on by a special <i>modifier</i> (just a guess: &quot;r&quot;), so there should be no backward compatibility problem.</p>
<p>Notice also that matching is not symmetric. The inputs are matched against the pattern, not the other way round. In other words: the pattern can be a substring, a submatch, of an input element. An input element is always a superstring of the pattern.</p> <h3>MODIFIERS</h3>
<p>With the modifiers you can control the amount of approximateness and certain other control variables. The modifiers are one or more strings, for example <b>&quot;i&quot;</b>, within a string optionally separated by whitespace. The modifiers are inside an anonymous array: the <b>[ ]</b> in the syntax are not notational, they really do mean <b>[ ]</b>, for example <b>[ &quot;i&quot;, &quot;2&quot; ]</b>. <b>[&quot;2 i&quot;]</b> would be identical.</p>
<p>The implicit default approximateness is 10%, rounded up. In other words: every tenth character in the pattern may be an error, an edit. You can explicitly set the maximum approximateness by supplying a modifier like</p>

<pre>        number
        number%
</pre>
<p>Examples: <b>&quot;3&quot;</b>, <b>&quot;15%&quot;</b>.</p>
<p>Note that &quot;0%&quot; is not rounded up, it is equal to 0.</p>
<p>Using a similar syntax you can separately control the maximum number of insertions, deletions, and substitutions by prefixing the numbers with I, D, or S, like this:</p>

<pre>        Inumber
        Inumber%
        Dnumber
        Dnumber%
        Snumber
        Snumber%
</pre>
<p>Examples: <b>&quot;I2&quot;</b>, <b>&quot;D20%&quot;</b>, <b>&quot;S0&quot;</b>.</p>
<p>You can ignore case (<b>&quot;A&quot;</b> becames equal to <b>&quot;a&quot;</b> and vice versa) by adding the <b>&quot;i&quot;</b> modifier.</p>
<p>For example</p>

<pre>        [ &quot;i 25%&quot;, &quot;S0&quot; ]
</pre>
<p>means <i>ignore case</i>, <i>allow every fourth character to be &quot;an edit&quot;</i>, but allow <i>no substitutions</i>. (See NOTES about disallowing substitutions or insertions.)</p>
<p>NOTE: setting &quot;I0 D0 S0&quot; is not equivalent to using <b>index()</b>. If you want to use <b>index()</b>, use <b>index()</b>.</p> <h2>SUBSTITUTE</h2>
<pre>        use String::Approx 'asubstitute';
        @substituted = asubstitute(&quot;pattern&quot;, &quot;replacement&quot;)
        @substituted = asubstitute(&quot;pattern&quot;, &quot;replacement&quot;, @inputs) 
        @substituted = asubstitute(&quot;pattern&quot;, &quot;replacement&quot;, [ modifiers ])
        @substituted = asubstitute(&quot;pattern&quot;, &quot;replacement&quot;,
                                   [ modifiers ], @inputs)
</pre>
<p>Substitute approximate <b>pattern</b> with <b>replacement</b> and return as a list &lt;copies&gt; of <b>@inputs</b><b></b>, the substitutions having been made on the elements that did match the pattern. If no inputs are given, substitute in the <b></b><b>$_</b><b></b>. The replacement can contain magic strings <b>$&amp;</b>, <b>$`</b>, <b>$'</b> that stand for the matched string, the string before it, and the string after it, respectively. All the other arguments are as in amatch(), plus one additional modifier, <b>&quot;g&quot;</b> which means substitute globally (all the matches in an element and not just the first one, as is the default).</p>
<p>See &quot;BAD NEWS&quot; about the unfortunate stinginess of asubstitute().</p> <h2>INDEX</h2>
<pre>        use String::Approx 'aindex';
        $index   = aindex(&quot;pattern&quot;)
        @indices = aindex(&quot;pattern&quot;, @inputs)
        $index   = aindex(&quot;pattern&quot;, [ modifiers ])
        @indices = aindex(&quot;pattern&quot;, [ modifiers ], @inputs)
</pre>
<p>Like amatch() but returns the index/indices at which the pattern matches approximately. In list context and if @inputs are used, returns a list of indices, one index for each input element. If there's no approximate match, -1 is returned as the index.</p>
<p>NOTE: if there is character repetition (e.g. &quot;aa&quot;) either in the pattern or in the text, the returned index might start &quot;too early&quot;. This is consistent with the goal of the module of matching &quot;as early as possible&quot;, just like regular expressions (that there might be a &quot;less approximate&quot; match starting later is of somewhat irrelevant).</p>
<p>There's also backwards-scanning arindex().</p> <h2>SLICE</h2>
<pre>        use String::Approx 'aslice';
        ($index, $size)   = aslice(&quot;pattern&quot;)
        ([$i0, $s0], ...) = aslice(&quot;pattern&quot;, @inputs)
        ($index, $size)   = aslice(&quot;pattern&quot;, [ modifiers ])
        ([$i0, $s0], ...) = aslice(&quot;pattern&quot;, [ modifiers ], @inputs)
</pre>
<p>Like aindex() but returns also the size (length) of the match. If the match fails, returns an empty list (when matching against $_) or an empty anonymous list corresponding to the particular input.</p>
<p>NOTE: size of the match will very probably be something you did not expect (such as longer than the pattern, or a negative number). This may or may not be fixed in future releases. Also the beginning of the match may vary from the expected as with <b>aindex()</b>, see above.</p>
<p>If the modifier</p>

<pre>        &quot;minimal_distance&quot;
</pre>
<p>is used, the minimal possible edit distance is returned as the third element:</p>

<pre>        ($index, $size, $distance) = aslice(&quot;pattern&quot;, [ modifiers ])
        ([$i0, $s0, $d0], ...)     = aslice(&quot;pattern&quot;, [ modifiers ], @inputs)
</pre> <h2>DISTANCE</h2>
<pre>        use String::Approx 'adist';
        $dist = adist(&quot;pattern&quot;, $input);
        @dist = adist(&quot;pattern&quot;, @input);
</pre>
<p>Return the <i>edit distance</i> or distances between the pattern and the input or inputs. Zero edit distance means exact match. (Remember that the match can 'float' in the inputs, the match is a substring match.) If the pattern is longer than the input or inputs, the returned distance or distances is or are negative.</p>

<pre>        use String::Approx 'adistr';
        $dist = adistr(&quot;pattern&quot;, $input);
        @dist = adistr(&quot;pattern&quot;, @inputs);
</pre>
<p>Return the <b>relative</b> <i>edit distance</i> or distances between the pattern and the input or inputs. Zero relative edit distance means exact match, one means completely different. (Remember that the match can 'float' in the inputs, the match is a substring match.) If the pattern is longer than the input or inputs, the returned distance or distances is or are negative.</p>
<p>You can use <b>adist()</b> or <b>adistr()</b> to sort the inputs according to their approximateness:</p>

<pre>        my %d;
        @d{@inputs} = map { abs } adistr(&quot;pattern&quot;, @inputs);
        my @d = sort { $d{$a} &lt;=&gt; $d{$b} } @inputs;
</pre>
<p>Now @d contains the inputs, the most like &quot;pattern&quot; first.</p> <h2>CONTROLLING THE CACHE</h2>
<p>&quot;String::Approx&quot; maintains a LU (least-used) cache that holds the 'matching engines' for each instance of a <i>pattern+modifiers</i>. The cache is intended to help the case where you match a small set of patterns against a large set of string. However, the more engines you cache the more you eat memory. If you have a lot of different patterns or if you have a lot of memory to burn, you may want to control the cache yourself. For example, allowing a larger cache consumes more memory but probably runs a little bit faster since the cache fills (and needs flushing) less often.</p>
<p>The cache has two parameters: <i>max</i> and <i>purge</i>. The first one is the maximum size of the cache and the second one is the cache flushing ratio: when the number of cache entries exceeds <i>max</i>, <i>max</i> times <i>purge</i> cache entries are flushed. The default values are 1000 and 0.75, respectively, which means that when the 1001st entry would be cached, 750 least used entries will be removed from the cache. To access the parameters you can use the calls</p>

<pre>        $now_max = String::Approx::cache_max();
        String::Approx::cache_max($new_max);
        $now_purge = String::Approx::cache_purge();
        String::Approx::cache_purge($new_purge);
        $limit = String::Approx::cache_n_purge();
</pre>
<p>To be honest, there are actually <b>two</b> caches: the first one is used far the patterns with no modifiers, the second one for the patterns with pattern modifiers. Using the standard parameters you will therefore actually cache up to 2000 entries. The above calls control both caches for the same price.</p>
<p>To disable caching completely use</p>

<pre>        String::Approx::cache_disable();
</pre>
<p>Note that this doesn't flush any possibly existing cache entries, to do that use</p>

<pre>        String::Approx::cache_flush_all();
</pre> <h2>NOTES</h2>
<p>Because matching is by <i>substrings</i>, not by whole strings, insertions and substitutions produce often very similar results: &quot;abcde&quot; matches &quot;axbcde&quot; either by insertion <b>or</b> substitution of &quot;x&quot;.</p>
<p>The maximum edit distance is also the maximum number of edits. That is, the <b>&quot;I2&quot;</b> in</p>

<pre>        amatch(&quot;abcd&quot;, [&quot;I2&quot;])
</pre>
<p>is useless because the maximum edit distance is (implicitly) 1. You may have meant to say</p>

<pre>        amatch(&quot;abcd&quot;, [&quot;2D1S1&quot;])
</pre>
<p>or something like that.</p>
<p>If you want to simulate transposes</p>

<pre>        feet fete
</pre>
<p>you need to allow at least edit distance of two because in terms of our edit primitives a transpose is first one deletion and then one insertion.</p> <h3>TEXT POSITION</h3>
<p>The starting and ending positions of matching, substituting, indexing, or slicing can be changed from the beginning and end of the input(s) to some other positions by using either or both of the modifiers</p>

<pre>        &quot;initial_position=24&quot;
        &quot;final_position=42&quot;
</pre>
<p>or the both the modifiers</p>

<pre>        &quot;initial_position=24&quot;
        &quot;position_range=10&quot;
</pre>
<p>By setting the <b>&quot;position_range&quot;</b> to be zero you can limit (anchor) the operation to happen only once (if a match is possible) at the position.</p> <h2>VERSION</h2>
<p>Major release 3.</p> <h2>CHANGES FROM VERSION 2</h2> <h3>GOOD NEWS</h3>
<dl> 
<dt>The version 3 is 2-3 times faster than version 2</dt> 
 
<dt>No pattern length limitation</dt> 
<dd>The algorithm is independent on the pattern length: its time complexity is <i>O(kn)</i>, where <i>k</i> is the number of edits and <i>n</i> the length of the text (input). The preprocessing of the pattern will of course take some <i>O(m)</i> (<i>m</i> being the pattern length) time, but amatch() and asubstitute() cache the result of this preprocessing so that it is done only once per pattern.</dd>
</dl> <h3>BAD NEWS</h3>
<dl> 
<dt>You do need a C compiler to install the module</dt> 
<dd>Perl's regular expressions are no more used; instead a faster and more scalable algorithm written in C is used.</dd> 
<dt>asubstitute() is now always stingy</dt> 
<dd>The string matched and substituted is now always stingy, as short as possible. It used to be as long as possible. This is an unfortunate change stemming from switching the matching algorithm. Example: with edit distance of two and substituting for <b>&quot;word&quot;</b> from <b>&quot;cork&quot;</b> and <b>&quot;wool&quot;</b> previously did match <b>&quot;cork&quot;</b> and <b>&quot;wool&quot;</b>. Now it does match <b>&quot;or&quot;</b> and <b>&quot;wo&quot;</b>. As little as possible, or, in other words, with as much approximateness, as many edits, as possible. Because there is no <i>need</i> to match the <b>&quot;c&quot;</b> of <b>&quot;cork&quot;</b>, it is not matched.</dd> 
<dt>no more aregex() because regular expressions are no more used</dt> 
 
<dt>no more &quot;compat1&quot; for String::Approx version 1 compatibility</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>The following people have provided valuable test cases, documentation clarifications, and other feedback:</p>
<p>Jared August, Arthur Bergman, Anirvan Chatterjee, Steve A. Chervitz, Aldo Calpini, David Curiel, Teun van den Dool, Alberto Fontaneda, Rob Fugina, Dmitrij Frishman, Lars Gregersen, Kevin Greiner, B. Elijah Griffin, Mike Hanafey, Mitch Helle, Ricky Houghton, 'idallen', Helmut Jarausch, Damian Keefe, Ben Kennedy, Craig Kelley, Franz Kirsch, Dag Kristian, Mark Land, J. D. Laub, John P. Linderman, Tim Maher, Juha Muilu, Sergey Novoselov, Andy Oram, Ji Y Park, Eric Promislow, Nikolaus Rath, Stefan Ram, Slaven Rezic, Dag Kristian Rognlien, Stewart Russell, Slaven Rezic, Chris Rosin, Pasha Sadri, Ilya Sandler, Bob J.A. Schijvenaars, Ross Smith, Frank Tobin, Greg Ward, Rich Williams, Rick Wise.</p>
<p>The matching algorithm was developed by Udi Manber, Sun Wu, and Burra Gopal in the Department of Computer Science, University of Arizona.</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001-2013 by Jarkko Hietaniemi</p>
<p>This library is free software; you can redistribute it and/or modify under either the terms of the Artistic License 2.0, or the GNU Library General Public License, Version 2. See the files Artistic and LGPL for more details.</p>
<p>Furthermore: no warranties or obligations of any kind are given, and the separate file <i>COPYRIGHT</i> must be included intact in all copies and derived materials.</p>
