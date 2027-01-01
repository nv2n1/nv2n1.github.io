---
title: "Devel::REPL::Plugin::OutputCache(3)"
name: "devel-repl-plugin-outputcache"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-outputcache/"
description: "Devel::REPL::Plugin::OutputCache – Remember past results, _ is most recent"
---

<p>Devel::REPL::Plugin::OutputCache – Remember past results, _ is most recent</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>    &gt; 21 / 7
    3
    &gt; _ * _
    9
    &gt; sub { die "later" }
    sub { die "later" }
    &gt; _-&gt;()
    Runtime error: later</code></pre><h2>DESCRIPTION</h2>
<p>Re-using results is very useful when working in a REPL. With &quot;OutputCache&quot; you get &quot;_&quot;, which holds the past result. The benefit is that you can build up your result instead of having to type it in all at once, or store it in intermediate variables. &quot;OutputCache&quot; also provides &quot;$_REPL-&gt;output_cache&quot;, an array reference of all results in this session.</p>
<p>Devel::REPL already has a similar plugin, Devel::REPL::Plugin::History. There are some key differences though:</p>
<dl> 
<dt>Input vs Output</dt> 
<dd>&quot;History&quot; remembers input. &quot;OutputCache&quot; remembers output.</dd> 
<dt>Munging vs Pure Perl</dt> 
<dd>&quot;History&quot; performs regular expressions on your input. &quot;OutputCache&quot; provides the &quot;_&quot; sub as a hook to get the most recent result, and &quot;$_REPL-&gt;output_cache&quot; for any other results.</dd> 
<dt>Principle of Least Surprise</dt> 
<dd>&quot;History&quot; will replace exclamation points in any part of the input. This is problematic if you accidentally include one in a string, or in a &quot;not&quot; expression. &quot;OutputCache&quot; uses a regular (if oddly named) subroutine so Perl does the parsing -- no surprises.</dd>
</dl> <h2>CAVEATS</h2>
<p>The &quot;_&quot; sub is shared across all packages. This means that if a module is using the &quot;_&quot; sub, then there is a conflict and you should not use this plugin. For example, Jifty uses the &quot;_&quot; sub for localization. Jifty is the only known user.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;, &quot;Devel::REPL::Plugin::History&quot;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Shawn M Moore</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
