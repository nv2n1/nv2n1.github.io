---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitLeadingZeros(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitleadingzeros"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitleadingzeros/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitLeadingZeros – Write \"oct(755)\" instead of \"0755\"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitLeadingZeros – Write &quot;oct(755)&quot; instead of &quot;0755&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl interprets numbers with leading zeros as octal. If that's what you really want, its better to use &quot;oct&quot; and make it obvious.</p>

<pre>    $var = 041;     # not ok, actually 33
    $var = oct(41); # ok
    chmod 0644, $file;                              # ok by default
    dbmopen %database, 'foo.db', 0600;              # ok by default
    mkdir $directory, 0755;                         # ok by default
    sysopen $filehandle, $filename, O_RDWR, 0666;   # ok by default
    umask 0002;                                     # ok by default
    use POSIX 'mkfifo';
    mkfifo $fifo, 0600;                             # ok by default
    POSIX::mkfifo $fifo, 0600;                      # ok by default
</pre> <h2>CONFIGURATION</h2>
<p>If you want to ban all leading zeros, set &quot;strict&quot; to a true value in a <i>.perlcriticrc</i> file.</p>

<pre>    [ValuesAndExpressions::ProhibitLeadingZeros]
    strict = 1
</pre> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
