---
title: "SGMLS::Refs(3)"
name: "sgmls-refs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgmls-refs/"
description: "SGMLS::Refs – Forward reference handling"
---

<p>SGMLS::Refs – Forward reference handling</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGMLS::Refs;</code></pre><p>To create a new reference-manager object using the file "foo.refs":</p><pre><code>  my $refs = new SGMLS::Refs("foo.refs");</code></pre><p>To create a new reference-manager object using the file "foo.refs" and logging changes to the file "foo.log":</p><pre><code>  my $refs = new SGMLS::Refs("foo.refs","foo.log");</code></pre><p>To record a reference:</p><pre><code>  $refs-&gt;put("document title",$title);</code></pre><p>To retrieve a reference:</p><pre><code>  $title = $refs-&gt;get("document title");</code></pre><p>To return the number of references changed since the last run:</p><pre><code>  $num = $refs-&gt;changed;</code></pre><p>To print a LaTeX-like warning if any references have changed:</p><pre><code>  $refs-&gt;warn;</code></pre><h2>DESCRIPTION</h2>
<p>This library can be used together with the <b>SGMLS</b> package to keep track of forward references from one run to another, like the <b>LaTeX</b> &quot;.aux&quot; files. Each reference manager is an object which reads and then rewrites a file of perl source, with the file name provided by the caller.</p>
<p>Example:</p>

<pre>  # Start up the reference manager before the parse.
  sgml('start', sub { $refs = new SGMLS::Refs(&quot;foo.refs&quot;); });
  # Warn about any changed references at the end.
  sgml('end', sub { $refs-&gt;warn; });
  # Look up the title from the last parse, if available.
  sgml('&lt;div&gt;', sub { 
    my $element = shift;
    my $id = $element-&gt;attribute(ID)-&gt;value;
    my $title = $refs-&gt;get(&quot;title:$id&quot;) || &quot;[no title available]&quot;;
    $current_div_id = $id;
    output &quot;\\section{$title}\n\n&quot;;
  });
  # Save the title for the next parse.
  sgml('&lt;head&gt;', sub { push_output('string'); });
  sgml('&lt;/head&gt;', sub {
    my $title = pop_output();
    my $id = $current_div_id;
    $refs-&gt;put(&quot;title:$id&quot;,$title);
  });
</pre> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright 1994 and 1995 by David Megginson, &quot;dmeggins@aix1.uottawa.ca&quot;. Distributed under the terms of the Gnu General Public License (version 2, 1991) -- see the file &quot;COPYING&quot; which is included in the <b>SGMLS.pm</b> distribution.</p> <h2>SEE ALSO:</h2>
<p>SGMLS, SGMLS::Output.</p>
