---
title: "Log::Report::Minimal(3)"
name: "log-report-minimal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-minimal/"
description: "Log::Report::Minimal – simulate Log::Report functions simple"
---

<p>Log::Report::Minimal – simulate Log::Report functions simple</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Minimal
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # See Log::Report, most functions get "hollow" behavior
  use Log::Report::Optional mode =&gt; 'DEBUG';</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the functions provided by Log::Report, but then as simple as possible: no support for translations, no dispatchers, no smart exceptions. The package uses &quot;Log::Report&quot; in an &quot;::Optional&quot; way, the main script determines whether it wants the &quot;::Minimal&quot; or full-blown feature set.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>textdomain</b>( &lt;[$name],$config&gt;|&lt;$name, 'DELETE'|'EXISTS'&gt;|$domain )</dt> 

</dl> <h3>Report Production and Configuration</h3>
<dl> 
<dt><b>dispatcher</b>( &lt;$type, $name, %options&gt;|&lt;$command, @names&gt; )</dt> 
<dd>Not supported.</dd> 
<dt><b>report</b>( [\%options], $reason, $message|&lt;STRING,$params&gt; )</dt> 
<dd>Be warned that %options is a HASH here.  <pre> -Option  --Default
  errno     $! or 1
  is_fatal  &lt;depends on reason&gt;
    </pre> </dd>
</dl> <dl> 
<dt>errno =&gt; INTEGER</dt> 
 
<dt>is_fatal =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt><b>try</b>(CODE, %options)</dt> 

</dl> <h3>Abbreviations for <b>report()</b></h3>
<dl> 
<dt><b>alert</b>($message)</dt> 
 
<dt><b>assert</b>($message)</dt> 
 
<dt><b>error</b>($message)</dt> 
 
<dt><b>failure</b>($message)</dt> 
 
<dt><b>fault</b>($message)</dt> 
 
<dt><b>info</b>($message)</dt> 
 
<dt><b>mistake</b>($message)</dt> 
 
<dt><b>notice</b>($message)</dt> 
 
<dt><b>panic</b>($message)</dt> 
 
<dt><b>trace</b>($message)</dt> 
 
<dt><b>warning</b>($message)</dt> 

</dl> <h3>Language Translations</h3>
<p>No translations, no Log::Report::Message objects returned.</p>
<dl> 
<dt><b>N__</b>($msgid)</dt> 
 
<dt><b>N__n</b>($single_msgid, $plural_msgid)</dt> 
 
<dt><b>N__w</b>(STRING)</dt> 
 
<dt><b>__</b>($msgid)</dt> 
 
<dt><b>__n</b>($msgid, $plural_msgid, $count, PAIRS)</dt> 
 
<dt><b>__nx</b>($msgid, $plural_msgid, $count, PAIRS)</dt> 
 
<dt><b>__x</b>($msgid, PAIRS)</dt> 
 
<dt><b>__xn</b>($single_msgid, $plural_msgid, $count, PAIRS)</dt> 

</dl> <h3>Configuration</h3>
<dl> 
<dt>$obj-&gt;<b>import</b>( [$domain], %options )</dt> 
<dd>See Log::Report subroutine import.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: even length parameter list for __x at $where</dt> 
<dd>Cast by _<b>_x()</b></dd> 
<dt>Error: odd length parameter list with '$msg'</dt> 
<dd>Cast by <b>report()</b></dd> 
<dt>Error: syntax flag must be either SHORT or REPORT, not `$flag'</dt> 
<dd>Cast by <b>import()</b></dd> 
<dt>Error: token '$token' not recognized as reason</dt> 
<dd>Cast by <b>report()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Optional version 1.08, built on September 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2013-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
