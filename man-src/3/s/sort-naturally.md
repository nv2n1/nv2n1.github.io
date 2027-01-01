---
title: "Sort::Naturally(3)"
name: "sort-naturally"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-naturally/"
description: "Sort::Naturally – sort lexically, but sort numeral parts numerically"
---

<p>Sort::Naturally -- sort lexically, but sort numeral parts numerically</p> <h2>SYNOPSIS</h2>
<pre><code>  @them = nsort(qw(
   foo12a foo12z foo13a foo 14 9x foo12 fooa foolio Foolio Foo12a
  ));
  print join(' ', @them), "\n";</code></pre><p>Prints:</p><pre><code>  9x 14 foo fooa foolio Foolio foo12 foo12a Foo12a foo12z foo13a
(Or "foo12a" + "Foo12a" and "foolio" + "Foolio" and might be switched, depending on your locale.)</code></pre><h2>DESCRIPTION</h2>
<p>This module exports two functions, &quot;nsort&quot; and &quot;ncmp&quot;; they are used in implementing my idea of a &quot;natural sorting&quot; algorithm. Under natural sorting, numeric substrings are compared numerically, and other word-characters are compared lexically.</p>
<p>This is the way I define natural sorting:</p>
<ul> <li>Non-numeric word-character substrings are sorted lexically, case-insensitively: &quot;Foo&quot; comes between &quot;fish&quot; and &quot;fowl&quot;.</li> <li>Numeric substrings are sorted numerically: &quot;100&quot; comes after &quot;20&quot;, not before.</li> <li>\W substrings (neither words-characters nor digits) are <i>ignored</i>.</li> <li>Our use of \w, \d, \D, and \W is locale-sensitive: Sort::Naturally uses a &quot;use locale&quot; statement.</li> <li>When comparing two strings, where a numeric substring in one place is <i>not</i> up against a numeric substring in another, the non-numeric always comes first. This is fudged by reading pretending that the lack of a number substring has the value -1, like so:  <pre>  foo       =&gt;  &quot;foo&quot;,  -1
  foobar    =&gt;  &quot;foo&quot;,  -1,  &quot;bar&quot;
  foo13     =&gt;  &quot;foo&quot;,  13,
  foo13xyz  =&gt;  &quot;foo&quot;,  13,  &quot;xyz&quot;
    </pre> <p>That's so that &quot;foo&quot; will come before &quot;foo13&quot;, which will come before &quot;foobar&quot;.</p> </li> <li>The start of a string is exceptional: leading non-\W (non-word, non-digit) components are are ignored, and numbers come <i>before</i> letters.</li> <li>I define &quot;numeric substring&quot; just as sequences matching m/\d+/ -- scientific notation, commas, decimals, etc., are not seen. If your data has thousands separators in numbers (&quot;20,000 Leagues Under The Sea&quot; or &quot;20.000 lieues sous les mers&quot;), consider stripping them before feeding them to &quot;nsort&quot; or &quot;ncmp&quot;.</li>
</ul> <h3>The nsort function</h3>
<p>This function takes a list of strings, and returns a copy of the list, sorted.</p>
<p>This is what most people will want to use:</p>

<pre>  @stuff = nsort(...list...);
</pre>
<p>When nsort needs to compare non-numeric substrings, it uses Perl's &quot;lc&quot; function in scope of a &lt;use locale&gt;. And when nsort needs to lowercase things, it uses Perl's &quot;lc&quot; function in scope of a &lt;use locale&gt;. If you want nsort to use other functions instead, you can specify them in an arrayref as the first argument to nsort:</p>

<pre>  @stuff = nsort( [
                    \&amp;string_comparator,   # optional
                    \&amp;lowercaser_function  # optional
                  ],
                  ...list...
                );
</pre>
<p>If you want to specify a string comparator but no lowercaser, then the options list is &quot;[\&amp;comparator, '']&quot; or &quot;[\&amp;comparator]&quot;. If you want to specify no string comparator but a lowercaser, then the options list is &quot;['', \&amp;lowercaser]&quot;.</p>
<p>Any comparator you specify is called as &quot;$comparator-&gt;($left, $right)&quot;, and, like a normal Perl &quot;cmp&quot; replacement, must return -1, 0, or 1 depending on whether the left argument is stringwise less than, equal to, or greater than the right argument.</p>
<p>Any lowercaser function you specify is called as &quot;$lowercased = $lowercaser-&gt;($original)&quot;. The routine must not modify its $_[0].</p> <h3>The ncmp function</h3>
<p>Often, when sorting non-string values like this:</p>

<pre>   @objects_sorted = sort { $a-&gt;tag cmp $b-&gt;tag } @objects;
</pre>
<p>...or even in a Schwartzian transform, like this:</p>

<pre>   @strings =
     map $_-&gt;[0]
     sort { $a-&gt;[1] cmp $b-&gt;[1] }
     map { [$_, make_a_sort_key_from($_) ]
     @_
   ;
</pre>
<p>...you wight want something that replaces not &quot;sort&quot;, but &quot;cmp&quot;. That's what Sort::Naturally's &quot;ncmp&quot; function is for. Call it with the syntax &quot;ncmp($left,$right)&quot; instead of &quot;$left cmp $right&quot;, but otherwise it's a fine replacement:</p>

<pre>   @objects_sorted = sort { ncmp($a-&gt;tag,$b-&gt;tag) } @objects;
   @strings =
     map $_-&gt;[0]
     sort { ncmp($a-&gt;[1], $b-&gt;[1]) }
     map { [$_, make_a_sort_key_from($_) ]
     @_
   ;
</pre>
<p>Just as with &quot;nsort&quot; can take different a string-comparator and/or lowercaser, you can do the same with &quot;ncmp&quot;, by passing an arrayref as the first argument:</p>

<pre>  ncmp( [
          \&amp;string_comparator,   # optional
          \&amp;lowercaser_function  # optional
        ],
        $left, $right
      )
</pre>
<p>You might get string comparators from Sort::ArbBiLex.</p> <h2>NOTES</h2>
<ul> <li>This module is not a substitute for Sort::Versions! If you just need proper version sorting, use <i>that!</i></li> <li>If you need something that works <i>sort of</i> like this module's functions, but not quite the same, consider scouting thru this module's source code, and adapting what you see. Besides the functions that actually compile in this module, after the POD, there's several alternate attempts of mine at natural sorting routines, which are not compiled as part of the module, but which you might find useful. They should all be <i>working</i> implementations of slightly different algorithms (all of them based on Martin Pool's &quot;nsort&quot;) which I eventually discarded in favor of my algorithm. If you are having to naturally-sort <i>very large</i> data sets, and sorting is getting ridiculously slow, you might consider trying one of those discarded functions -- I have a feeling they might be faster on large data sets. Benchmark them on your data and see. (Unless you <i>need</i> the speed, don't bother. Hint: substitute &quot;sort&quot; for &quot;nsort&quot; in your code, and unless your program speeds up drastically, it's not the sorting that's slowing things down. But if it <i>is</i> &quot;nsort&quot; that's slowing things down, consider just:  <pre>      if(@set &gt;= SOME_VERY_BIG_NUMBER) {
        no locale; # vroom vroom
        @sorted = sort(@set);  # feh, good enough
      } elsif(@set &gt;= SOME_BIG_NUMBER) {
        use locale;
        @sorted = sort(@set);  # feh, good enough
      } else {
        # but keep it pretty for normal cases
        @sorted = nsort(@set);
      }
    </pre> </li> <li>If you do adapt the routines in this module, email me; I'd just be interested in hearing about it.</li> <li>Thanks to the EFNet #perl people for encouraging this module, especially magister and a-mused.</li>
</ul> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2001, Sean M. Burke &quot;sburke@cpan.org&quot;, all rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot;</p>
