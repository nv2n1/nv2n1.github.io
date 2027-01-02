---
title: "Text::BibTeX::Name(3)"
name: "text-bibtex-name"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-name/"
description: "Text::BibTeX::Name – interface to BibTeX-style author names"
---

<p>Text::BibTeX::Name – interface to BibTeX-style author names</p> <h2>SYNOPSIS</h2>
<pre><code>   use Text::BibTeX::Name;
   $name = Text::BibTeX::Name-&gt;new();
   $name-&gt;split('J. Random Hacker');
   # or:
   $name = Text::BibTeX::Name-&gt;new('J. Random Hacker');
   @firstname_tokens = $name-&gt;part ('first');
   $lastname = join (' ', $name-&gt;part ('last'));
   $format = Text::BibTeX::NameFormat-&gt;new();
   # ...customize $format...
   $formatted = $name-&gt;format ($format);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::BibTeX::Name&quot; provides an abstraction for BibTeX-style names and some basic operations on them. A name, in the BibTeX world, consists of a list of <i>tokens</i> which are divided amongst four <i>parts</i>: `first', `von', `last', and `jr'.</p>
<p>Tokens are separated by whitespace or commas at brace-level zero. Thus the name</p>

<pre>   van der Graaf, Horace Q.
</pre>
<p>has five tokens, whereas the name</p>

<pre>   {Foo, Bar, and Sons}
</pre>
<p>consists of a single token. Skip down to &quot;EXAMPLES&quot; for more examples, or read on if you want to know the exact details of how names are split into tokens and parts.</p>
<p>How tokens are divided into parts depends on the form of the name. If the name has no commas at brace-level zero (as in the second example), then it is assumed to be in either &quot;first last&quot; or &quot;first von last&quot; form. If there are no tokens that start with a lower-case letter, then &quot;first last&quot; form is assumed: the final token is the last name, and all other tokens form the first name. Otherwise, the earliest contiguous sequence of tokens with initial lower-case letters is taken as the `von' part; if this sequence includes the final token, then a warning is printed and the final token is forced to be the `last' part.</p>
<p>If a name has a single comma, then it is assumed to be in &quot;von last, first&quot; form. A leading sequence of tokens with initial lower-case letters, if any, forms the `von' part; tokens between the `von' and the comma form the `last' part; tokens following the comma form the `first' part. Again, if there are no tokens following a leading sequence of lowercase tokens, a warning is printed and the token immediately preceding the comma is taken to be the `last' part.</p>
<p>If a name has more than two commas, a warning is printed and the name is treated as though only the first two commas were present.</p>
<p>Finally, if a name has two commas, it is assumed to be in &quot;von last, jr, first&quot; form. (This is the only way to represent a name with a `jr' part.) The parsing of the name is the same as for a one-comma name, except that tokens between the two commas are taken to be the `jr' part.</p> <h2>CAVEAT</h2>
<p>The C code that does the actual work of splitting up names takes a shortcut and makes few assumptions about whitespace. In particular, there must be no leading whitespace, no trailing whitespace, no consecutive whitespace characters in the string, and no whitespace characters other than space. In other words, all whitespace must consist of lone internal spaces.</p> <h2>EXAMPLES</h2>
<p>The strings &quot;John Smith&quot; and &quot;Smith, John&quot; are different representations of the same name, so split into parts and tokens the same way, namely as:</p>

<pre>   first =&gt; ('John')
   von   =&gt; ()
   last  =&gt; ('Smith')
   jr    =&gt; ()
</pre>
<p>Note that every part is a list of tokens, even if there is only one token in that part; empty parts get empty token lists. Every token is just a string. Writing this example in actual code is simple:</p>

<pre>   $name = Text::BibTeX::Name-&gt;new(&quot;John Smith&quot;);  # or &quot;Smith, John&quot;
   $name-&gt;part ('first');       # returns list (&quot;John&quot;)
   $name-&gt;part ('last');        # returns list (&quot;Smith&quot;)
   $name-&gt;part ('von');         # returns list ()
   $name-&gt;part ('jr');          # returns list ()
</pre>
<p>(We'll omit the empty parts in the rest of the examples: just assume that any unmentioned part is an empty list.) If more than two tokens are included and there's no comma, they'll go to the first name: thus &quot;John Q. Smith&quot; splits into</p>

<pre>   first =&gt; (&quot;John&quot;, &quot;Q.&quot;))
   last  =&gt; (&quot;Smith&quot;)
</pre>
<p>and &quot;J. R. R. Tolkein&quot; into</p>

<pre>   first =&gt; (&quot;J.&quot;, &quot;R.&quot;, &quot;R.&quot;)
   last  =&gt; (&quot;Tolkein&quot;)
</pre>
<p>The ambiguous name &quot;Kevin Philips Bong&quot; splits into</p>

<pre>   first =&gt; (&quot;Kevin&quot;, &quot;Philips&quot;)
   last  =&gt; (&quot;Bong&quot;)
</pre>
<p>which may or may not be the right thing, depending on the particular person. There's no way to know though, so if this fellow's last name is &quot;Philips Bong&quot; and not &quot;Bong&quot;, the string representation of his name must disambiguate. One possibility is &quot;Philips Bong, Kevin&quot; which splits into</p>

<pre>   first =&gt; (&quot;Kevin&quot;)
   last  =&gt; (&quot;Philips&quot;, &quot;Bong&quot;)
</pre>
<p>Alternately, &quot;Kevin {Philips Bong}&quot; takes advantage of the fact that tokes are only split on whitespace <i>at brace-level zero</i>, and becomes</p>

<pre>   first =&gt; (&quot;Kevin&quot;)
   last  =&gt; (&quot;{Philips Bong}&quot;)
</pre>
<p>which is fine if your names are destined to be processed by TeX, but might be problematic in other contexts. Similarly, &quot;St John-Mollusc, Oliver&quot; becomes</p>

<pre>   first =&gt; (&quot;Oliver&quot;)
   last  =&gt; (&quot;St&quot;, &quot;John-Mollusc&quot;)
</pre>
<p>which can also be written as &quot;Oliver {St John-Mollusc}&quot;:</p>

<pre>   first =&gt; (&quot;Oliver&quot;)
   last  =&gt; (&quot;{St John-Mollusc}&quot;)
</pre>
<p>Since tokens are separated purely by whitespace, hyphenated names will work either way: both &quot;Nigel Incubator-Jones&quot; and &quot;Incubator-Jones, Nigel&quot; come out as</p>

<pre>   first =&gt; (&quot;Nigel&quot;)
   last  =&gt; (&quot;Incubator-Jones&quot;)
</pre>
<p>Multi-token last names with lowercase components -- the &quot;von part&quot; -- work fine: both &quot;Ludwig van Beethoven&quot; and &quot;van Beethoven, Ludwig&quot; parse (correctly) into</p>

<pre>   first =&gt; (&quot;Ludwig&quot;)
   von   =&gt; (&quot;van&quot;)
   last  =&gt; (&quot;Beethoven&quot;)
</pre>
<p>This allows these European aristocratic names to sort properly, i.e. <i>van Beethoven</i> under <i>B</i> rather than <i>v</i>. Speaking of aristocratic European names, &quot;Charles Louis Xavier Joseph de la Vall{\'e}e Poussin&quot; is handled just fine, and splits into</p>

<pre>   first =&gt; (&quot;Charles&quot;, &quot;Louis&quot;, &quot;Xavier&quot;, &quot;Joseph&quot;)
   von   =&gt; (&quot;de&quot;, &quot;la&quot;)
   last  =&gt; (&quot;Vall{\'e}e&quot;, &quot;Poussin&quot;)
</pre>
<p>so could be sorted under <i>V</i> rather than <i>d</i>. (Note that the sorting algorithm in Text::BibTeX::BibSort is a slavish imitiation of BibTeX 0.99, and therefore does the wrong thing with these names: the sort key starts with the &quot;von&quot; part.)</p>
<p>However, capitalized &quot;von parts&quot; don't work so well: &quot;R. J. Van de Graaff&quot; splits into</p>

<pre>   first =&gt; (&quot;R.&quot;, &quot;J.&quot;, &quot;Van&quot;)
   von   =&gt; (&quot;de&quot;)
   last  =&gt; (&quot;Graaff&quot;)
</pre>
<p>which is clearly wrong. This name should be represented as &quot;Van de Graaff, R. J.&quot;</p>

<pre>   first =&gt; (&quot;R.&quot;, &quot;J.&quot;)
   last  =&gt; (&quot;Van&quot;, &quot;de&quot;, &quot;Graaff&quot;)
</pre>
<p>which is probably right. (This particular Van de Graaff was an American, so he probably belongs under <i>V</i> -- which is where my (British) dictionary puts him. Other Van de Graaff's mileages may vary.)</p>
<p>Finally, many names include a suffix: &quot;Jr.&quot;, &quot;III&quot;, &quot;fils&quot;, and so forth. These are handled, but with some limitations. If there's a comma before the suffix (the usual U.S. convention for &quot;Jr.&quot;), then the name should be in <i>last, jr, first</i> form, e.g. &quot;Doe, Jr., John&quot; comes out (correctly) as</p>

<pre>   first =&gt; (&quot;John&quot;)
   last  =&gt; (&quot;Doe&quot;)
   jr    =&gt; (&quot;Jr.&quot;)
</pre>
<p>but &quot;John Doe, Jr.&quot; is ambiguous and is parsed as</p>

<pre>   first =&gt; (&quot;Jr.&quot;)
   last  =&gt; (&quot;John&quot;, &quot;Doe&quot;)
</pre>
<p>(so don't do it that way). If there's no comma before the suffix -- the usual for Roman numerals, and occasionally seen with &quot;Jr.&quot; -- then you're stuck and have to make the suffix part of the last name. Thus, &quot;Gates III, William H.&quot; comes out</p>

<pre>   first =&gt; (&quot;William&quot;, &quot;H.&quot;)
   last  =&gt; (&quot;Gates&quot;, &quot;III&quot;)
</pre>
<p>but &quot;William H. Gates III&quot; is ambiguous, and becomes</p>

<pre>   first =&gt; (&quot;William&quot;, &quot;H.&quot;, &quot;Gates&quot;)
   last  =&gt; (&quot;III&quot;)
</pre>
<p>-- not what you want. Again, the curly-brace trick comes in handy, so &quot;William H. {Gates III}&quot; splits into</p>

<pre>   first =&gt; (&quot;William&quot;, &quot;H.&quot;)
   last  =&gt; (&quot;{Gates III}&quot;)
</pre>
<p>There is no way to make a comma-less suffix the &quot;jr&quot; part. (This is an unfortunate consequence of slavishly imitating BibTeX 0.99.)</p>
<p>Finally, names that aren't really names of people but rather are organization or company names should be forced into a single token by wrapping them in curly braces. For example, &quot;Foo, Bar and Sons&quot; should be written &quot;{Foo, Bar and Sons}&quot;, which will split as</p>

<pre>   last  =&gt; (&quot;{Foo, Bar and Sons}&quot;)
</pre>
<p>Of course, if this is one name in a BibTeX &quot;authors&quot; or &quot;editors&quot; list, this name has to be wrapped in braces anyways (because of the &quot; and &quot;), but that's another story.</p> <h2>FORMATTING NAMES</h2>
<p>Putting a split-up name back together again in a flexible, customizable way is the job of another module: see Text::BibTeX::NameFormat.</p> <h2>METHODS</h2>
<dl> 
<dt>new([ [OPTS,] NAME [, FILENAME, LINE, NAME_NUM]])</dt> 
<dd>Creates a new &quot;Text::BibTeX::Name&quot; object. If NAME is supplied, it must be a string containing a single name, and it will be be passed to the &quot;split&quot; method for further processing. FILENAME, LINE, and NAME_NUM, if present, are all also passed to &quot;split&quot; to allow better error messages. <p>If the first argument is a hash reference, it is used to define configuration values. At the moment the available values are:</p> </dd>
</dl> <dl> 
<dt>BINMODE</dt> 
<dd>Set the way Text::BibTeX deals with strings. By default it manages strings as bytes. You can set BINMODE to 'utf-8' to get NFC normalized UTF-8 strings and you can customise the normalization with the NORMALIZATION option.  <pre>   Text::BibTeX::Name-&gt;new(
      { binmode =&gt; 'utf-8', normalization =&gt; 'NFD' },
      &quot;Alberto Simões&quot;});
    </pre> </dd>
</dl> 
<dl> 
<dt>split (NAME [, FILENAME, LINE, NAME_NUM])</dt> 
<dd>Splits NAME (a string containing a single name) into tokens and subsequently into the four parts of a BibTeX-style name (first, von, last, and jr). (Each part is a list of tokens, and tokens are separated by whitespace or commas at brace-depth zero. See above for full details on how a name is split into its component parts.) <p>The token-lists that make up each part of the name are then stored in the &quot;Text::BibTeX::Name&quot; object for later retrieval or formatting with the &quot;part&quot; and &quot;format&quot; methods.</p> </dd> 
<dt>part (PARTNAME)</dt> 
<dd>Returns the list of tokens in part PARTNAME of a name previously split with &quot;split&quot;. For example, suppose a &quot;Text::BibTeX::Name&quot; object is created and initialized like this:  <pre>   $name = Text::BibTeX::Name-&gt;new();
   $name-&gt;split ('Charles Louis Xavier Joseph de la Vall{\'e}e Poussin');
    </pre> <p>Then this code:</p>  <pre>   $name-&gt;part ('von');
    </pre> <p>would return the list &quot;('de','la')&quot;.</p> </dd> 
<dt>format (FORMAT)</dt> 
<dd>Formats a name according to the specifications encoded in FORMAT, which should be a &quot;Text::BibTeX::NameFormat&quot; (or descendant) object. (In short, it must supply a method &quot;apply&quot; which takes a &quot;Text::BibTeX::NameFormat&quot; object as its only argument.) Returns the formatted name as a string. <p>See Text::BibTeX::NameFormat for full details on formatting names.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::BibTeX::Entry, Text::BibTeX::NameFormat, bt_split_names.</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
