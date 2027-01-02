---
title: "RunApp::Template(3)"
name: "runapp-template"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runapp-template/"
description: "RunApp::Template – Base class for RunApp template service"
---

<p>RunApp::Template – Base class for RunApp template service</p> <h2>SYNOPSIS</h2>
<pre><code>  my $cron = RunApp::Template-&gt;new(
    file =&gt; "file to be generated",
    source =&gt; "template file",
    .. other params, passed to template ..
  );</code></pre><h2>DESCRIPTION</h2>
<p>The class allows inherited classes to use Template, and will use the DATA section of the subclass as default template if not otherwise specified.</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p>
<p>Refactored from works by Leon Brocard &lt;acme@astray.com&gt; and Tom Insam &lt;tinsam@fotango.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-5, Fotango Ltd.</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
