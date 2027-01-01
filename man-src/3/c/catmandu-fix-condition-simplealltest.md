---
title: "Catmandu::Fix::Condition::SimpleAllTest(3)"
name: "catmandu-fix-condition-simplealltest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-simplealltest/"
description: "Catmandu::Fix::Condition::SimpleAllTest – Base class to ease the construction of all match conditionals"
---

<p>Catmandu::Fix::Condition::SimpleAllTest – Base class to ease the construction of all match conditionals</p> <h2>SYNOPSIS</h2>
<pre><code>   package Catmandu::Fix::Condition::is_even
   use Catmandu::Sane;
   use Moo;
   use Catmandu::Fix::Has;
   has path =&gt; (fix_arg =&gt; 1);
   with 'Catmandu::Fix::Condition::SimpleAllTest';
   sub emit_test {
       my ($self, $var) = @_;
       "is_value(${var}) &amp;&amp; ${var} % 2 == 0";
   }
   1;
   # Now you can write in your fixes
   is_even('my_field')    # True when my_field is 0,2,4,6,...
   is_even('my_field.*')  # True when all my_field's are 0,2,4,6,...</code></pre><h2>DESCRIPTION</h2>
<p>The is a base class to ease the construction of Catmandu::Fix::Conditional-s. An 'all' test matches when all node on a path match a condition. E.g.</p>

<pre>   all_match('title','abc')    # true when the title field contains 'abc'
   all_match('title.*','abc')  # true when all title fields contain 'abc'
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::all_match, Catmandu::Fix::Condition::greater_than, Catmandu::Fix::Condition::less_than</p>
