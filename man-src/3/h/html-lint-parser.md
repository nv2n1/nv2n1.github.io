---
title: "HTML::Lint::Parser(3)"
name: "html-lint-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-lint-parser/"
description: "HTML::Lint::Parser – Parser for HTML::Lint. No user-serviceable parts inside."
---

<p>HTML::Lint::Parser – Parser for HTML::Lint. No user-serviceable parts inside.</p> <h2>VERSION</h2>
<p>Version 2.32</p> <h2>SYNOPSIS</h2>
<pre><code>See HTML::Lint for all the gory details.</code></pre><h2>METHODS</h2> <h3>new( $gripe )</h3>
<p>Constructor for the main parsing object. The <i></i><i>$gripe</i><i></i> argument is a coderef to a function that can handle errors from the parser. It is only ever (so far) &quot;HTML::Lint::gripe()&quot;.</p> <h3>$parser-&gt;gripe( $errorcode, [ arg1=&gt;val1, ...] )</h3>
<p>Calls the passed-in gripe function.</p>
<p>If a given directive has been set to turn off a given message, then the parent gripe never gets called.</p>
