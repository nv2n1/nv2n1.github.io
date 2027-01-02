---
title: "PerlIO::eol(3)"
name: "perlio-eol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-eol/"
description: "PerlIO::eol – PerlIO layer for normalizing line endings"
---

<p>PerlIO::eol – PerlIO layer for normalizing line endings</p> <h2>VERSION</h2>
<p>This document describes version 0.18 of PerlIO::eol, released December 18, 2006.</p> <h2>SYNOPSIS</h2>
<pre><code>    binmode STDIN, ":raw:eol(LF)";
    binmode STDOUT, ":raw:eol(CRLF)";
    open FH, "+&lt;:raw:eol(LF-Native)", "file";
    binmode STDOUT, ":raw:eol(CRLF?)"; # warns on mixed newlines
    binmode STDOUT, ":raw:eol(CRLF!)"; # dies on mixed newlines
    use PerlIO::eol qw( eol_is_mixed );
    my $pos = eol_is_mixed( "mixed\nstring\r" );</code></pre><h2>DESCRIPTION</h2>
<p>This layer normalizes any of &quot;CR&quot;, &quot;LF&quot;, &quot;CRLF&quot; and &quot;Native&quot; into the designated line ending. It works for both input and output handles.</p>
<p>If you specify two different line endings joined by a &quot;-&quot;, it will use the first one for reading and the second one for writing. For example, the &quot;LF-CRLF&quot; encoding means that all input should be normalized to &quot;LF&quot;, and all output should be normalized to &quot;CRLF&quot;.</p>
<p>By default, data with mixed newlines are normalized silently. Append a &quot;!&quot; to the line ending will raise a fatal exception when mixed newlines are spotted. Append a &quot;?&quot; will raise a warning instead.</p>
<p>It is advised to pop any potential &quot;:crlf&quot; or encoding layers before this layer; this is usually done using a &quot;:raw&quot; prefix.</p>
<p>This module also optionally exports a &quot;eol_is_mixed&quot; function; it takes a string and returns the position of the first inconsistent line ending found in that string, or 0 if the line endings are consistent.</p>
<p>The &quot;CR&quot;, &quot;LF&quot;, &quot;CRLF&quot; and &quot;NATIVE&quot; constants are also exported at request.</p> <h2>EXPORTS</h2> <h3>CR</h3>
<p>A carriage return constant.</p> <h3>CRLF</h3>
<p>A carriage return/line feed constant.</p> <h3>LF</h3>
<p>A line feed constant.</p> <h3>NATIVE</h3>
<p>The native line ending.</p> <h3>eol_is_mixed</h3>
<p>This module also optionally exports a &quot;eol_is_mixed&quot; function; it takes a string and returns the position of the first inconsistent line ending found in that string, or 0 if the line endings are consistent.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>Janitorial help by Gaal Yahas &lt;gaal@forum2.org&gt;.</p>
<p>Inspired by PerlIO::nline by Ben Morrow, &lt;PerlIO-eol@morrow.me.uk&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2006 by Audrey Tang &lt;audreyt@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
