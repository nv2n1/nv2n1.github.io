---
title: "Net::Sieve::Script::Condition(3)"
name: "net-sieve-script-condition"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sieve-script-condition/"
description: "Net::Sieve::Script::Condition – parse and write conditions in sieve scripts"
---

<p>Net::Sieve::Script::Condition – parse and write conditions in sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Sieve::Script::Condition;
  my $cond = Net::Sieve::Script::Condition-&gt;new('header');
    $cond-&gt;match_type(':contains');
    $cond-&gt;key_list('"[Test4]"');
    $cond-&gt;header_list('"Subject"');
   print $cond-&gt;write();</code></pre><p>or</p><pre><code>   my $cond = Net::Sieve::Script::Condition-&gt;new(
     'anyof (
       header :contains "Subject" "[Test]",
           header :contains "Subject" "[Test2]")'
         );
   print $cond-&gt;write();</code></pre><h2>DESCRIPTION</h2>
<p>Parse and write condition part of Sieve rules, see Net::Sieve::Script.</p>
<p>Support RFC 5228, 5231 (relationnal) and regex draft</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Match and set accessors for each condition object in conditions tree, &quot;test&quot; is mandatory</p>
<p>Internal</p>

<pre>  id :        id for condition, set by creation order
  condition : array of sub conditions 
  parent :    parent of sub condition
  AllConds :  array of pointers for all conditions
</pre>
<p>Condition parts <br/> not : 'not' or nothing <br/> test : 'header', 'address', 'exists', ... <br/> key_list : &quot;subject&quot; or [&quot;To&quot;, &quot;Cc&quot;] <br/> header_list : &quot;text&quot; or [&quot;text1&quot;, &quot;text2&quot;] <br/> address_part : ':all ', ':localpart ', ... <br/> match_type : ':is ', ':contains ', ... <br/> comparator : string part</p> <h2>METHODS</h2> <h3>equals</h3>
<pre> Purpose  : test conditions
 Return   : 1 on equals conditions
</pre> <h3>write</h3>
<pre> Purpose  : write rule conditions in text format
 Return   : multi-line formatted text
</pre> <h2>AUTHOR</h2>
<pre>    Yves Agostini
    CPAN ID: YVESAGO
    yvesago@cpan.org
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
