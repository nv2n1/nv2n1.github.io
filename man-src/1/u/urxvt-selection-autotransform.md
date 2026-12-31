---

title: "urxvt-selection-autotransform(1)"
name: "urxvt-selection-autotransform"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-selection-autotransform/"
description: "selection-autotransform – automatically transform select text"
---

<p>selection-autotransform – automatically transform select text</p> <h2>DESCRIPTION</h2>
<p>This selection allows you to do automatic transforms on a selection whenever a selection is made.</p>
<p>It works by specifying perl snippets (most useful is a single &quot;s///&quot; operator) that modify $_ as resources:</p>

<pre>   URxvt.selection-autotransform.0: transform
   URxvt.selection-autotransform.1: transform
   ...
</pre>
<p>For example, the following will transform selections of the form &quot;filename:number&quot;, often seen in compiler messages, into vi +$filename $word:</p>

<pre>   URxvt.selection-autotransform.0: s/^([^:[:space:]]+):(\\d+):?$/vi +$2 \\Q$1\\E\\x0d/
</pre>
<p>And this example matches the same,but replaces it with vi-commands you can paste directly into your (vi :) editor:</p>

<pre>   URxvt.selection-autotransform.0: s/^([^:[:space:]]+(\\d+):?$/:e \\Q$1\\E\\x0d:$2\\x0d/
</pre>
<p>Of course, this can be modified to suit your needs and your editor :)</p>
<p>To expand the example above to typical perl error messages (&quot;XXX at FILENAME line YYY.&quot;), you need a slightly more elaborate solution:</p>

<pre>   URxvt.selection.pattern-0: ( at .*? line \\d+[,.])
   URxvt.selection-autotransform.0: s/^ at (.*?) line (\\d+)[,.]$/:e \\Q$1\E\\x0d:$2\\x0d/
</pre>
<p>The first line tells the selection code to treat the unchanging part of every error message as a selection pattern, and the second line transforms the message into vi commands to load the file.</p>
