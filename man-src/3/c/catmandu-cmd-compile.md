---
title: "Catmandu::Cmd::compile(3)"
name: "catmandu-cmd-compile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cmd-compile/"
description: "Catmandu::Cmd::compile – compile a Fix into Perl (for debugging)"
---

<p>Catmandu::Cmd::compile – compile a Fix into Perl (for debugging)</p> <h2>EXAMPLES</h2>
<pre>  catmandu compile &lt;FILE&gt;|&lt;FIX&gt; [&lt;FILE&gt;|&lt;FIX&gt; [...]]
  catmandu compile 'add_field(foo,bar.$append)' | perltidy -utf8 -npro -st -se
</pre>
