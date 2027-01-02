---
title: "timew-annotate(1)"
name: "timew-annotate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-annotate/"
description: "timew-annotate – add an annotation to intervals"
---

<p>timew-annotate – add an annotation to intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew annotate [&lt;id&gt;...] &lt;annotation&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'annotate' command is used to add an annotation to an interval.</p>
<p>See the 'summary' command on how to display the <i>&lt;id&gt;</i> and <i>&lt;annotation&gt;</i> of an interval.</p> <h2>EXAMPLES</h2>
<p><b>Annotate a single interval</b></p> <p>Call the command with an <i>id</i> and the <i>annotation</i>:</p>
 <pre>$ timew annotate @2 'Lorem ipsum'
Annotated @2 with &quot;Lorem ipsum&quot;</pre> <p><b>Remove an annotation</b></p> <p>Annotating an interval with an empty string removes the annotation:</p>
 <pre>$ timew annotate @1 ''
Removed annotation from @1</pre> <p><b>Annotate multiple intervals</b></p> <p>You can annotate multiple intervals with the same <i>annotation</i> at once, by specifying their ids:</p>
 <pre>$ timew annotate @2 @10 @23 'Lorem ipsum'
Annotated @1 with &quot;Lorem ipsum&quot;
Annotated @10 with &quot;Lorem ipsum&quot;
Annotated @23 with &quot;Lorem ipsum&quot;</pre> <p><b>Annotate the current open interval</b></p> <p>If there is active time tracking, you can omit the ID when you want to add an annotation to the current open interval:</p>
 <pre>$ timew start foo
...
$ timew annotate bar
Annotated @1 with &quot;bar&quot;</pre> <p>This results in the current interval having tag 'foo' and annotation 'bar'.</p> <h2>BUGS &amp; LIMITATIONS</h2>
<p>The summary command truncates annotations longer than 15 characters. To display longer annotations, one can use the 'export' command, or a custom report.</p>
<p>Currently, the annotation command picks the last token from the command line and uses it as annotation. I.e. using no quotes in an annotation command like</p>
 <pre>$ timew annotate @1 lorem ipsum</pre> <p>will result in interval @1 having only 'ipsum' as its annotation. Use quotes to avoid this.</p> <h2>SEE ALSO</h2>
<p><b>timew-export</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1)</p>
