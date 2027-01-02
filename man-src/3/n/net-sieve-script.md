---
title: "Net::Sieve::Script(3)"
name: "net-sieve-script"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sieve-script/"
description: "Net::Sieve::Script – Parse and write sieve scripts"
---

<p>Net::Sieve::Script – Parse and write sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Sieve::Script;
  my $test_script = 'require "fileinto";
     # Place all these in the "Test" folder
     if header :contains "Subject" "[Test]" {
               fileinto "Test";
     }';
  my $script = Net::Sieve::Script-&gt;new ($test_script);
     print "OK" if ( $script-&gt;parsing_ok ) ;
     print $script-&gt;write_script;</code></pre><p>or</p><pre><code>    my $script = Net::Sieve::Script-&gt;new();
    my $cond = Net::Sieve::Script::Condition-&gt;new('header');
       $cond-&gt;match_type(':contains');
       $cond-&gt;header_list('"Subject"');
       $cond-&gt;key_list('"Re: Test2"');
    my $actions = 'fileinto "INBOX.test"; stop;';
    my $rule =  Net::Sieve::Script::Rule-&gt;new();
       $rule-&gt;add_condition($cond);
       $rule-&gt;add_action($actions);
       $script-&gt;add_rule($rule);
       print $script-&gt;write_script;</code></pre><h2>DESCRIPTION</h2>
<p>Manage sieve script</p>
<p>Read and parse file script, make Net::Sieve::Script::Rule, Net::Sieve::Script::Action, Net::Sieve::Script::Condition objects</p>
<p>Write sieve script</p>
<p>Support RFC 5228 - sieve base <br/> RFC 5231 - relationnal <br/> RFC 5230 - vacation <br/> Draft regex</p>
<p>missing <br/> 5229 variables <br/> 5232 imapflags <br/> 5233 subaddress <br/> 5235 spamtest <br/> notify draft</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    Argument : optional text script
    Purpose  : if param, put script in raw, parse script
    Return   : main Script object
</pre>
<p>Accessors :</p>

<pre>    -&gt;raw()          : read or set original text script
    -&gt;require()      : require part of script
    -&gt;rules()        : array of rules
    -&gt;max_priority() : last rule id
</pre> <h2>METHODS</h2> <h3>parsing_ok</h3>
<p>return 1 on raw parsing success</p> <h3>write_script</h3>
<p>Purpose : write full script, require and rules parts</p>
<p>Return : set current require, <br/> return rules ordered by priority in text format</p> <h3>equals</h3>
<pre> $object-&gt;equals($test_object): return 1 if $object and $test_object are equals
</pre> <h3>read_rules</h3>
<pre> $script-&gt;read_rules()  : read rules from raw 
 $script-&gt;read_rules($some_text) : parse text rules
 use of read_rules set $script-&gt;rules()
</pre>
<p>Return 1 on success</p> <h3>find_rule</h3>
<p>Return Net::Sieve::Script::Rule pointer find by priority</p>
<p>Return 0 on error, 1 on not find</p> <h3>swap_rules</h3>
<p>Swap priorities, <br/> now don't take care of if/else/elsif</p>
<p>Return 1 on success, 0 on error</p> <h3>reorder_rules</h3>
<p>Reorder rules with a list of number, start with 1, and with blanck separator. Useful for ajax sort functions.</p>
<p>Thank you jeanne for your help in brain storming.</p>
<p>Return 1 on success, 0 on error</p> <h3>delete_rule</h3>
<p>Delete rule and change priority, delete rule take care for 'if' test</p>

<pre> if deleted is 'if'
  delete next if next is 'else'
  change next in 'if' next is 'elsif'
</pre>
<p>Return : 1 on success, 0 on error</p> <h3>add_rule</h3>
<p>Purpose : add a rule in end of script</p>
<p>Return : priority on success, 0 on error</p>
<p>Argument : Net::Sieve::Script::Rule object</p> <h2>BUGS</h2>
<p>Rewrite a hand made script will lose comments. Verify parsing success with parsing_ok method before write a new script.</p> <h2>SUPPORT</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-sieve-script at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Net-Sieve-Script&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Yves Agostini - &lt;yvesago@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 Yves Agostini - &lt;yvesago@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Net::Sieve</p>
