---
title: "Specio::Library::Structured(3)"
name: "specio-library-structured"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-library-structured/"
description: "Specio::Library::Structured – Structured types for Specio (Dict, Map, Tuple)"
---

<p>Specio::Library::Structured – Structured types for Specio (Dict, Map, Tuple)</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    use Specio::Library::Builtins;
    use Specio::Library::String;
    use Specio::Library::Structured;
    my $map = t(
        'Map',
        of =&gt; {
            key   =&gt; t('NonEmptyStr'),
            value =&gt; t('Int'),
        },
    );
    my $tuple = t(
        'Tuple',
        of =&gt; [ t('Str'), t('Num') ],
    );
    my $dict = t(
        'Dict',
        of =&gt; {
            kv =&gt; {
                name =&gt; t('Str'),
                age  =&gt; t('Int'),
            },
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This library provides a set of structured types for Specio, &quot;Dict&quot;, &quot;Map&quot;, and &quot;Tuple&quot;. This library also exports two helper subs used for some types, &quot;optional&quot; and &quot;slurpy&quot;.</p>
<p>All structured types are parameterized by calling &quot;t( 'Type Name', of =&gt; ... )&quot;. The arguments passed after &quot;of&quot; vary for each type.</p> <h3>Dict</h3>
<p>A &quot;Dict&quot; is a hashref with a well-defined set of keys and types for those key.</p>
<p>The argument passed to &quot;of&quot; should be a single hashref. That hashref must contain a &quot;kv&quot; key defining the expected keys and the types for their values. This &quot;kv&quot; value is itself a hashref. If a key/value pair is optional, use &quot;optional&quot; around the <i>type</i> for that key:</p>

<pre>    my $person = t(
        'Dict',
        of =&gt; {
            kv =&gt; {
                first  =&gt; t('NonEmptyStr'),
                middle =&gt; optional( t('NonEmptyStr') ),
                last   =&gt; t('NonEmptyStr'),
            },
        },
    );
</pre>
<p>If a key is optional, then it can be omitted entirely, but if it passed then it's type will be checked, so it cannot just be set to &quot;undef&quot;.</p>
<p>You can also pass a &quot;slurpy&quot; key. If this is passed, then the &quot;Dict&quot; will allow other, unknown keys, as long as they match the specified type:</p>

<pre>    my $person = t(
        'Dict',
        of =&gt; {
            kv =&gt; {
                first  =&gt; t('NonEmptyStr'),
                middle =&gt; optional( t('NonEmptyStr') ),
                last   =&gt; t('NonEmptyStr'),
            },
            slurpy =&gt; t('Int'),
        },
    );
</pre> <h3>Map</h3>
<p>A &quot;Map&quot; is a hashref with specified types for its keys and values, but no well-defined key names.</p>
<p>The argument passed to &quot;of&quot; should be a single hashref with two keys, &quot;key&quot; and &quot;value&quot;. The type for the &quot;key&quot; will typically be some sort of key, but if you're using a tied hash or an object with hash overloading it could conceivably be any sort of value.</p> <h3>Tuple</h3>
<p>A &quot;Tuple&quot; is an arrayref with a fixed set of members in a specific order.</p>
<p>The argument passed to &quot;of&quot; should be a single arrayref consisting of types. You can mark a slot in the &quot;Tuple&quot; as optional by wrapping the type in a call to &quot;optional&quot;:</p>

<pre>    my $record = t(
        'Tuple',
        of =&gt; [
            t('PositiveInt'),
            t('Str'),
            optional( t('Num') ),
            optional( t('Num') ),
        ],
    );
</pre>
<p>You can have as many &quot;optional&quot; elements as you want, but they must always come in sequence at the end of the tuple definition. You cannot interleave required and optional elements.</p>
<p>You can also make the Tuple accept an arbitrary number of values by wrapping the last type in a call to &quot;slurpy&quot;:</p>

<pre>    my $record = t(
        'Tuple',
        of =&gt; [
            t('PositiveInt'),
            t('Str'),
            slurpy( t('Num') ),
        ],
    );
</pre>
<p>In this case, the &quot;Tuple&quot; will require the first two elements and then allow any number (including zero) of &quot;Num&quot; elements.</p>
<p>You cannot mix &quot;optional&quot; and &quot;slurpy&quot; in a &quot;Tuple&quot; definition.</p> <h2>LIMITATIONS</h2>
<p>Currently all structured types require that the types they are structured with can be inlined. This may change in the future, but inlining all your types is a really good idea, so you should do that anyway.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
