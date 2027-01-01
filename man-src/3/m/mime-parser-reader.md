---
title: "MIME::Parser::Reader(3)"
name: "mime-parser-reader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-parser-reader/"
description: "MIME::Parser::Reader – a line-oriented reader for a MIME::Parser"
---

<p>MIME::Parser::Reader – a line-oriented reader for a MIME::Parser</p> <h2>SYNOPSIS</h2>
<p>This module is used internally by MIME::Parser; you probably don't need to be looking at it at all. But just in case...</p><pre><code>    ### Create a top-level reader, where chunks end at EOF:
    $rdr = MIME::Parser::Reader-&gt;new();
    ### Spawn a child reader, where chunks also end at a boundary:
    $subrdr = $rdr-&gt;spawn-&gt;add_boundary($bound);
    ### Spawn a child reader, where chunks also end at a given string:
    $subrdr = $rdr-&gt;spawn-&gt;add_terminator($string);
    ### Read until boundary or terminator:
    $subrdr-&gt;read_chunk($in, $out);</code></pre><h2>DESCRIPTION</h2>
<p>A line-oriented reader which can deal with virtual end-of-stream defined by a collection of boundaries.</p>
<p><b>Warning:</b> this is a private class solely for use by MIME::Parser. This class has no official public interface</p> <h2>SEE ALSO</h2>
<p>MIME::Tools, MIME::Parser</p>
