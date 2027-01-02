---
title: "Wiki::Toolkit::TestLib(3)"
name: "wiki-toolkit-testlib"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-testlib/"
description: "Wiki::Toolkit::TestLib – Utilities for writing Wiki::Toolkit tests."
---

<p>Wiki::Toolkit::TestLib – Utilities for writing Wiki::Toolkit tests.</p> <h2>DESCRIPTION</h2>
<p>When 'perl Makefile.PL' is run on a Wiki::Toolkit distribution, information will be gathered about test databases etc that can be used for running tests. Wiki::Toolkit::TestLib gives convenient access to this information.</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Wiki::Toolkit::TestLib;
  use Test::More;
  my $iterator = Wiki::Toolkit::TestLib-&gt;new_wiki_maker;
  plan tests =&gt; ( $iterator-&gt;number * 6 );
  while ( my $wiki = $iterator-&gt;new_wiki ) {
      # put some test data in
      # run six tests
  }</code></pre><p>Each time you call "-&gt;next" on your iterator, you will get a fresh blank wiki object. The iterator will iterate over all configured search and storage backends.</p><p>The Lucy search backend will be configured to index three metadata fields: address, category, and locale.</p><h2>METHODS</h2>
<dl> 
<dt><b>new_wiki_maker</b></dt> 
<dd> <pre>  my $iterator = Wiki::Toolkit::TestLib-&gt;new_wiki_maker;
    </pre> </dd> 
<dt><b>number</b></dt> 
<dd> <pre>  use Test::More;
  my $iterator = Wiki::Toolkit::TestLib-&gt;new_wiki_maker;
  plan tests =&gt; ( $iterator-&gt;number * 6 );
    </pre> <p>Returns the number of new wikis that your iterator will be able to give you.</p> </dd> 
<dt><b>new_wiki</b></dt> 
<dd> <pre>  my $wiki = $iterator-&gt;new_wiki;
    </pre> <p>Returns a fresh blank wiki object, or false if you've used up all the configured search and storage backends.</p> </dd> 
<dt><b>configured_databases</b></dt> 
<dd> <pre>  my @configured_databases = $iterator-&gt;configured_databases;
  Returns the @configured_databases array detailing configured test databases.
  Useful for very low-level testing only.
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2004 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2008 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CAVEATS</h2>
<p>If you have the Search::InvertedIndex backend configured (see Wiki::Toolkit::Search::SII) then your tests will raise warnings like</p>

<pre>  (in cleanup) Search::InvertedIndex::DB::Mysql::lock() -
    testdb is not open. Can't lock.
  at /usr/local/share/perl/5.6.1/Search/InvertedIndex.pm line 1348
</pre>
<p>or</p>

<pre>  (in cleanup) Can't call method &quot;sync&quot; on an undefined value
    at /usr/local/share/perl/5.6.1/Tie/DB_File/SplitHash.pm line 331
    during global destruction.
</pre>
<p>in unexpected places. I don't know whether this is a bug in me or in Search::InvertedIndex.</p>
