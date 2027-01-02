---
title: "Test::Trap::Builder::PerlIO(3)"
name: "test-trap-builder-perlio"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-trap-builder-perlio/"
description: "Test::Trap::Builder::PerlIO – Capture strategy using PerlIO::scalar"
---

<p>Test::Trap::Builder::PerlIO – Capture strategy using PerlIO::scalar</p> <h2>VERSION</h2>
<p>Version 0.3.5</p> <h2>DESCRIPTION</h2>
<p>This module provides a capture strategy <i>perlio</i>, based on PerlIO::scalar, for the trap's output layers. Note that you may specify different strategies for each output layer on the trap.</p>
<p>See also Test::Trap (:stdout and :stderr) and Test::Trap::Builder (output_layer).</p> <h2>CAVEATS</h2>
<p>These layers use in-memory files, and so will not (indeed cannot) trap output from forked-off processes -- including <b>system()</b> calls.</p>
<p>Threads? No idea. It might even work correctly.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests directly to the author.</p> <h2>AUTHOR</h2>
<p>Eirik Berg Hanssen, &quot;&lt;ebhanssen@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2014 Eirik Berg Hanssen, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
