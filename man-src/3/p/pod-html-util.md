---
title: "Pod::Html::Util(3)"
name: "pod-html-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-html-util/"
description: "Pod::Html::Util – helper functions for Pod-Html"
---

<p>Pod::Html::Util – helper functions for Pod-Html</p> <h2>SUBROUTINES</h2>
<p><b>Note:</b> While these functions are importable on request from <i>Pod::Html::Util</i>, they are specifically intended for use within (a) the <i>Pod-Html</i> distribution (modules and test programs) shipped as part of the Perl 5 core and (b) other parts of the core such as the <i>installhtml</i> program. These functions may be modified or relocated within the core distribution -- or removed entirely therefrom -- as the core's needs evolve. Hence, you should not rely on these functions in situations other than those just described.</p> <h3>process_command_line()</h3>
<p>Process command-line switches (options). Returns a reference to a hash. Will provide usage message if &quot;--help&quot; switch is present or if parameters are invalid.</p>
<p>Calling this subroutine may modify @ARGV.</p> <h3>usage()</h3>
<p>Display customary Pod::Html usage information on STDERR.</p> <h3>unixify()</h3>
<p>Ensure that <i>Pod::Html</i>'s internals and tests handle paths consistently across Unix, Windows and VMS.</p> <h3>relativize_url()</h3>
<p>Convert an absolute URL to one relative to a base URL. Assumes both end in a filename.</p> <h3>html_escape()</h3>
<p>Make text safe for HTML.</p> <h3>htmlify()</h3>
<pre>    htmlify($heading);
</pre>
<p>Converts a pod section specification to a suitable section specification for HTML. Note that we keep spaces and special characters except &quot;&quot;, ?&quot; (Netscape problem) and the hyphen (writer's problem...).</p> <h3>anchorify()</h3>
<pre>    anchorify(@heading);
</pre>
<p>Similar to htmlify(), but turns non-alphanumerics into underscores. Note that anchorify() is not exported by default.</p> <h3>trim_leading_whitespace()</h3>
<p>Remove any level of indentation (spaces or tabs) from each code block consistently. Adapted from: https://metacpan.org/source/HAARG/MetaCPAN-Pod-XHTML-0.002001/lib/Pod/Simple/Role/StripVerbatimIndent.pm</p>
