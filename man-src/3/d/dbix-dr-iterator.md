---
title: "DBIx::DR::Iterator(3)"
name: "dbix-dr-iterator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dr-iterator/"
description: "DBIx::DR::Iterator – iterator for DBIx::DR."
---

<p>DBIx::DR::Iterator – iterator for DBIx::DR.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $it = DBIx::DR::Iterator-&gt;new($arrayref);
    printf "Rows count: %d\n", $it-&gt;count;
    while(my $row == $it-&gt;next) {
        print "Row: %s\n", $row-&gt;field;
    }
    my $row = $it-&gt;get(15); # element 15
    my $it = DBIx::DR::Iterator-&gt;new($hashref);
    printf "Rows count: %d\n", $it-&gt;count;
    while(my $row == $it-&gt;next) {
        print "Row: %s\n", $row-&gt;field;
    }
    my $row = $it-&gt;get('abc'); # element with key name eq 'abc'</code></pre><h2>DESCRIPTION</h2>
<p>The package constructs iterator from HASHREF or ARRAYREF value.</p> <h2>Methods</h2> <h3>new</h3>
<p>Constructor.</p>

<pre>    my $i = DBIx::DR::Iterator-&gt;new($arrayset [, OPTIONS ]);
</pre>
<p>Where <b>OPTIONS</b> are:</p>
<dl> 
<dt>-item =&gt; 'decamelized_obj_define';</dt> 
<dd>It will bless (or construct) row into specified class. See below. <p>By default it constructs DBIx::DR::Iterator::Item objects.</p> </dd> 
<dt>-noitem_iter =&gt; TRUE|FALSE</dt> 
<dd>Don't pass iterator to item constructor.</dd> 
<dt>-keep_blessed =&gt; TRUE|FALSE</dt> 
<dd>Force store blessed item into iterator. Default value is &quot;true&quot;.</dd>
</dl> <h3>count</h3>
<p>Returns count of elements.</p> <h3>is_changed</h3>
<p>Returns (or set) flag that one of contained elements was changed.</p> <h3>exists(name|number)</h3>
<p>Returns <b>true</b> if element '<b>name|number</b>' is exists.</p> <h3>get(name|number)</h3>
<p>Returns element by '<b>name|number</b>'. It will throw exception if element isn't exists.</p> <h3>next</h3>
<p>Returns next element or <b>undef</b>.</p> <h3>reset</h3>
<p>Resets internal iterator (that is used by next).</p> <h3>all</h3>
<p>Returns all elements (as an array).</p>
<p>If You notice an argument it will extract specified fields:</p>

<pre>    my @ids = $it-&gt;all('id');
</pre>
<p>The same as:</p>

<pre>    my @ids = map { $_-&gt;id } $it-&gt;all;
</pre> <h3>grep</h3>
<p>Constructs new iterator that is subset of parent iterator.</p>

<pre>    my $busy = $list-&gt;grep(sub { $_[0]-&gt;busy ? 1 : 0 });
</pre> <h3>push</h3>
<p>Pushes one element into iterator.</p>
<p>If You use HASH-iterator You have to note key name.</p>
<p><i>Example</i></p>

<pre>    $hiter-&gt;push(abc =&gt; { id =&gt; 1 });
    $hiter-&gt;push(abc =&gt; $oiter-&gt;get('abc'));
    $aiter-&gt;push({ id =&gt; 1 });
</pre> <h2>DBIx::DR::Iterator::Item</h2>
<p>One row. It has methods names coincident with field names. Also it has a few additional methods:</p> <h3>new</h3>
<p>Constructor. Receives two arguments: <b>HASHREF</b> and link to iterator.</p>

<pre>    my $row = DBIx::DR::Iterator::Item-&gt;new({ id =&gt; 1 });
    $row = DBIx::DR::Iterator::Item-&gt;new({ id =&gt; 1 }, $iterator); }
</pre> <h3>iterator</h3>
<p>Returns (or set) iterator object. The link is created by constructor. This is a weaken link.</p> <h3>is_changed</h3>
<p>Returns (or set) flag if the row has been changed. If You change any of row's fields the flag will be set. Also iterator's flag will be set.</p> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2011 Dmitry E. Oboukhov &lt;unera@debian.org&gt;
 Copyright (C) 2011 Roman V. Nikolaev &lt;rshadow@rambler.ru&gt;
 This program is free software, you can redistribute it and/or
 modify it under the terms of the Artistic License.
</pre>
