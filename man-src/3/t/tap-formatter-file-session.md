---
title: "TAP::Formatter::File::Session(3)"
name: "tap-formatter-file-session"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-file-session/"
description: "TAP::Formatter::File::Session – Harness output delegate for file output"
---

<p>TAP::Formatter::File::Session – Harness output delegate for file output</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This provides file orientated output formatting for TAP::Harness. It is particularly important when running with parallel tests, as it ensures that test results are not interleaved, even when run verbosely.</p> <h2>METHODS</h2> <h3>result</h3>
<p>Stores results for later output, all together.</p> <h3>close_test</h3>
<p>When the test file finishes, outputs the summary, together.</p>
