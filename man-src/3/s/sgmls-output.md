---
title: "SGMLS::Output(3)"
name: "sgmls-output"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgmls-output/"
description: "SGMLS::Output – Stack-based Output Procedures"
---

<p>SGMLS::Output – Stack-based Output Procedures</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGMLS::Output;</code></pre><p>To print a string to the current output destination:</p><pre><code>  output($data);</code></pre><p>To push a new output level to the filehandle DATA:</p><pre><code>  push_output('handle',DATA);</code></pre><p>To push a new output level to the file "foo.data" (which will be opened and closed automatically):</p><pre><code>  push_output('file','foo.data');</code></pre><p>To push a new output level to a pipe to the shell command "sort":</p><pre><code>  push_output('pipe','sort');</code></pre><p>To push a new output level appending to the file "foo.data":</p><pre><code>  push_output('append','foo.data');</code></pre><p>To push a new output level to an empty string:</p><pre><code>  push_output('string');</code></pre><p>To push a new output level appending to the string "David is ":</p><pre><code>  push_output('string',"David is ");</code></pre><p>To push a new output level to The Great Beyond:</p><pre><code>  push_output('nul');</code></pre><p>To revert to the previous output level:</p><pre><code>  pop_output();</code></pre><p>To revert to the previous output level, returning the contents of an output string:</p><pre><code>  $data = pop_output();</code></pre><h2>DESCRIPTION</h2>
<p>This library allows redirectable, stack-based output to files, pipes, handles, strings, or nul. It is especially useful for packages like SGMLS, since handlers for individual <b>SGML</b> elements can temporarily change and restore the default output destination. It is also particularly useful for capturing the contents of an element (and its sub-elements) in a string.</p>
<p>Example:</p>

<pre>  sgmls('&lt;title&gt;', sub{ push_output('string'); });
  sgmls('&lt;/title&gt;', sub{ $title = pop_output(); });
</pre>
<p>In between, anything sent to <b>output</b> (such as CDATA) will be accumulated in the string returned from <b></b><b>pop_output()</b><b></b>.</p>
<p>Example:</p>

<pre>  sgmls('&lt;tei.header&gt;', sub { push_output('nul'); });
  sgmls('&lt;/tei.header&gt;', sub { pop_output(); });
</pre>
<p>All output will be ignored until the header has finished.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright 1994 and 1995 by David Megginson, &quot;dmeggins@aix1.uottawa.ca&quot;. Distributed under the terms of the Gnu General Public License (version 2, 1991) -- see the file &quot;COPYING&quot; which is included in the <b>SGMLS.pm</b> distribution.</p> <h2>SEE ALSO:</h2>
<p>SGMLS.</p>
