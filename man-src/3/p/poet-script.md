---
title: "Poet::Script(3)"
name: "poet-script"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-script/"
description: "Poet::Script – Intialize Poet for a script"
---

<p>Poet::Script -- Intialize Poet for a script</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw($cache $conf $poet $log :file);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to initialize Poet for a script. It does the following:</p>
<ul> <li>Determines the environment root by looking upwards from the directory of the current script until it finds the Poet marker file (&quot;.poet_root&quot;).</li> <li>Reads and parses configuration files.</li> <li>Shifts the &quot;lib/&quot; subdirectory of the environment root onto @INC.</li> <li>Imports the specified <i>quick vars</i> and utility sets into the current package - see Poet::Import.</li>
</ul> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
