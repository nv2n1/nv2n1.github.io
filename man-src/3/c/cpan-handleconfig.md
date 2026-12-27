---
title: "CPAN::HandleConfig(3)"
name: "cpan-handleconfig"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-handleconfig/"
description: "CPAN::HandleConfig – internal configuration handling for CPAN.pm"
---

<p>CPAN::HandleConfig – internal configuration handling for CPAN.pm</p> <h3>&quot;CLASS-&gt;safe_quote ITEM&quot;</h3>
<p>Quotes an item to become safe against spaces in shell interpolation. An item is enclosed in double quotes if:</p>

<pre>  - the item contains spaces in the middle
  - the item does not start with a quote
</pre>
<p>This happens to avoid shell interpolation problems when whitespace is present in directory names.</p>
<p>This method uses &quot;commands_quote&quot; to determine the correct quote. If &quot;commands_quote&quot; is a space, no quoting will take place.</p>
<p>if it starts and ends with the same quote character: leave it as it is</p>
<p>if it contains no whitespace: leave it as it is</p>
<p>if it contains whitespace, then</p>
<p>if it contains quotes: better leave it as it is</p>
<p>else: quote it with the correct quote type for the box we're on</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
