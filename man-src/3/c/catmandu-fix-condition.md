---
title: "Catmandu::Fix::Condition(3)"
name: "catmandu-fix-condition"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition/"
description: "Catmandu::Fix::Condition – Role for all Catmandu::Fix conditionals"
---

<p>Catmandu::Fix::Condition – Role for all Catmandu::Fix conditionals</p> <h2>SYNOPSIS</h2>
<pre><code>        if &lt;Catmandu::Fix::Condition instance&gt;
                &lt;pass_fixes&gt;
        else
                &lt;fail_fixes&gt;
        end</code></pre><h2>DESCRIPTION</h2>
<p>All Catmandu::Fix conditions need to implement Catmandu::Fix::Condition. This subclass of Catmandu::Fix::Base provides a list of fixes that need to be executed when a conditional matches (pass_fixes) and conditional that need to be executed when a conditional fails (fail_fixes).</p>
<p>Conditions can be used as inline fixes as well:</p>

<pre>    use Catmandu::Fix::Condition::exists as =&gt; 'has_field';
    
    my $item = { foo =&gt; { bar =&gt; 1 } };
    has_field($item, 'foo.bar');    # true
    has_field($item, 'doz');        # false
</pre> <h2>EXAMPLES</h2>
<p>Catmandu core comes with the following conditions:</p>
<ul> <li>all_equal</li> <li>all_match</li> <li>any_equal</li> <li>any_match</li> <li>exists</li> <li>greater_than</li> <li>in</li> <li>is_array</li> <li>is_false</li> <li>is_null</li> <li>is_number</li> <li>is_object</li> <li>is_string</li> <li>is_true</li> <li>less_than</li>
</ul>
