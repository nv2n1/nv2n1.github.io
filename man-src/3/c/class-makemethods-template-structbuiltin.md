---
title: "Class::MakeMethods::Template::StructBuiltin(3)"
name: "class-makemethods-template-structbuiltin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-structbuiltin/"
description: "Class::MakeMethods::Template::StructBuiltin – generates a wrapper around some builtin function"
---

<p>Class::MakeMethods::Template::StructBuiltin – generates a wrapper around some builtin function</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MakeMethods::Template::StructBuiltin (
    -TargetClass =&gt; 'MyStat',
    builtin_isa =&gt; [ 
      '-{new_function}'=&gt;'stat', 
        qw/ dev ino mode nlink / 
    ]
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class generates a wrapper around some builtin function, storing the results in the object and providing a by-name interface.</p>
<p>Takes a (core) function name, and a arrayref of return position names (we will call it pos_list). Creates:</p>
<dl> 
<dt>new</dt> 
<dd>Calls the core func with any given arguments, stores the result in the instance.</dd> 
<dt>x</dt> 
<dd>For each member of pos_list, creates a method of the same name which gets/sets the nth member of the returned list, where n is the position of x in pos_list.</dd> 
<dt>fields</dt> 
<dd>Returns pos_list, in the given order.</dd> 
<dt>dump</dt> 
<dd>Returns a list item name, item value, in order.</dd>
</dl>
<p>Example Usage:</p>

<pre>  package Stat;
  use Class::MakeMethods::Template::StructBuiltin
    builtin_isa =&gt; [ '-{new_function}'=&gt;'stat', qw/ dev ino mode nlink / ],
  package main;
  my $file = &quot;$ENV{HOME}/.template&quot;;
  my $s = Stat-&gt;new($file);
  print &quot;File $file has &quot;, $s-&gt;nlink, &quot; links\n&quot;;
</pre>
<p>Note that (a) the new method does not check the return value of the function called (in the above example, if $file does not exist, you will silently get an empty object), and (b) if you really want the above example, see the core File::stat module. But you get the idea, I hope.</p>
