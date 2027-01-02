---
title: "ExtUtils::Builder::Util(3)"
name: "extutils-builder-util"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-util/"
description: "ExtUtils::Builder::Util – Utility functions for ExtUtils::Builder"
---

<p>ExtUtils::Builder::Util – Utility functions for ExtUtils::Builder</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>DESCRIPTION</h2>
<p>This is a module containing some helper functions for ExtUtils::Builder.</p> <h2>FUNCTIONS</h2> <h3>function(%arguments)</h3>
<p>This is a shorthand for calling ExtUtils::Builder::Action::Function's contructor.</p> <h3>command(%arguments)</h3>
<p>This is a shorthand for calling ExtUtils::Builder::Action::Code's contructor.</p> <h3>code(@command)</h3>
<p>This is a shorthand for calling ExtUtils::Builder::Action::Code's contructor, with @command passed as its &quot;command&quot; argument.</p> <h3>glob_to_regex($glob)</h3>
<p>This translates a unix glob expression (e.g. &quot;*.txt&quot;) to a regex.</p> <h3>unix_to_native_path($path)</h3>
<p>This converts a unix path to a native path.</p> <h3>native_to_unix_path($path)</h3>
<p>This converts a native path to a unix path.</p> <h3>get_perl(%options)</h3>
<p>This function takes a hash with various (optional) keys:</p>
<dl> 
<dt>•</dt> 
<dd>config <p>An ExtUtils::Config (compatible) object.</p> </dd>
</dl> <h3>require_module($module)</h3>
<p>Dynamically require a module.</p> <h3>split_like_shell($string)</h3>
<p>This function splits a string the same way as the local platform does.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
