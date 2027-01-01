---
title: "Catmandu::Fix::Condition::SimpleCompareTest(3)"
name: "catmandu-fix-condition-simplecomparetest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-simplecomparetest/"
description: "Catmandu::Fix::Condition::SimpleCompareTest – Base class to ease the construction of compare conditionals"
---

<p>Catmandu::Fix::Condition::SimpleCompareTest – Base class to ease the construction of compare conditionals</p> <h2>SYNOPSIS</h2>
<pre><code>   package Catmandu::Fix::Condition::has_equal_type
   use Catmandu::Sane;
   use Moo;
   use Catmandu::Fix::Has;
   has path  =&gt; (fix_arg =&gt; 1);
   has path2 =&gt; (fix_arg =&gt; 1);
   with 'Catmandu::Fix::Condition::SimpleCompareTest';
   sub emit_test {
       my ($self, $var, $var2, $fixer) = @_;
       "is_value(${var}) &amp;&amp; is_value(${var2}) &amp;&amp; ref ${var} eq ref ${var2}";
   }
   1;
   # Now you can write in your fixes
   has_equal_type(my_field_1,my_field_2)  # True when my_field_1 and my_field_2 have
                                          # the same refence type (both scalas, arrays, hashes)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::SimpleAllTest, Catmandu::Fix::Condition::SimpleAnyTest</p>
