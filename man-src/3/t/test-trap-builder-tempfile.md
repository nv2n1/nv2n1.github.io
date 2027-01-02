---
title: "Test::Trap::Builder::TempFile(3)"
name: "test-trap-builder-tempfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-trap-builder-tempfile/"
description: "Test::Trap::Builder::TempFile – Capture strategies using File::Temp"
---

<p>Test::Trap::Builder::TempFile – Capture strategies using File::Temp</p> <h2>VERSION</h2>
<p>Version 0.3.5</p> <h2>DESCRIPTION</h2>
<p>This module by default provides a capture strategy based on File::Temp for the trap's output layers.</p>
<p>The import accepts a name (as a string; default <i>tempfile</i>) and options (as a hashref; by default empty), and registers a capture strategy with that name and a variant implementation based on the options.</p>
<p>Note that you may specify different strategies for each output layer on the trap.</p>
<p>See also Test::Trap (:stdout and :stderr) and Test::Trap::Builder (output_layer).</p> <h2>OPTIONS</h2>
<p>The following options are recognized:</p> <h3>preserve_io_layers</h3>
<p>A boolean, indicating whether to apply to the handles writing to and reading from the tempfile, the same perlio layers as are found on the to-be-trapped output handle.</p> <h3>io_layers</h3>
<p>A colon-separated string representing perlio layers to be applied to the handles writing to and reading from the tempfile.</p>
<p>If the <i>preserve_io_layers</i> option is set, these perlio layers will be applied on top of the original (preserved) perlio layers.</p> <h2>CAVEATS</h2>
<p>Using File::Temp, we need privileges to create tempfiles.</p>
<p>We need disk space for the output of every trap (it should clean up after the trap is sprung).</p>
<p>Disk access may be slow -- certainly compared to the in-memory files of PerlIO.</p>
<p>If the options specify (explicitly or via preserve on handles with) perlio custom layers, they may (or may not) fail to apply to the tempfile read and write handles.</p>
<p>Threads? No idea. It might even work correctly.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests directly to the author.</p> <h2>AUTHOR</h2>
<p>Eirik Berg Hanssen, &quot;&lt;ebhanssen@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2014 Eirik Berg Hanssen, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
