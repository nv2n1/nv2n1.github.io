---
title: "Tickit::Widget::Entry::Plugin::History(3)"
name: "tickit-widget-entry-plugin-history"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-entry-plugin-history/"
description: "\"Tickit::Widget::Entry::Plugin::History\" – add readline-like history to a Tickit::Widget::Entry"
---

<p>&quot;Tickit::Widget::Entry::Plugin::History&quot; – add readline-like history to a Tickit::Widget::Entry</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::Entry;
   use Tickit::Widget::Entry::Plugin::History;
   my $entry = Tickit::Widget::Entry-&gt;new( ... );
   Tickit::Widget::Entry::Plugin::History-&gt;apply( $entry );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This package applies code to a Tickit::Widget::Entry instance to implement a history mechanism, which stores previously-entered values allowing them to be recalled and reused later.</p> <h2>METHODS</h2> <h3>apply</h3>
<pre>   Tickit::Widget::Entry::Plugin::History-&gt;apply( $entry, %opts )
</pre>
<p>Applies the plugin code to the given Tickit::Widget::Entry instance.</p>
<p>The following named options are recognised:</p>
<dl> 
<dt>storage =&gt; ARRAY</dt> 
<dd>An optional reference to an array to store the history in. If absent, a new anonymous array will be created.</dd> 
<dt>ignore_duplicates =&gt; BOOL</dt> 
<dd>If true, an entry will not be pushed into history if it is equal to the most recent item already there.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
