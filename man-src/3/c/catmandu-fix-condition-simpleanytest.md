---
title: "Catmandu::Fix::Condition::SimpleAnyTest(3)"
name: "catmandu-fix-condition-simpleanytest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-simpleanytest/"
description: "Catmandu::Fix::Condition::SimpleAllTest – Base class to ease the construction of any match conditionals"
---

<p>Catmandu::Fix::Condition::SimpleAllTest – Base class to ease the construction of any match conditionals</p> <h2>SYNOPSIS</h2>
<pre><code>   package Catmandu::Fix::Condition::has_even
   use Catmandu::Sane;
   use Moo;
   use Catmandu::Fix::Has;
   has path    =&gt; (fix_arg =&gt; 1);
   with 'Catmandu::Fix::Condition::SimpleAnyTest';
 
   sub emit_test {
       my ($self, $var) = @_;
       my $value = $self-&gt;value;
       "is_value(${var}) &amp;&amp; ${var} % 2 == 0";
   }
   1;
   # Now you can write in your fixes
   has_even('my_field')    # True when my_field is 0,2,4,6,...
   has_even('my_field.*')  # True when at least one my_field is 0,2,4,6,...</code></pre><h2>DESCRIPTION</h2>
<p>The is a base class to ease the construction of Catmandu::Fix::Conditional-s. An 'any' test matches when at least one node on a path match a condition. E.g.</p>

<pre>   any_match('title','abc')    # true when the title field contains 'abc'
   any_match('title.*','abc')  # true when at least one title fields contain 'abc'
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::any_match</p>
