---
title: "Date::Language::Hungarian(3)"
name: "date-language-hungarian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-language-hungarian/"
description: "Date::Language::Hungarian – Magyar format for Date::Format"
---

<p>Date::Language::Hungarian – Hungarian localization for Date::Format</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>    my $lang = Date::Language-&gt;new('Hungarian');
    print $lang-&gt;time2str("%a %b %e %T %Y", time);
    my @lt = localtime(time);
    my $template = "%a %b %e %T %Y";
    print $lang-&gt;time2str($template, time);
    print $lang-&gt;strftime($template, @lt);
    my $zone = "EST";
    print $lang-&gt;time2str($template, time, $zone);
    print $lang-&gt;strftime($template, @lt, $zone);
    print $lang-&gt;ctime(time);
    print $lang-&gt;asctime(@lt);
    print $lang-&gt;ctime(time, $zone);
    print $lang-&gt;asctime(@lt, $zone);</code></pre><p>See Date::Format.</p><h2>NAME</h2>
<p>Date::Language::Hungarian - Magyar format for Date::Format</p> <h2>AUTHOR</h2>
<p>Paula Goddard (paula -at- paulacska -dot- com)</p> <h2>LICENCE</h2>
<p>Made available under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
