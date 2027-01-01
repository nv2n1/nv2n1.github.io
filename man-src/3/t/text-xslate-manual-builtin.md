---
title: "Text::Xslate::Manual::Builtin(3)"
name: "text-xslate-manual-builtin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-manual-builtin/"
description: "Text::Xslate::Manual::Builtin – Builtin methods and filters/functions in Xslate"
---

<p>Text::Xslate::Manual::Builtin – Builtin methods and filters/functions in Xslate</p> <h2>DESCRIPTION</h2>
<p>This document describes builtin methods and filters/functions in Xslate.</p>
<p>Note that the xslate engine is not aware of <b>context</b>, so all the methods and filters/functions return a single value, even when the equivalent of Perl's returns a list of values.</p>
<p>Note that optional functions are defined in Text::Xslate::Bridge::Star.</p> <h2>METHODS</h2>
<p>The xslate engine supports auto-boxing, so you can call methods for primitive (non-object) values. The following are builtin methods.</p> <h3>For nil</h3>
<p>&quot;nil&quot; has its specific namespace as &quot;nil&quot;, although no builtin methods are provided.</p> <h3>For SCALARs</h3>
<p>The namespace of SCALARs is &quot;scalar&quot;, although no builtin methods are provided.</p> <h3>For ARRAY references</h3>
<p>The namespace of ARRAY references is &quot;array&quot;.</p>
<p><i>&quot;$arrayref.first()&quot;</i><i></i></p>
<p>Returns the first element of <i>$arrayref</i><i></i>.</p>
<p><i>&quot;$arrayref.last()&quot;</i><i></i></p>
<p>Returns the last element of <i>$arrayref</i><i></i>.</p>
<p><i>&quot;$arrayref.size()&quot;</i><i></i></p>
<p>Returns the number of elements in <i>$arrayref</i><i></i>.</p>
<p><i>&quot;$arrayref.join($separator)&quot;</i><i></i></p>
<p>Joins the elements of <i>$arrayref</i><i></i> into a single string separated by <i></i><i>$separator</i><i></i>.</p>
<p><i>&quot;$arrayref.reverse()&quot;</i><i></i></p>
<p>Returns an ARRAY reference consisting of the elements of <i>$arrayref</i><i></i> in the opposite order.</p>
<p><i>&quot;$arrayref.sort(?$callback)&quot;</i><i></i></p>
<p>Sorts <i>$arrayref</i><i></i> and returns a new ARRAY reference. The optional <i></i><i>$callback</i><i></i> is the same as Perl's.</p>
<p>Examples:</p>

<pre>    : my $arrayref = [2, 1, 10];
    : # alphabetic sort (default)
    : $arrayref.sort().join(&quot; &quot;); # 1 10 2
    : # explicitly alphabetic
    : $arrayref.sort(-&gt; $a, $b { $a cmp $b }).join(&quot; &quot;); # 1 10 2
    : # numeric sort
    : $arrayref.sort(-&gt; $a, $b { $a &lt;=&gt; $b }).join(&quot; &quot;); # 1 2 10
</pre>
<p>See also &quot;sort&quot; in perlfunc.</p>
<p><i>&quot;$arrayref.map($callback)&quot;</i><i></i></p>
<p>Evaluates <i>$callback</i><i></i> for each element of <i></i><i>$arrayref</i><i></i> and returns a new ARRAY reference composed of the result of each such evaluation.</p>
<p>Examples:</p>

<pre>    : my $arrayref = [1, 2, 4, 8, 16];
    : # double
    : $arrayref.map(-&gt; $a { $a * 2 }).join(','); # 2,4,8,16,32
    : # sequence
    : my $hashref = {a =&gt; 1, b =&gt; 2, c =&gt; 3, d =&gt; 4};
    : ['b', 'd', 'a'].map(-&gt; $a {$hashref[$a]}).join(','); # 2,4,1
</pre>
<p>See also &quot;map&quot; in perlfunc</p>
<p><i>&quot;$arrayref.reduce($callback)&quot;</i><i></i></p>
<p>Reduces <i>$arrayref</i><i></i> by calling <i></i><i>$callback</i><i></i> multiple times. If <i></i><i>$arrayref</i><i></i> is empty, this method returns &quot;nil&quot;.</p>
<p>Examples:</p>

<pre>    : my $arrayref = [10, 20, 30];
    : # sum
    : $arrayref.reduce(-&gt; $a, $b { $a + $b }); # 60
    : # concat
    : $arrayref.reduce(-&gt; $a, $b { $a ~ $b }); # 102030
    : # min
    : $arrayref.reduce(-&gt; $a, $b { $a min $b }); # 10
    : # max
    : $arrayref.reduce(-&gt; $a, $b { $a max $b }); # 30
</pre>
<p>See also &quot;reduce&quot; in List::Util.</p>
<p><i>&quot;$arrayref.merge($v)&quot;</i><i></i></p>
<p>Returns a new ARRAY reference consisting of <i>$arrayref</i><i></i> and <i></i><i>$v</i><i></i>.</p>
<p><i>$v</i><i></i> may be an ARRAY reference or a scalar value.</p> <h3>For HASH references</h3>
<p>The namespace of HASH references is &quot;hash&quot;.</p>
<p><i>&quot;$hashref.size()&quot;</i><i></i></p>
<p>Returns the number of entries of <i>$hashref</i><i></i>.</p>

<pre>    : my $hashref = {a =&gt; 1, b =&gt; 2, c =&gt; 3, d =&gt; 4};
    : $hashref.size(); # 4
</pre>
<p><i>&quot;$hashref.keys()&quot;</i><i></i></p>
<p>Returns an ARRAY reference consisting of the keys of <i>$hashref</i><i></i>, which are sorted by the keys.</p>

<pre>    : my $hashref = {a =&gt; 1, b =&gt; 2, c =&gt; 3, d =&gt; 4};
    : $hashref.keys().join(' '); # a b c d
</pre>
<p><i>&quot;$hashref.values()&quot;</i><i></i></p>
<p>Returns an ARRAY reference consisting of the values of <i>$hashref</i><i></i>, which are sorted by the keys.</p>

<pre>    : my $hashref = {a =&gt; 1, b =&gt; 2, c =&gt; 3, d =&gt; 4};
    : $hashref.values().join(' '); # 1 2 3 4
</pre>
<p><i>&quot;$hashref.kv()&quot;</i><i></i></p>
<p>Returns an ARRAY reference consisting of the key-value pairs of <i>$hashref</i><i></i>, which are sorted by the keys. Each pair is an object that has the &quot;keys&quot; and &quot;value&quot; attributes.</p>
<p>For example:</p>

<pre>    : for $hashref.kv() -&gt; $pair {
        &lt;: $pair.key :&gt;=&lt;: $pair.value :&gt;
    : }
</pre>
<p>Output:</p>

<pre>    a=1
    b=2
    c=3
    d=4
</pre>
<p><i>&quot;$hashref.merge($v)&quot;</i><i></i></p>
<p>Returns a new HASH reference consisting of <i>$hashref</i><i></i> and <i></i><i>$v</i><i></i>.</p>

<pre>    : my $hashref = {a =&gt; 1, b =&gt; 2, c =&gt; 3, d =&gt; 4};
    : my $new = $hashref.merge({a =&gt; 0, e =&gt; 5});
    : # {a =&gt; 0, b =&gt; 2, c =&gt; 3, d =&gt; 4, e =&gt; 5}
</pre>
<p><i>$v</i><i></i> must be a HASH reference.</p> <h2>LOOP VARIABLES</h2>
<p>You can use special loop variables in &quot;for&quot; loops, although its forms vary in template syntaxes, i.e. &quot;$~item&quot; in Kolon and &quot;loop&quot; in TTerse. In this list, the name of the loop variable is represented as &quot;$~item&quot;.</p>
<p>See also &quot;Loops&quot; in Text::Xslate::Syntax::Kolon and &quot;Loops&quot; in Text::Xslate::Syntax::TTerse.</p> <h3>&quot;$~item / $~item.index&quot;</h3>
<p>The current iterating index in the loop, which starts <b>0</b>.</p> <h3>&quot;$~item.count&quot;</h3>
<p>The current iterating count in the loop, which starts <b>1</b>. i.e. the same as &quot;$~item + 1&quot;.</p> <h3>&quot;$~item.cycle(...)&quot;</h3>
<p>Selects a value in the arguments in cycle.</p>
<p>For example:</p>

<pre>    : for $arrayref -&gt; $item {
        &lt;: $~item.cycle('odd', 'even') :&gt;
    : }
</pre>
<p>It will print &quot;odd even odd even ...&quot;.</p> <h3>&quot;$~item.is_first&quot;</h3>
<p>True if the loop block is the first, false otherwise.</p>
<p>This is aliased to &quot;first&quot; in TTerse for compatibility with TT2.</p> <h3>&quot;$~item.is_last&quot;</h3>
<p>True if the loop block is the last, false otherwise.</p>
<p>This is aliased to &quot;last&quot; in TTerse for compatibility with TT2.</p> <h3>&quot;$~item.peek_next&quot;</h3>
<p>The next item of the looping array. &quot;nil&quot; if &quot;is_last&quot;. i.e. the same as &quot;$~item.is_last ? nil : $~item.body[$~item+1]&quot;.</p> <h3>&quot;$~item.peek_prev&quot;</h3>
<p>The previous item of the looping array. &quot;nil&quot; if &quot;is_first&quot;. i.e. the same as &quot;$~item.is_first ? nil : $~item.body[$~item-1]&quot;.</p> <h3>&quot;$~item.body&quot;</h3>
<p>The reference of the looping array.</p> <h3>&quot;$~item.size&quot;</h3>
<p>The size of the looping array. i.e. scalar(@{$arrayref}) in Perl.</p> <h3>&quot;$~item.max_index&quot;</h3>
<p>The maximum index of the looping array. i.e. $#{$arrayref} in Perl.</p> <h2>FILTERS/FUNCTIONS</h2>
<p>The xslate engine supports filter syntax as well as function call. The following is the builtin functions, which can be invoked as filter syntax.</p>
<p>For example, the following two statements are the same:</p>

<pre>    &lt;: $value | foo :&gt;
    &lt;: foo($value) :&gt;
</pre>
<p>Note that some builtin functions, such as &quot;defined&quot;, are not a real function which you cannot use as a filter.</p> <h3>mark_raw($str)</h3>
<p>Mark <i>$str</i><i></i> as a raw string to avoid auto HTML escaping. You'd better avoid to use this function. Instead, you should use the mark_raw() subroutine in programs, which you can import from &quot;Text::Xslate::Util&quot;.</p>
<p>&quot;raw&quot; is an alias to &quot;mark_raw&quot;.</p> <h3>unmark_raw($str)</h3>
<p>Remove the raw mark from <i>$str</i><i></i>. If <i></i><i>$str</i><i></i> is not a raw string, this function returns <i></i><i>$str</i><i></i> as is.</p> <h3>html_escape($str)</h3>
<p>Escapes html meta characters in <i>$str</i><i></i>. If <i></i><i>$str</i><i></i> is a raw string, this function returns <i></i><i>$str</i><i></i> as is.</p>
<p>The html meta characters are &quot;/[&lt;&gt;&quot;'&amp;]/&quot;.</p>
<p>&quot;html&quot; is an alias to &quot;html_escape&quot;.</p> <h3>uri_escape($str)</h3>
<p>Escapes unsafe URI characters in <i>$str</i><i></i> which gets encoded to UTF-8.</p>
<p>The unsafe URI characters are characters not included in the &quot;unreserved&quot; character class defined by RFC 3986, i.e. &quot;/[^A-Za-z0-9\-\._~]/&quot;.</p>
<p>&quot;uri&quot; is an alias to &quot;uri_escape&quot;.</p> <h3>is_array_ref(($value)</h3>
<p>Returns true if <i>$value</i><i></i> is an ARRAY reference.</p> <h3>is_hash_ref(($value)</h3>
<p>Returns true if <i>$value</i><i></i> is a HASH reference.</p> <h3>dump($value)</h3>
<p>Inspects <i>$value</i><i></i> with &quot;Data::Dumper&quot;.</p>
<p>This function is provided for testing and debugging.</p> <h3>defined($value)</h3>
<p>Returns true if <i>$value</i><i></i> is defined. This is not a real function, but an unary operator, so you can omit the parens like &quot;defined $value&quot;.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Manual</p>
<p>Text::Xslate::Bridge::Star</p>
