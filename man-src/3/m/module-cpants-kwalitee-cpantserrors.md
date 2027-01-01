---
title: "Module::CPANTS::Kwalitee::CpantsErrors(3)"
name: "module-cpants-kwalitee-cpantserrors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-cpantserrors/"
description: "Module::CPANTS::Kwalitee::CpantsErrors – Check for CPANTS testing errors"
---

<p>Module::CPANTS::Kwalitee::CpantsErrors – Check for CPANTS testing errors</p> <h2>SYNOPSIS</h2>
<pre><code>Checks if something strange happened during testing</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 1000.</p>
<p><i>analyse</i></p>
<p>Uses &quot;IO::Capture::Stdout&quot; to check for any strange things that might happen during testing</p>
<p><i>kwalitee_indicators</i></p>
<p>Returns the Kwalitee Indicators data structure.</p> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2006, 2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
