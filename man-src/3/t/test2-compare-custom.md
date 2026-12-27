---
title: "Test2::Compare::Custom(3)"
name: "test2-compare-custom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-custom/"
description: "Test2::Compare::Custom – Custom field check for comparisons."
---

<p>Test2::Compare::Custom – Custom field check for comparisons.</p> <h2>DESCRIPTION</h2>
<p>Sometimes you want to do something complicated or unusual when validating a field nested inside a deep data structure. You could pull it out of the structure and test it separately, or you can use this to embed the check. This provides a way for you to write custom checks for fields in deep comparisons.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cus = Test2::Compare::Custom-&gt;new(
        name =&gt; 'IsRef',
        operator =&gt; 'ref(...)',
        stringify_got =&gt; 1,
        code =&gt; sub {
            my %args = @_;
            return $args{got} ? 1 : 0;
        },
    );
    # Pass
    is(
        { a =&gt; 1, ref =&gt; {},   b =&gt; 2 },
        { a =&gt; 1, ref =&gt; $cus, b =&gt; 2 },
        "This will pass"
    );
    # Fail
    is(
        {a =&gt; 1, ref =&gt; 'notref', b =&gt; 2},
        {a =&gt; 1, ref =&gt; $cus,     b =&gt; 2},
        "This will fail"
    );</code></pre><h2>ARGUMENTS</h2>
<p>Your custom sub will be passed 4 arguments in a hash:</p>

<pre>    code =&gt; sub {
        my %args = @_;
        # provides got, exists, operator, name
        return ref($args{got}) ? 1 : 0;
    },
</pre>
<p>$_ is also localized to &quot;got&quot; to make it easier for those who need to use regexes.</p>
<dl> 
<dt>got</dt> 
 
<dt>$_</dt> 
<dd>The value to be checked.</dd> 
<dt>exists</dt> 
<dd>This will be a boolean. This will be true if &quot;got&quot; exists at all. If &quot;exists&quot; is false then it means &quot;got&quot; is not simply undef, but doesn't exist at all (think checking the value of a hash key that does not exist).</dd> 
<dt>operator</dt> 
<dd>The operator specified at construction.</dd> 
<dt>name</dt> 
<dd>The name provided at construction.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$code = $cus-&gt;code</dt> 
<dd>Returns the coderef provided at construction.</dd> 
<dt>$name = $cus-&gt;name</dt> 
<dd>Returns the name provided at construction.</dd> 
<dt>$op = $cus-&gt;operator</dt> 
<dd>Returns the operator provided at construction.</dd> 
<dt>$stringify = $cus-&gt;stringify_got</dt> 
<dd>Returns the stringify_got flag provided at construction.</dd> 
<dt>$bool = $cus-&gt;verify(got =&gt; $got, exists =&gt; $bool)</dt> 

</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Daniel Böhmer &lt;dboehmer@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
