---
title: "Pod::Weaver::Section::Collect(3)"
name: "pod-weaver-section-collect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-collect/"
description: "Pod::Weaver::Section::Collect – a section that gathers up specific commands"
---

<p>Pod::Weaver::Section::Collect – a section that gathers up specific commands</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>Given the configuration:</p>

<pre>  [Collect / METHODS]
  command = method
</pre>
<p>This plugin will start off by gathering and nesting any &quot;=method&quot; commands found in the &quot;pod_document&quot;. Those commands, along with their nestable content, will be collected under a &quot;=head1 METHODS&quot; header and placed in the correct location in the output stream. Their order will be preserved as it was in the source document.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>command</h3>
<p>The command that will be collected (e.g. &quot;attr&quot; or &quot;method&quot;). (required)</p> <h3>new_command</h3>
<p>The command to be used in the output instead of the collected command. (default: &quot;head2&quot;)</p> <h3>header_command</h3>
<p>The section command for the section to be added. (default: &quot;head1&quot;)</p> <h3>header</h3>
<p>The title of the section to be added. (default: the plugin name)</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
