---
title: "ExtUtils::Builder::Action::Composite(3)"
name: "extutils-builder-action-composite"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-action-composite/"
description: "ExtUtils::Builder::Action::Composite – A base role for composite action classes"
---

<p>ExtUtils::Builder::Action::Composite – A base role for composite action classes</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>DESCRIPTION</h2>
<p>This is a base-role for all composite action classes</p> <h2>METHODS</h2> <h3>preference</h3>
<p>This will prefer handling methods in the following order: flatten, execute, command, code</p> <h3>execute</h3>
<p>Execute all actions in this collection.</p> <h3>to_command</h3>
<p>This returns the list commands of all actions in the collection.</p> <h3>to_code</h3>
<p>This returns the list of evaluatable strings of all actions in the collection.</p> <h3>preference</h3>
<p>This will prefer handling methods in the following order: flatten, execute, command, code</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
