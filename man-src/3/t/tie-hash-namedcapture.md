---
title: "Tie::Hash::NamedCapture(3)"
name: "tie-hash-namedcapture"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-hash-namedcapture/"
description: "Tie::Hash::NamedCapture – Named regexp capture buffers"
---

<p>Tie::Hash::NamedCapture – Named regexp capture buffers</p> <h2>SYNOPSIS</h2>
<pre><code>    tie my %hash, "Tie::Hash::NamedCapture";
    # %hash now behaves like %+
    tie my %hash, "Tie::Hash::NamedCapture", all =&gt; 1;
    # %hash now access buffers from regexp in $qr like %-</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to implement the special hashes &quot;%+&quot; and &quot;%-&quot;, but it can be used to tie other variables as you choose.</p>
<p>When the &quot;all&quot; parameter is provided, then the tied hash elements will be array refs listing the contents of each capture buffer whose name is the same as the associated hash key. If none of these buffers were involved in the match, the contents of that array ref will be as many &quot;undef&quot; values as there are capture buffers with that name. In other words, the tied hash will behave as &quot;%-&quot;.</p>
<p>When the &quot;all&quot; parameter is omitted or false, then the tied hash elements will be the contents of the leftmost defined buffer with the name of the associated hash key. In other words, the tied hash will behave as &quot;%+&quot;.</p>
<p>The keys of &quot;%-&quot;-like hashes correspond to all buffer names found in the regular expression; the keys of &quot;%+&quot;-like hashes list only the names of buffers that have captured (and that are thus associated to defined values).</p>
<p>This implementation has been moved into the core executable, but you can still load this module for backward compatibility.</p> <h2>SEE ALSO</h2>
<p>perlreapi, re, &quot;Pragmatic Modules&quot; in perlmodlib, &quot;%+&quot; in perlvar, &quot;%-&quot; in perlvar.</p>
