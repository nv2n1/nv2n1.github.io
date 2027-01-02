---
title: "Badger::Rainbow(3)"
name: "badger-rainbow"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-rainbow/"
description: "Badger::Rainbow – colour functionality"
---

<p>Badger::Rainbow – colour functionality</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Rainbow ANSI =&gt; 'red green blue';
    print red("This is red");
    print green("This is green");
    print blue("This is blue");</code></pre><h2>DESCRIPTION</h2>
<p>This module implements colour-related functionality. It is currently only used for debugging purposes but may be extended in the future.</p> <h2>EXPORTABLE ITEMS</h2> <h3>ANSI_escape($code, $line1, $line2, ...)</h3>
<p>This function applies an ANSI escape code to each line of text, with the effect of colouring output on compatible terminals.</p>

<pre>    use Badger::Rainbow 'ANSI_escape';
    print ANSI_escape(31, 'Hello World');     # 31 is red
</pre> <h3>strip_ANSI_escapes($text)</h3>
<p>This function removes any ANSI escapes from the text passed as an argument.</p> <h3>ANSI</h3>
<p>This is an export hook which allows you to import subroutines which apply the correct ANSI escape codes to render text in colour on compatible terminals.</p>

<pre>    use Badger::Rainbox ANSI =&gt; 'red green blue';
    print red(&quot;This is red&quot;);
    print green(&quot;This is green&quot;);
    print blue(&quot;This is blue&quot;);
</pre>
<p>Available colours are: &quot;black&quot;, &quot;red&quot;, &quot;green&quot;, &quot;yellow&quot;, &quot;blue&quot;, &quot;magenta&quot;, &quot;cyan&quot;, &quot;white&quot; and &quot;grey&quot;. The &quot;bold&quot; and &quot;dark&quot; styles can also be specified.</p>

<pre>    use Badger::Rainbox ANSI =&gt; 'dark bold red green blue';
    print bold red &quot;Hello World\n&quot;;
    print dark blue &quot;Hello Badger\n&quot;;
</pre>
<p>Colours and styles can be specified as a single whitespace-delimited string or as a reference to a list of individual items.</p>

<pre>    use Badger::Rainbox ANSI =&gt; 'red green blue';
    use Badger::Rainbox ANSI =&gt; ['red', 'green', 'blue'];
</pre>
<p>All ANSI colours can be loaded by specifying &quot;all&quot;.</p>

<pre>    use Badger::Rainbox ANSI =&gt; 'all';
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
