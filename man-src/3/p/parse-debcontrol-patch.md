---
title: "Parse::DebControl::Patch(3)"
name: "parse-debcontrol-patch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-debcontrol-patch/"
description: "Parse::DebControl::Patch – Easy OO parsing of debian patch file metadata (DEP3) data"
---

<p>Parse::DebControl::Patch – Easy OO parsing of debian patch file metadata (DEP3) data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::DebControl::Patch
    $parser = new Parse::DebControl::Patch;
    $data = $parser-&gt;parse_mem($control_data, $options);
    $data = $parser-&gt;parse_file('./debian/control', $options);
    $data = $parser-&gt;parse_web($url, $options);</code></pre><h2>DESCRIPTION</h2>
<pre>    The patch-file metadata specification (DEP3) diverts from the normal debian/control
    rules primarly of the &quot;free-form&quot; field specification. To handle this we most create
    an parser specifically for this format and hardcode these rules direclty into the code.
    As we will always only have one block of data, we will return the hashref directly
    instead of enclosing it into an array.
    The field B&lt;Forwarded&gt; is magic and will always exists in the out data, even if not specified
    in the indata. It can only have three values, I&lt;yes&gt;, I&lt;no&gt;, and I&lt;not-needed&gt;. If not specified
    it will have the value I&lt;yes&gt;.
</pre> <h2>COPYRIGHT</h2>
<p>Parse::DebControl is copyright 2003,2004 Jay Bonci &lt;jaybonci@cpan.org&gt;. Parse::DebControl::Patch is copyright 2009 Carl Fürstenberg &lt;azatoth@gmail.com&gt;. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
