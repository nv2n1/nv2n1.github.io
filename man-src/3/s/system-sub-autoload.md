---
title: "System::Sub::AutoLoad(3)"
name: "system-sub-autoload"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-sub-autoload/"
description: "System::Sub::AutoLoad – Auto-wrap external commands as DWIM subs"
---

<p>System::Sub::AutoLoad – Auto-wrap external commands as DWIM subs</p> <h2>VERSION</h2>
<p>version 0.162800</p> <h2>SYNOPSIS</h2>
<h3>Basic usage</h3><p>Any unknown sub will become a "System::Sub".</p><pre><code>    use System::Sub::AutoLoad;
    my $hostname = hostname();</code></pre><h3>Usage with forward declaration</h3><p>Allows to avoid using parentheses. "System::Sub" import stays lazy.</p><pre><code>    use System::Sub::AutoLoad qw(hostname);
    my $hostname = hostname;</code></pre><h3>Usage with forward declaration command options</h3><p>Options definitions will be checked lazily at the first call to the AUTOLOAD for that sub.</p><pre><code>    use System::Sub::AutoLoad hostname =&gt; [ 0 =&gt; '/bin/hostname' ];
    my $hostname = hostname;</code></pre><h2>DESCRIPTION</h2>
<p>Any unknown sub in your code will be transformed into a &quot;System::Sub&quot; at its first call. This is lazy &lt;http://en.wikipedia.org/wiki/Lazy_evaluation&gt; import for &quot;System::Sub&quot;.</p>
<p>To avoid using parentheses after the sub name, you usually have to predeclare the sub with either a forward declaration (a sub without body such as &quot;sub foo;&quot;) or with the &quot;subs&quot; module. With &quot;Sytem::Sub::AutoLoad&quot; you can simply list the subs names on the &quot;use&quot; line and that will be done for you.</p>
<p>You can also pass &quot;System::Sub&quot; options to the sub, but they will be lazily analysed: this is the full &quot;System::Sub&quot; power, but with lazy import.</p> <h3>Implementation details</h3>
<p>This module exports an AUTOLOAD sub that will import the sub with &quot;System::Sub&quot; at its first call.</p> <h2>AUTHOR</h2>
<p>Olivier Mengué, &quot;dolmen@cpan.org&quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright © 2012 Olivier Mengué.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
