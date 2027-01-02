---
title: "Cache::BaseCacheTester(3)"
name: "cache-basecachetester"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-basecachetester/"
description: "Cache::BaseCacheTester – abstract cache tester base class"
---

<p>Cache::BaseCacheTester -- abstract cache tester base class</p> <h2>DESCRIPTION</h2>
<p>BaseCacheTester provides functionality common to all instances of a class that will test cache implementations.</p> <h2>SYNOPSIS</h2>
<p>BaseCacheTester provides functionality common to all instances of a class that will test cache implementations.</p><pre><code>  package Cache::MyCacheTester;
  use vars qw( @ISA );
  use Cache::BaseCacheTester;
  @ISA = qw( Cache::BaseCacheTester );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( </b><b>$base_test_count</b><b> )</b></dt> 
<dd>Construct a new BaseCacheTester and initialize the test count to <i></i><i>$base_test_count</i><i></i>.</dd> 
<dt><b>ok( )</b></dt> 
<dd>Print a message to stdout in the form &quot;ok $test_count&quot; and increments the test count.</dd> 
<dt><b>not_ok( </b><b>$message</b><b> )</b></dt> 
<dd>Print a message to stdout in the form &quot;not ok $test_count # <i></i><i>$message</i><i></i> &quot; and increments the test count.</dd> 
<dt><b>skip( </b><b>$message</b><b> )</b></dt> 
<dd>Print a message to stdout in the form &quot;ok $test_count # skipped <i></i><i>$message</i><i></i> &quot; and increments the test count.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::CacheTester, Cache::SizeAwareCacheTester</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
