---
title: "JSON::Types(3)"
name: "json-types"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-types/"
description: "JSON::Types – variable type utility for JSON encoding"
---

<p>JSON::Types – variable type utility for JSON encoding</p> <h2>SYNOPSIS</h2>
<pre><code>    # Export type functions by default
    use JSON;
    use JSON::Types;
    
    print encode_json({
        number =&gt; number "123",
        string =&gt; string 123,
        bool   =&gt; bool "True value",
    });
    # =&gt; {"number":123,"string":"123","bool":true}
    
    
    # Non export interface
    use JSON::Types ();
    
    print encode_json({
        number =&gt; JSON::Types::number "123",
        string =&gt; JSON::Types::string 123,
        bool   =&gt; JSON::Types::bool "True value",
    });</code></pre><h2>DESCRIPTION</h2>
<p>The type mappings between JSON and Perl is annoying things. For example,</p>

<pre>    use JSON;
    
    my $number = 123;
    
    warn &quot;[DEBUG] number:$number\n&quot; if $ENV{DEBUG};
    
    print encode_json([ $number ]);
</pre>
<p>Output of this code depends on whether DEBUG environment is set or not. If set, result is &quot;[123]&quot;. If not to set, result is &quot;[&quot;123&quot;]&quot;. This is normal behaviour on Perl though, it sometimes causes unexpected JSON results.</p>
<p>There is a solution about this:</p>

<pre>    print encode_json([ $number + 0 ]);
</pre>
<p>This code always outputs &quot;[123]&quot;. But the code is a bit ugly and not readable at all.</p>
<p>This module provides some functions to fix this variable types issue:</p>

<pre>    number $foo;  # is always number
    string $foo;  # is always string
    bool   $foo;  # is always bool
</pre>
<p>You can fix above code by using this module like this:</p>

<pre>    use JSON;
    use JSON::Types;
    
    my $number = 123;
    
    warn &quot;[DEBUG] number:$number\n&quot; if $ENV{DEBUG};
    
    print encode_json([ number $number ]);
</pre> <h2>FUNCTIONS</h2>
<p>There is three functions and all functions is exported by default.</p>
<p>If you don't want this exported functions, pass empty list to use line:</p>

<pre>    use JSON::Types ();
</pre>
<p>You should specify full function name when this case, like &quot;JSON::Types::number $foo&quot; or etc.</p> <h3>string</h3> <h3>number</h3> <h3>bool</h3> <h2>BEHAVIOURS ON UNEXPECTED ARGS</h2> <h3>string(undef), number(undef) returns undef, bool(undef) returns false.</h3>
<p>Passing undefined variable to string and number function is returns undef. If you doesn't prefer this, have to treat this like following:</p>

<pre>    number $undef_possible_value // 0
</pre>
<p>This code returns 0 if variable is undef.</p> <h3>number($string)</h3>
<p>Passing not numeric variable to number function is returns 0, but a warning will be occurred.</p> <h2>AUTHOR</h2>
<p>Daisuke Murase &lt;typester@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Daisuke Murase. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
