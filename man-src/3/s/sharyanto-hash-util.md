---
title: "SHARYANTO::Hash::Util(3)"
name: "sharyanto-hash-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-hash-util/"
description: "SHARYANTO::Hash::Util – Hash utilities"
---

<p>SHARYANTO::Hash::Util – Hash utilities</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::Hash::Util (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use SHARYANTO::Hash::Util qw(rename_key);
 my %h = (a=&gt;1, b=&gt;2);
 rename_key(\%h, "a", "alpha"); # %h = (alpha=&gt;1, b=&gt;2)</code></pre><h2>FUNCTIONS</h2> <h3>rename_key(\%hash, $old_key, $new_key)</h3>
<p>Rename key. This is basically $hash{$new_key} = delete $hash{$old_key} with a couple of additional checks. It is a shortcut for:</p>

<pre> die unless exists $hash{$old_key};
 die if     exists $hash{$new_key};
 $hash{$new_key} = delete $hash{$old_key};
</pre> <h3>replace_hash_content($hashref, @pairs) =&gt; $hashref</h3>
<p>Replace content in &lt;$hashref&gt; with @list. Return $hashref. Do not create a new hashref object (i.e. it is different from: &quot;$hashref = {new=&gt;&quot;content&quot;}&quot;).</p>
<p>Do not use this function. In Perl you can just use: &quot;%$hashref = @pairs&quot;. I put the function here for reminder.</p> <h2>SEE ALSO</h2>
<p>SHARYANTO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
