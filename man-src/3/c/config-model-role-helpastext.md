---
title: "Config::Model::Role::HelpAsText(3)"
name: "config-model-role-helpastext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-helpastext/"
description: "Config::Model::Role::HelpAsText – Translate element help from pod to text"
---

<p>Config::Model::Role::HelpAsText – Translate element help from pod to text</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> $self-&gt;get_help_as_text( ... );</code></pre><h2>DESCRIPTION</h2>
<p>Role used to transform Config::Model help text or description from pod to text. The provided method should be used when the help text should be displayed on STDOUT.</p>
<p>This functionality is provided as a role because the interface to Pod::Text is not so easy.</p> <h2>METHODS</h2> <h3>get_help_as_text</h3>
<p>Calls &quot;get_help&quot; and transform the Pod output to text.</p> <h3>SEE ALSO</h3>
<p>Pod::Text, Pod::Simple</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
