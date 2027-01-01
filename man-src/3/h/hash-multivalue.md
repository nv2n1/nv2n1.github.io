---
title: "Hash::MultiValue(3)"
name: "hash-multivalue"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-multivalue/"
description: "Hash::MultiValue – Store multiple values per key"
---

<p>Hash::MultiValue – Store multiple values per key</p> <h2>SYNOPSIS</h2>
<pre><code>  use Hash::MultiValue;
  my $hash = Hash::MultiValue-&gt;new(
      foo =&gt; 'a',
      foo =&gt; 'b',
      bar =&gt; 'baz',
  );
  # $hash is an object, but can be used as a hashref and DWIMs!
  my $foo = $hash-&gt;{foo};         # 'b' (the last entry)
  my $foo = $hash-&gt;get('foo');    # 'b' (always, regardless of context)
  my @foo = $hash-&gt;get_all('foo'); # ('a', 'b')
  keys %$hash; # ('foo', 'bar')    not guaranteed to be ordered
  $hash-&gt;keys; # ('foo', 'foo', 'bar') guaranteed to be ordered</code></pre><h2>DESCRIPTION</h2>
<p>Hash::MultiValue is an object (and a plain hash reference) that may contain multiple values per key, inspired by MultiDict of WebOb.</p> <h2>RATIONALE</h2>
<p>In a typical web application, the request parameters (a.k.a CGI parameters) can be single value or multi values. Using CGI.pm style &quot;param&quot; is one way to deal with this problem (and it is good, as long as you're aware of its list context gotcha), but there's another approach to convert parameters into a hash reference, like Catalyst's &quot;$c-&gt;req-&gt;parameters&quot; does, and it <b>sucks</b>.</p>
<p>Why? Because the value could be just a scalar if there is one value and an array ref if there are multiple, depending on <i>user input</i> rather than <i>how you code it</i>. So your code should always be like this to be defensive:</p>

<pre>  my $p = $c-&gt;req-&gt;parameters;
  my @maybe_multi = ref $p-&gt;{m} eq 'ARRAY' ? @{$p-&gt;{m}} : ($p-&gt;{m});
  my $must_single = ref $p-&gt;{m} eq 'ARRAY' ? $p-&gt;{m}-&gt;[0] : $p-&gt;{m};
</pre>
<p>Otherwise you'll get a random runtime exception of <i>Can't use string</i> <i>as an ARRAY ref</i> or get stringified array <i>ARRAY(0xXXXXXXXXX)</i> as a string, <i>depending on user input</i> and that is miserable and insecure.</p>
<p>This module provides a solution to this by making it behave like a single value hash reference, but also has an API to get multiple values on demand, explicitly.</p> <h2>HOW THIS WORKS</h2>
<p>The object returned by &quot;new&quot; is a blessed hash reference that contains the last entry of the same key if there are multiple values, but it also keeps the original pair state in the object tracker (a.k.a inside out objects) and allows you to access the original pairs and multiple values via the method calls, such as &quot;get_all&quot; or &quot;flatten&quot;.</p>
<p>This module does not use &quot;tie&quot; or overload and is quite fast.</p>
<p>Yes, there is Tie::Hash::MultiValue and this module tries to solve exactly the same problem, but using a different implementation.</p> <h2>UPDATING CONTENTS</h2>
<p>When you update the content of the hash, <b>DO NOT UPDATE</b> using the hash reference interface: this won't write through to the tracking object.</p>

<pre>  my $hash = Hash::MultiValue-&gt;new(...);
  # WRONG
  $hash-&gt;{foo} = 'bar';
  delete $hash-&gt;{foo};
  # Correct
  $hash-&gt;add(foo =&gt; 'bar');
  $hash-&gt;remove('foo');
</pre>
<p>See below for the list of updating methods.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $hash = Hash::MultiValue-&gt;new(@pairs);
    </pre> <p>Creates a new object that can be treated as a plain hash reference as well.</p> </dd> 
<dt>get</dt> 
<dd> <pre>  $value = $hash-&gt;get($key);
  $value = $hash-&gt;{$key};
    </pre> <p>Returns a single value for the given $key. If there are multiple values, the last one (not first one) is returned. See below for why.</p> <p>Note that this <b>always</b> returns the single element as a scalar, regardless of its context, unlike CGI.pm's &quot;param&quot; method etc.</p> </dd> 
<dt>get_one</dt> 
<dd> <pre>  $value = $hash-&gt;get_one($key);
    </pre> <p>Returns a single value for the given $key. This method <b>croaks</b> if there is no value or multiple values associated with the key, so you should wrap it with eval or modules like Try::Tiny.</p> </dd> 
<dt>get_all</dt> 
<dd> <pre>  @values = $hash-&gt;get_all($key);
    </pre> <p>Returns a list of values for the given $key. This method <b>always</b> returns a list regardless of its context. If there is no value attached, the result will be an empty list.</p> </dd> 
<dt>keys</dt> 
<dd> <pre>  @keys = $hash-&gt;keys;
    </pre> <p>Returns a list of all keys, including duplicates (see the example in the &quot;SYNOPSIS&quot;).</p> <p>If you want only unique keys, use &quot;keys %$hash&quot;, as normal.</p> </dd> 
<dt>values</dt> 
<dd> <pre>  @values = $hash-&gt;values;
    </pre> <p>Returns a list of all values, in the same order as &quot;$hash-&gt;keys&quot;.</p> </dd> 
<dt>set</dt> 
<dd> <pre>  $hash-&gt;set($key [, $value ... ]);
    </pre> <p>Changes the stored value(s) of the given $key. This removes or adds pairs as necessary to store the new list but otherwise preserves order of existing pairs. &quot;$hash-&gt;{$key}&quot; is updated to point to the last value.</p> </dd> 
<dt>add</dt> 
<dd> <pre>  $hash-&gt;add($key, $value [, $value ... ]);
    </pre> <p>Appends a new value to the given $key. This updates the value of &quot;$hash-&gt;{$key}&quot; as well so it always points to the last value.</p> </dd> 
<dt>remove</dt> 
<dd> <pre>  $hash-&gt;remove($key);
    </pre> <p>Removes a key and associated values for the given $key.</p> </dd> 
<dt>clear</dt> 
<dd> <pre>  $hash-&gt;clear;
    </pre> <p>Clears the hash to be an empty hash reference.</p> </dd> 
<dt>flatten</dt> 
<dd> <pre>  @pairs = $hash-&gt;flatten;
    </pre> <p>Gets pairs of keys and values. This should be exactly the same pairs which are given to &quot;new&quot; method unless you updated the data.</p> </dd> 
<dt>each</dt> 
<dd> <pre>  $hash-&gt;each($code);
  # e.g.
  $hash-&gt;each(sub { print &quot;$_[0] = $_[1]\n&quot; });
    </pre> <p>Calls $code once for each &quot;($key, $value)&quot; pair. This is a more convenient alternative to calling &quot;flatten&quot; and then iterating over it two items at a time.</p> <p>Inside $code, $_ contains the current iteration through the loop, starting at 0. For example:</p>  <pre>  $hash = Hash::MultiValue-&gt;new(a =&gt; 1, b =&gt; 2, c =&gt; 3, a =&gt; 4);
  $hash-&gt;each(sub { print &quot;$_: $_[0] = $_[1]\n&quot; });
  # 0: a = 1
  # 1: b = 2
  # 2: c = 3
  # 3: a = 4
    </pre> <p>Be careful <b>not</b> to change @_ inside your coderef! It will update the tracking object but not the plain hash. In the future, this limitation <i>may</i> be removed.</p> </dd> 
<dt>clone</dt> 
<dd> <pre>  $new = $hash-&gt;clone;
    </pre> <p>Creates a new Hash::MultiValue object that represents the same data, but obviously not sharing the reference. It's identical to:</p>  <pre>  $new = Hash::MultiValue-&gt;new($hash-&gt;flatten);
    </pre> </dd> 
<dt>as_hashref</dt> 
<dd> <pre>  $copy = $hash-&gt;as_hashref;
    </pre> <p>Creates a new plain (unblessed) hash reference where a value is a single scalar. It's identical to:</p>  <pre>  $copy = +{%$hash};
    </pre> </dd> 
<dt>as_hashref_mixed, mixed</dt> 
<dd> <pre>  $mixed = $hash-&gt;as_hashref_mixed;
  $mixed = $hash-&gt;mixed;
    </pre> <p>Creates a new plain (unblessed) hash reference where the value is a single scalar, or an array ref when there are multiple values for a same key. Handy to create a hash reference that is often used in web application frameworks request objects such as Catalyst. Ths method does exactly the opposite of &quot;from_mixed&quot;.</p> </dd> 
<dt>as_hashref_multi, multi</dt> 
<dd> <pre>  $multi = $hash-&gt;as_hashref_multi;
  $multi = $hash-&gt;multi;
    </pre> <p>Creates a new plain (unblessed) hash reference where values are all array references, regardless of there are single or multiple values for a same key.</p> </dd> 
<dt>from_mixed</dt> 
<dd> <pre>  $hash = Hash::MultiValue-&gt;from_mixed({
      foo =&gt; [ 'a', 'b' ],
      bar =&gt; 'c',
  });
    </pre> <p>Creates a new object out of a hash reference where the value is single or an array ref depending on the number of elements. Handy to convert from those request objects used in web frameworks such as Catalyst. This method does exactly the opposite of &quot;as_hashref_mixed&quot;.</p> </dd>
</dl> <h2>WHY LAST NOT FIRST?</h2>
<p>You might wonder why this module uses the <i>last</i> value of the same key instead of <i>first</i>. There's no strong reasoning on this decision since one is as arbitrary as the other, but this is more consistent to what Perl does:</p>

<pre>  sub x {
      return ('a', 'b', 'c');
  }
  my $x = x(); # $x = 'c'
  my %a = ( a =&gt; 1 );
  my %b = ( a =&gt; 2 );
  my %m = (%a, %b); # $m{a} = 2
</pre>
<p>When perl gets a list in a scalar context it gets the last entry. Also if you merge hashes having a same key, the last one wins.</p> <h2>NOTES ON ref</h2>
<p>If you pass this MultiValue hash object to some upstream functions that you can't control and does things like:</p>

<pre>  if (ref $args eq 'HASH') {
      ...
  }
</pre>
<p>because this is a blessed hash reference it doesn't match and would fail. To avoid that you should call &quot;as_hashref&quot; to get a <i>finalized</i> (= non-blessed) hash reference.</p>
<p>You can also use UNIVERSAL::ref to make it work magically:</p>

<pre>  use UNIVERSAL::ref;    # before loading Hash::MultiValue
  use Hash::MultiValue;
</pre>
<p>and then all &quot;ref&quot; calls to Hash::MultiValue objects will return <i>HASH</i>.</p> <h2>THREAD SAFETY</h2>
<p>Prior to version 0.09, this module wasn't safe in a threaded environment, including win32 <b>fork()</b> emulation. Versions newer than 0.09 is considered thread safe.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Aristotle Pagaltzis</p>
<p>Hans Dieter Pearcey</p>
<p>Thanks to Michael Peters for the suggestion to use inside-out objects instead of tie.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://pythonpaste.org/webob/#multidict&gt;</li> <li>Tie::Hash::MultiValue</li>
</ul>
