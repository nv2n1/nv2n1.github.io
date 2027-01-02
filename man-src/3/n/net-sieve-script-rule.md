---
title: "Net::Sieve::Script::Rule(3)"
name: "net-sieve-script-rule"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sieve-script-rule/"
description: "Net::Sieve::Script::Rule – parse and write rules in sieve scripts"
---

<p>Net::Sieve::Script::Rule – parse and write rules in sieve scripts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Sieve::Script::Rule;
        my $pRule = Net::Sieve::Script::Rule-&gt;new (
            ctrl =&gt; $ctrl,
            test_list =&gt; $test_list,
            block =&gt; $block,
            order =&gt; $order
            );
or
my $rule = Net::Sieve::Script::Rule-&gt;new();
my $cond = Net::Sieve::Script::Condition-&gt;new('header');
$cond-&gt;match_type(':contains');
$cond-&gt;header_list('"Subject"');
$cond-&gt;key_list('"Re: Test2"');
my $actions = 'fileinto "INBOX.test"; stop;';
      $rule-&gt;add_condition($cond);
      $rule-&gt;add_action($actions);
      print $rule-&gt;write;</code></pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    Arguments :
        order =&gt;     : optional set priority for rule
        ctrl  =&gt;     : optional default 'if', else could be 'else', 'elsif'
                       or 'vacation'
        test_list =&gt; : optional conditions by string or by Condition Object
        block =&gt;     : optional block of commands
    Returns   :   Net::Sieve::Script::Rule object
</pre>
<p>Set accessors</p>

<pre>  alternate  : as param ctrl
  conditions : first condition in tree
  actions    : array of actions objects
  priority   : rule order in script, main id for rule
  require    :
</pre> <h2>METHODS</h2> <h3>equals</h3>
<p>return 1 if rules are equals</p> <h3>write</h3>
<pre> Return rule in text format
</pre> <h3>write_condition</h3>
<pre> set require for used conditions
 return conditions in text format
</pre> <h3>write_action</h3>
<pre> set require for used actions
 return actions in text format
</pre> <h3>delete_condition</h3>
<pre> Purpose   : delete condition by rule, delete all block on delete anyof/allof
             delete single anyof/allof block : single condition move up
 Arguments : condition id
 Returns   : 1 on success, 0 on error
</pre> <h3>add_condition</h3>
<pre> Purpose   : add condition to rule, add 'allof' group on second rule
 Arguments : string or Condition object
 Returns   : new condition id or 0 on error
</pre> <h3>swap_actions</h3>
<pre> swap actions by order
 return 1 on succes, 0 on failure
</pre> <h3>find_action</h3>
<pre> find action by order
 Returns:  Net::Sieve::Script::Action object, 0 on error
</pre> <h3>delete_action</h3>
<p>delete action by order, first is 1;</p> <h3>add_action</h3>
<pre> Purpose   : add action at end of block
 Arguments : command line  
             or command line list with ; separator
             or Net::Sieve::Script::Action object
 Return    : 1 on success
</pre> <h2>AUTHOR</h2>
<pre>    Yves Agostini
    CPAN ID: YVESAGO
    yvesago@cpan.org
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
