---
title: "Sort::Key(3)"
name: "sort-key"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key/"
description: "Sort::Key – the fastest way to sort anything in Perl"
---

<p>Sort::Key – the fastest way to sort anything in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sort::Key qw(keysort nkeysort ikeysort);
  @by_name = keysort { "$_-&gt;{surname} $_-&gt;{name}" } @people;
  # sorting by a numeric key:
  @by_age = nkeysort { $_-&gt;{age} } @people;
  # sorting by a numeric integer key:
  @by_sons = ikeysort { $_-&gt;{sons} } @people;</code></pre><h2>DESCRIPTION</h2>
<p>Sort::Key provides a set of functions to sort lists of values by some calculated key value.</p>
<p>It is faster (usually <b>much faster</b>) and uses less memory than other alternatives implemented around perl sort function (ST, GRT, etc.).</p>
<p>Multi-key sorting functionality is also provided via the companion modules Sort::Key::Multi, Sort::Key::Maker and Sort::Key::Register.</p> <h3>FUNCTIONS</h3>
<p>This module provides a large number of sorting subroutines but they are all variations off the &quot;keysort&quot; one:</p>

<pre>  @sorted = keysort { CALC_KEY($_) } @data
</pre>
<p>that is conceptually equivalent to</p>

<pre>  @sorted = sort { CALC_KEY($a) cmp CALC_KEY($b) } @data
</pre>
<p>and where CALC_KEY($_) can be any expression to extract the key value from $_ (not only a subroutine call).</p>
<p>For instance, some variations are &quot;nkeysort&quot; that performs a numeric comparison, &quot;rkeysort&quot; that orders the data in descending order, &quot;ikeysort&quot; and &quot;ukeysort&quot; that are optimized versions of &quot;nkeysort&quot; that can be used when the keys are integers or unsigned integers respectively, etc.</p>
<p>Also, inplace versions of the sorters are provided. For instance</p>

<pre>  keysort_inplace { CALC_KEY($_) } @data
</pre>
<p>that is equivalent to</p>

<pre>  @data = keysort { CALC_KEY($_) } @data
</pre>
<p>but being (a bit) faster and using less memory.</p>
<p>The full list of subroutines that can be imported from this module follows:</p>
<dl> 
<dt>keysort { CALC_KEY } @array</dt> 
<dd>returns the elements on @array sorted by the key calculated applying &quot;{ CALC_KEY }&quot; to them. <p>Inside &quot;{ CALC_KEY }&quot;, the object is available as $_.</p> <p>For example:</p>  <pre>  @a=({name=&gt;john, surname=&gt;smith}, {name=&gt;paul, surname=&gt;belvedere});
  @by_name=keysort {$_-&gt;{name}} @a;
    </pre> <p>This function honours the &quot;use locale&quot; pragma.</p> </dd> 
<dt>nkeysort { CALC_KEY } @array</dt> 
<dd>similar to &quot;keysort&quot; but compares the keys numerically instead of as strings. <p>This function honours the &quot;use integer&quot; pragma, i.e.:</p>  <pre>  use integer;
  my @s=(2.4, 2.0, 1.6, 1.2, 0.8);
  my @ns = nkeysort { $_ } @s;
  print &quot;@ns\n&quot;
    </pre> <p>prints</p>  <pre>  0.8 1.6 1.2 2.4 2
    </pre> </dd> 
<dt>rnkeysort { CALC_KEY } @array</dt> 
<dd>works as &quot;nkeysort&quot;, comparing keys in reverse (or descending) numerical order.</dd> 
<dt>ikeysort { CALC_KEY } @array</dt> 
<dd>works as &quot;keysort&quot; but compares the keys as integers (32 bits or more, no checking is performed for overflows).</dd> 
<dt>rikeysort { CALC_KEY } @array</dt> 
<dd>works as &quot;ikeysort&quot;, but in reverse (or descending) order.</dd> 
<dt>ukeysort { CALC_KEY } @array</dt> 
<dd>works as &quot;keysort&quot; but compares the keys as unsigned integers (32 bits or more). <p>For instance, it can be used to efficiently sort IP4 addresses:</p>  <pre>  my @data = qw(1.2.3.4 4.3.2.1 11.1.111.1 222.12.1.34
                0.0.0.0 255.255.255.0) 127.0.0.1);
  my @sorted = ukeysort {
                   my @a = split /\./;
                   (((($a[0] &lt;&lt; 8) + $a[1] &lt;&lt; 8) + $a[2] &lt;&lt; 8) + $a[3])
               } @data;
    </pre> </dd> 
<dt>rukeysort { CALC_KEY } @array</dt> 
<dd>works as &quot;ukeysort&quot;, but in reverse (or descending) order.</dd> 
<dt>keysort_inplace { CALC_KEY } @array</dt> 
 
<dt>nkeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>ikeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>ukeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>rkeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>rnkeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>rikeysort_inplace { CALC_KEY } @array</dt> 
 
<dt>rukeysort_inplace { CALC_KEY } @array</dt> 
<dd>work as the corresponding &quot;keysort&quot; functions but sorting the array inplace.</dd> 
<dt>rsort @array</dt> 
 
<dt>nsort @array</dt> 
 
<dt>rnsort @array</dt> 
 
<dt>isort @array</dt> 
 
<dt>risort @array</dt> 
 
<dt>usort @array</dt> 
 
<dt>rusort @array</dt> 
 
<dt>rsort_inplace @array</dt> 
 
<dt>nsort_inplace @array</dt> 
 
<dt>rnsort_inplace @array</dt> 
 
<dt>isort_inplace @array</dt> 
 
<dt>risort_inplace @array</dt> 
 
<dt>usort_inplace @array</dt> 
 
<dt>rusort_inplace @array</dt> 
<dd>are simplified versions of its &quot;keysort&quot; cousins. They use the own values as the sorting keys. <p>For instance those constructions are equivalent:</p>  <pre>  @sorted = nsort @foo;
  @sorted = nkeysort { $_ } @foo;
  @sorted = sort { $a &lt;=&gt; $b } @foo;
    </pre> </dd> 
<dt>multikeysorter(@types)</dt> 
 
<dt>multikeysorter_inplace(@types)</dt> 
 
<dt>multikeysorter(\&amp;genkeys, @types)</dt> 
 
<dt>multikeysorter_inplace(\&amp;genkeys, @types)</dt> 
<dd>are the low level interface to the multi-key sorting functionality (normally, you should use Sort::Key::Maker and Sort::Key::Register or Sort::Key::Multi instead). <p>They get a list of keys descriptions and return a reference to a multi-key sorting subroutine.</p> <p>Types accepted by default are:</p>  <pre>  string, str, locale, loc, integer, int,
  unsigned_integer, uint, number, num
    </pre> <p>and support for additional types can be added via the register_type subroutine available from Sort::Key::Types or the more friendly interface available from Sort::Key::Register.</p> <p>Types can be preceded by a minus sign to indicate descending order.</p> <p>If the first argument is a reference to a subroutine it is used as the multi-key extraction function. If not, the generated sorters expect one as their first argument.</p> <p>Example:</p>  <pre>  my $sorter1 = multikeysorter(sub {length $_, $_}, qw(int str));
  my @sorted1 = &amp;$sorter1(qw(foo fo o of oof));
  my $sorter2 = multikeysorter(qw(int str));
  my @sorted2 = &amp;$sorter2(sub {length $_, $_}, qw(foo fo o of oof));
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>perl sort function, integer, locale.</p>
<p>Companion modules Sort::Key::Multi, Sort::Key::Register, Sort::Key::Maker and Sort::Key::Natural.</p>
<p>Sort::Key::IPv4, Sort::Key::DateTime and Sort::Key::OID modules add support for additional datatypes to Sort::Key.</p>
<p>Sort::Key::External allows one to sort huge lists that do not fit in the available memory.</p>
<p>Other interesting Perl sorting modules are Sort::Maker, Sort::Naturally and Sort::External.</p> <h2>SUPPORT</h2>
<p>To report bugs, send me and email or use the CPAN bug tracking system at &lt;http://rt.cpan.org&gt;.</p> <h3>Commercial support</h3>
<p>Commercial support, professional services and custom software development around this module are available through my current company. Drop me an email with a rough description of your requirements and we will get back to you ASAP.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007, 2012, 2014 by Salvador Fandiño, &lt;sfandino@yahoo.com&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
