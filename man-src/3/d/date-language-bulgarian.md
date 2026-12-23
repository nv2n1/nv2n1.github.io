---
title: "Date::Language::Bulgarian(3)"
name: "date-language-bulgarian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-language-bulgarian/"
description: "Date::Language::Bulgarian – localization for Date::Format"
---

<p>Date::Language::Bulgarian – Bulgarian localization for Date::Format</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Date::Language;
    local $\=$/;
    my $template ='%a %b %e %T %Y (%Y-%m-%d %H:%M:%S)';
    my $time=1290883821; #or just use time();
    my @lt = localtime($time);
    my %languages = qw(English GMT German EEST Bulgarian EET);
    binmode(select,':utf8');
    foreach my $l(keys %languages){
        my $lang = Date::Language-&gt;new($l);
        my $zone = $languages{$l};
        print $/. "$l $zone";
        print $lang-&gt;time2str($template, $time);
        print $lang-&gt;time2str($template, $time, $zone);
        print $lang-&gt;strftime($template, \@lt);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is Bulgarian localization for Date::Format. It is important to note that this module source code is in utf8. All strings which it outputs are in utf8, so it is safe to use it currently only with English. You are left alone to try and convert the output when using different Date::Language::* in the same application. This should be addresed in the future.</p> <h2>NAME</h2>
<p>Date::Language::Bulgarian - localization for Date::Format</p> <h2>AUTHOR</h2>
<p>Krasimir Berov (berov@cpan.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 Krasimir Berov. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
