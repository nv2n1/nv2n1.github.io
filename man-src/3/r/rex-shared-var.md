---
title: "Rex::Shared::Var(3)"
name: "rex-shared-var"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-shared-var/"
description: "Rex::Shared::Var – Share variables across Rex tasks"
---

<p>Rex::Shared::Var – Share variables across Rex tasks</p> <h2>DESCRIPTION</h2>
<p>Share variables across Rex tasks with the help of Storable, using a &quot;vars.db.$PID&quot; file in the local directory, where $PID is the PID of the parent process.</p> <h2>SYNOPSIS</h2>
<pre><code> BEGIN {                           # put share in a BEGIN block
   use Rex::Shared::Var;
   share qw($scalar @array %hash); # share the listed variables
 }</code></pre><h2>LIMITATIONS</h2>
<p>Currently nesting data structures works only if the assignment is made on the top level of the structure, or when the nested structures are also shared variables. For example:</p>

<pre> BEGIN {
   use Rex::Shared::Var;
   share qw(%hash %nested);
 }
 # this doesn't work as expected
 $hash{key} = { nested_key =&gt; 42 };
 $hash{key}-&gt;{nested_key} = -1; # $hash{key}-&gt;{nested_key} still returns 42
 # workaround 1 - top level assignments
 $hash{key} = { nested_key =&gt; 42 };
 $hash{key} = { nested_key =&gt; -1 };
 # workaround 2 - nesting shared variables
 $nested{nested_key}      = 42;
 $hash{key}               = \%nested;
 $hash{key}-&gt;{nested_key} = -1;
</pre> <h2>METHODS</h2> <h3>share</h3>
<p>Share the passed list of variables across Rex tasks. Should be used in a &quot;BEGIN&quot; block.</p>

<pre> BEGIN {
   use Rex::Shared::Var;
   share qw($error_count);
 }
 task 'count', sub {
   $error_count += run 'wc -l /var/log/syslog';
 };
 after_task_finished 'count', sub {
   say &quot;Total number of errors: $error_count&quot;;
 };
</pre>
