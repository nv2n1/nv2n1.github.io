---
title: "Mail::SpamAssassin::Pyzor::Digest::StripHtml(3)"
name: "mail-spamassassin-pyzor-digest-striphtml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-pyzor-digest-striphtml/"
description: "Mail::SpamAssassin::Pyzor::Digest::StripHtml – Pyzor HTML-stripping module"
---

<p>Mail::SpamAssassin::Pyzor::Digest::StripHtml – Pyzor HTML-stripping module</p> <h2>SYNOPSIS</h2>
<pre><code>    my $stripped = Mail::SpamAssassin::Pyzor::Digest::StripHtml::strip($html);</code></pre><h2>DESCRIPTION</h2>
<p>This module attempts to duplicate pyzor's HTML-stripping logic.</p> <h2>ACCURACY</h2>
<p>This library cannot achieve 100%, bug-for-bug parity with pyzor because to do so would require duplicating Python's own HTML parsing library. Since that library's output has changed over time, and those changes in turn affect pyzor, it's literally impossible to arrive at a single, fully-compatible reimplementation.</p>
<p>That said, all known divergences between pyzor and this library involve invalid HTML as input.</p>
<p>Please open bug reports for any divergences you identify, particularly if the input is valid HTML.</p> <h2>FUNCTIONS</h2> <h3>$stripped = strip( $HTML )</h3>
<p>Give it some HTML, and it'll give back the stripped text.</p>
<p>In <b>general</b>, the stripping consists of removing tags as well as &quot;&lt;script&gt;&quot; and &quot;&lt;style&gt;&quot; elements; however, it also removes HTML entities.</p>
<p>This tries very hard to duplicate pyzor's behavior with invalid HTML.</p>
