---
title: "Dist::Zilla::Chrome::Test(3)"
name: "dist-zilla-chrome-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-chrome-test/"
description: "Dist::Zilla::Chrome::Test – the chrome used by Dist::Zilla::Tester"
---

<p>Dist::Zilla::Chrome::Test – the chrome used by Dist::Zilla::Tester</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>response_for</h3>
<p>The response_for attribute (which exists only in the Test chrome) is a hashref that lets you specify the answer to questions asked by &quot;prompt_str&quot; or &quot;prompt_yn&quot;. The key is the prompt string. If the value is a string, it is returned every time that question is asked. If the value is an arrayref, the first element is shifted off and returned every time the question is asked. If the arrayref is empty (or the prompt is not listed in the hash), the default answer (if any) is returned.</p>
<p>Since you can't pass arguments to the Chrome constructor, response_for is initialized to an empty hash, and you can add entries after construction with the &quot;set_response_for&quot; method:</p>

<pre>  $chrome-&gt;set_response_for($prompt =&gt; $response);
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
