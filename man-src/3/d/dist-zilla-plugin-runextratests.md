---
title: "Dist::Zilla::Plugin::RunExtraTests(3)"
name: "dist-zilla-plugin-runextratests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-runextratests/"
description: "Dist::Zilla::Plugin::RunExtraTests – support running xt tests via dzil test"
---

<p>Dist::Zilla::Plugin::RunExtraTests – support running xt tests via dzil test</p> <h2>VERSION</h2>
<p>version 0.029</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [RunExtraTests]</code></pre><h2>DESCRIPTION</h2>
<p>Runs <i>xt</i> tests when the test phase is run (e.g. &quot;dzil test&quot;, &quot;dzil release&quot; etc). <i>xt/release</i>, <i>xt/author</i>, and <i>xt/smoke</i> will be tested based on the values of the appropriate environment variables (&quot;RELEASE_TESTING&quot;, &quot;AUTHOR_TESTING&quot;, and &quot;AUTOMATED_TESTING&quot;), which are set by &quot;dzil test&quot;. Additionally, all other <i>xt</i> files and directories will always be run.</p>
<p>If &quot;RunExtraTests&quot; is listed after one of the normal test-running plugins (e.g. &quot;MakeMaker&quot; or &quot;ModuleBuild&quot;), then the dist will not be rebuilt between running the normal tests and the extra tests.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Dist::Zilla</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
