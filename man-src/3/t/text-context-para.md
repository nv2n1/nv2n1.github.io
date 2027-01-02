---
title: "Text::Context::Para(3)"
name: "text-context-para"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-context-para/"
description: "Text::Context::Para – A paragraph in context"
---

<p>Text::Context::Para – A paragraph in context</p> <h2>DESCRIPTION</h2>
<p>This is a paragraph being used by Text::Context.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>        my $para = Text::Context::Para-&gt;new($content, $order);
</pre> <h2>METHODS</h2> <h3>best_keywords / slim</h3> <h3>as_text / marked_up</h3>
<p>You can override DEFAULT_START_TAG and DEFAULT_END_TAG. These default to &lt;span class=&quot;quoted&quot;&gt; and &lt;/span&gt;</p>
