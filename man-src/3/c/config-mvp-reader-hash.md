---
title: "Config::MVP::Reader::Hash(3)"
name: "config-mvp-reader-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-reader-hash/"
description: "Config::MVP::Reader::Hash – a reader that tries to cope with a plain old hashref"
---

<p>Config::MVP::Reader::Hash – a reader that tries to cope with a plain old hashref</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sequence = Config::MVP::Reader::Hash-&gt;new-&gt;read_config( \%config );</code></pre><h2>DESCRIPTION</h2>
<p>In some ways, this is the Config::MVP::Reader of last resort. Given a hashref, it attempts to interpret it as a Config::MVP::Sequence. Because hashes are generally unordered, order can't be relied upon unless the hash tied to have order (presumably with Tie::IxHash). The hash keys are assumed to be section names and will be used as the section package moniker unless a __package entry is found.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
