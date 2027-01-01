---
title: "PadWalker(3)"
name: "padwalker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-padwalker/"
description: "PadWalker – play with other peoples' lexical variables"
---

<p>PadWalker – play with other peoples' lexical variables</p> <h2>SYNOPSIS</h2>
<pre><code>  use PadWalker qw(peek_my peek_our peek_sub closed_over);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>PadWalker is a module which allows you to inspect (and even change!) lexical variables in any subroutine which called you. It will only show those variables which are in scope at the point of the call.</p>
<p>PadWalker is particularly useful for debugging. It's even used by Perl's built-in debugger. (It can also be used for evil, of course.)</p>
<p>I wouldn't recommend using PadWalker directly in production code, but it's your call. Some of the modules that use PadWalker internally are certainly safe for and useful in production.</p>
<dl> 
<dt>peek_my LEVEL</dt> 
 
<dt>peek_our LEVEL</dt> 
<dd>The LEVEL argument is interpreted just like the argument to &quot;caller&quot;. So peek_my(0) returns a reference to a hash of all the &quot;my&quot; variables that are currently in scope; peek_my(1) returns a reference to a hash of all the &quot;my&quot; variables that are in scope at the point where the current sub was called, and so on. <p>&quot;peek_our&quot; works in the same way, except that it lists the &quot;our&quot; variables rather than the &quot;my&quot; variables.</p> <p>The hash associates each variable name with a reference to its value. The variable names include the sigil, so the variable $x is represented by the string '$x'.</p> <p>For example:</p>  <pre>  my $x = 12;
  my $h = peek_my (0);
  ${$h-&gt;{'$x'}}++;
  print $x;  # prints 13
    </pre> <p>Or a more complex example:</p>  <pre>  sub increment_my_x {
    my $h = peek_my (1);
    ${$h-&gt;{'$x'}}++;
  }
  my $x=5;
  increment_my_x;
  print $x;  # prints 6
    </pre> </dd> 
<dt>peek_sub SUB</dt> 
<dd>The &quot;peek_sub&quot; routine takes a coderef as its argument, and returns a hash of the &quot;my&quot; variables used in that sub. The values will usually be undefined unless the sub is in use (i.e. in the call-chain) at the time. On the other hand:  <pre>  my $x = &quot;Hello!&quot;;
  my $r = peek_sub(sub {$x})-&gt;{'$x'};
  print &quot;$$r\n&quot;;        # prints 'Hello!'
    </pre> <p>If the sub defines several &quot;my&quot; variables with the same name, you'll get the last one. I don't know of any use for &quot;peek_sub&quot; that isn't broken as a result of this, and it will probably be deprecated in a future version in favour of some alternative interface.</p> </dd> 
<dt>closed_over SUB</dt> 
<dd>&quot;closed_over&quot; is similar to &quot;peek_sub&quot;, except that it only lists the &quot;my&quot; variables which are used in the subroutine but defined outside: in other words, the variables which it closes over. This <i>does</i> have reasonable uses: see Data::Dump::Streamer, for example (a future version of which may in fact use &quot;closed_over&quot;).</dd> 
<dt>set_closed_over SUB, HASH_REF</dt> 
<dd>&quot;set_closed_over&quot; reassigns the pad variables that are closed over by the subroutine. <p>The second argument is a hash of references, much like the one returned from &quot;closed_over&quot;.</p> </dd> 
<dt>var_name LEVEL, VAR_REF</dt> 
 
<dt>var_name SUB, VAR_REF</dt> 
<dd>&quot;var_name(sub, var_ref)&quot; returns the name of the variable referred to by &quot;var_ref&quot;, provided it is a &quot;my&quot; variable used in the sub. The &quot;sub&quot; parameter can be either a CODE reference or a number. If it's a number, it's treated the same way as the argument to &quot;peek_my&quot;. <p>For example,</p>  <pre>  my $foo;
  print var_name(0, \$foo);    # prints '$foo'
  
  sub my_name {
    return var_name(1, shift);
  }
  print my_name(\$foo);        # ditto
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Houston &lt;robin@cpan.org&gt;</p>
<p>With contributions from Richard Soberberg, Jesse Luehrs and Yuval Kogman, bug-spotting from Peter Scott, Dave Mitchell and Goro Fuji, and suggestions from demerphq.</p> <h2>SEE ALSO</h2>
<p>Devel::LexAlias, Devel::Caller, Sub::Parameters</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2009, Robin Houston. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
