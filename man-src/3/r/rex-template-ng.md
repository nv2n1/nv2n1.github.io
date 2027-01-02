---
title: "Rex::Template::NG(3)"
name: "rex-template-ng"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-template-ng/"
description: "Rex::Template::NG – simple template engine (replacing Rex::Template)"
---

<p>Rex::Template::NG – simple template engine (replacing Rex::Template)</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Template::NG;
 my $template = Rex::Template-&gt;new;
 print $template-&gt;parse($content, \%template_vars);
 print $template-&gt;parse($content, @template_vars);</code></pre><h2>DESCRIPTION</h2>
<p>This is intended as a replacement of the original Rex::Template, therefore its interface and syntax are identical. The main differences are:</p>
<ul> <li>produces &quot;more correct&quot; output in case when comping is required</li> <li>gives better diagnostics in case of errors</li>
</ul>
<p>It is recommended to use this module instead of Rex::Template.</p> <h2>DIAGNOSTICS</h2>
<p>It prints the whole template as &quot;INFO&quot; level messages, and then a message about the problem with its context and line number (e.g. <i>&quot;Unknown variable name </i><i>$var</i><i> on code line: ... line: ...&quot;</i>).</p>
