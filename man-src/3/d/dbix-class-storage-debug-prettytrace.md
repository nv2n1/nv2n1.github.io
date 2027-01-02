---
title: "DBIx::Class::Storage::Debug::PrettyTrace(3)"
name: "dbix-class-storage-debug-prettytrace"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-debug-prettytrace/"
description: "DBIx::Class::Storage::Debug::PrettyTrace – Pretty Tracing DebugObj"
---

<p>DBIx::Class::Storage::Debug::PrettyTrace – Pretty Tracing DebugObj</p> <h2>SYNOPSIS</h2>
<pre><code> DBIC_TRACE_PROFILE=~/dbic.json perl -Ilib ./foo.pl</code></pre><p>Where dbic.json contains:</p><pre><code> {
   "profile":"console",
   "show_progress":1,
   "squash_repeats":1
 }</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre> my $pp = DBIx::Class::Storage::Debug::PrettyTrace-&gt;new({
   show_progress  =&gt; 1,             # tries it's best to make it clear that a SQL
                                    # statement is still running
   executing      =&gt; '...',         # the string that is added to the end of SQL
                                    # if show_progress is on.  You probably don't
                                    # need to set this
   clear_line     =&gt; '&lt;CR&gt;&lt;ESC&gt;[J', # the string used to erase the string added
                                    # to SQL if show_progress is on.  Again, the
                                    # default is probably good enough.
   squash_repeats =&gt; 1,             # set to true to make repeated SQL queries
                                    # be ellided and only show the new bind params
   # any other args are passed through directly to SQL::Abstract::Tree
 });
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
