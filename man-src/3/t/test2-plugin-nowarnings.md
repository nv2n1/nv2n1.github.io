---
title: "Test2::Plugin::NoWarnings(3)"
name: "test2-plugin-nowarnings"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-nowarnings/"
description: "Test2::Plugin::NoWarnings – Fail if tests warn"
---

<p>Test2::Plugin::NoWarnings – Fail if tests warn</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test2::Plugin::NoWarnings;
    ...;</code></pre><h2>DESCRIPTION</h2>
<p>Loading this plugin causes your tests to fail if there any warnings while they run. Each warning generates a new failing test and the warning content is outputted via &quot;diag&quot;.</p>
<p>This module uses $SIG{__WARN__}, so if the code you're testing sets this, then this module will stop working.</p> <h2>ECHOING WARNINGS</h2>
<p>By default, this module suppresses the warning itself so it does not go to &quot;STDERR&quot;. If you'd like to also have the warning go to &quot;STDERR&quot; untouched, you can ask for this with the &quot;echo&quot; import argument:</p>

<pre>    use Test2::Plugin::NoWarnings echo =&gt; 1;
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Test2-Plugin-NoWarnings/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Plugin-NoWarnings can be found at &lt;https://github.com/houseabsolute/Test2-Plugin-NoWarnings&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Michael Alan Dorman &lt;mdorman@ironicdesign.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
