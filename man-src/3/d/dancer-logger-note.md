---
title: "Dancer::Logger::Note(3)"
name: "dancer-logger-note"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger-note/"
description: "Dancer::Logger::Note – Test::More note() logging engine for Dancer"
---

<p>Dancer::Logger::Note – Test::More note() logging engine for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2>
<p>This logging engine uses Test::More's <b>note()</b> to output as TAP comments.</p>
<p>This is very useful in case you're writing a test and want to have logging messages as part of your TAP.</p>
<p>&quot;Like diag(), except the message will not be seen when the test is run in a harness. It will only be visible in the verbose TAP stream.&quot; -- Test::More.</p> <h2>METHODS</h2> <h3>init</h3>
<p>This method is called when &quot;-&gt;new()&quot; is called. It just loads Test::More lazily.</p> <h3>_log</h3>
<p>Use Test::More's <b>note()</b> to output the log message.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
