---
title: "ExtUtils::Builder::Planner::Extension(3)"
name: "extutils-builder-planner-extension"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-planner-extension/"
description: "ExtUtils::Builder::Planner::Extension – a base class for Planner extensions"
---

<p>ExtUtils::Builder::Planner::Extension – a base class for Planner extensions</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>METHODS</h2> <h3>add_delegate($planner, $as, $make_node)</h3>
<p>This adds a delegate function to $planner with name $as. The function must return zero or more node objects that will be added to the plan.</p> <h3>add_helper($helper, $as, $sub)</h3>
<p>This adds a helper function to $planner with name &lt;$as&gt;. It will return whatever $sub returns, but will not affect the build tree in any way.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
