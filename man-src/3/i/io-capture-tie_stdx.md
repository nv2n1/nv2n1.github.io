---
title: "IO::Capture::Tie_STDx(3)"
name: "io-capture-tie_stdx"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-capture-tie_stdx/"
description: "IO::Capture::Tie_STDx – tie STDOUT or STDERR;"
---

<p>IO::Capture::Tie_STDx -- tie STDOUT or STDERR;</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Capture::Tie_STDx;
    tie  *STDOUT, "IO::Capture::Tie_STDx";
    @$messages = &lt;STDOUT&gt;;
    untie *STDOUT;</code></pre><h2>DESCRIPTION</h2>
<p>The module &quot;IO::Capture::Tie_STDx&quot; is a small utility module for use by &quot;IO::Capture&quot; derived modules. See IO::Capture::Overview It is used to tie STDOUT or STDERR.</p>
