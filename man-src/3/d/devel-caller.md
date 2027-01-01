---
title: "Devel::Caller(3)"
name: "devel-caller"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-caller/"
description: "Devel::Caller – meatier versions of \"caller\""
---

<p>Devel::Caller – meatier versions of &quot;caller&quot;</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Caller qw(caller_cv);
 $foo = sub { print "huzzah\n" if $foo == caller_cv(0) };
 $foo-&gt;();  # prints huzzah
 use Devel::Caller qw(called_with);
 sub foo { print called_with(0,1); }
 foo( my @foo ); # should print '@foo'</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>caller_cv($level)</dt> 
<dd>&quot;caller_cv&quot; gives you the coderef of the subroutine being invoked at the call frame indicated by the value of $level</dd> 
<dt>caller_args($level)</dt> 
<dd>Returns the arguments passed into the caller at level $level</dd> 
<dt>caller_vars( $level, $names )</dt>
<dt>called_with($level, $names)</dt> 
<dd>&quot;called_with&quot; returns a list of references to the original arguments to the subroutine at $level. if $names is true, the names of the variables will be returned instead <p>constants are returned as &quot;undef&quot; in both cases</p> </dd> 
<dt>called_as_method($level)</dt> 
<dd>&quot;called_as_method&quot; returns true if the subroutine at $level was called as a method.</dd>
</dl> <h2>BUGS</h2>
<p>All of these routines are susceptible to the same limitations as &quot;caller&quot; as described in &quot;caller&quot; in perlfunc</p>
<p>The deparsing of the optree performed by called_with is fairly simple-minded and so a bit flaky.</p>
<dl> 
<dt>•</dt> 
<dd>As a version 2.0 of Devel::Caller we no longer maintain compatibility with versions of perl earlier than 5.8.2. Older versions continue to be available from CPAN and backpan.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;caller&quot; in perlfunc, PadWalker, Devel::Peek</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; with close reference to PadWalker by Robin Houston</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2006, 2007, 2008, 2010, 2013, 2023 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
