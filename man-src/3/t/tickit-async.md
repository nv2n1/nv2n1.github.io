---
title: "Tickit::Async(3)"
name: "tickit-async"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-async/"
description: "\"Tickit::Async\" – use \"Tickit\" with \"IO::Async\""
---

<p>&quot;Tickit::Async&quot; – use &quot;Tickit&quot; with &quot;IO::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async;
   use Tickit::Async;
   my $tickit = Tickit::Async-&gt;new;
   # Create some widgets
   # ...
   $tickit-&gt;set_root_widget( $rootwidget );
   my $loop = IO::Async::Loop-&gt;new;
   $loop-&gt;add( $tickit );
   $tickit-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class allows a Tickit user interface to run alongside other IO::Async-driven code, using &quot;IO::Async&quot; as a source of IO events.</p>
<p>As a shortcut convenience, a containing IO::Async::Loop will be constructed using the default magic constructor the first time it is needed, if the object is not already a member of a loop. This will allow a &quot;Tickit::Async&quot; object to be used without being aware it is not a simple &quot;Tickit&quot; object.</p>
<p>To avoid accidentally creating multiple loops, callers should be careful to &quot;add&quot; the &quot;Tickit::Async&quot; object to the main application's loop if one already exists as soon as possible after construction.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
