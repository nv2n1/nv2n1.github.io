---
title: "Class::Unload(3)"
name: "class-unload"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-unload/"
description: "Class::Unload – Unload a class"
---

<p>Class::Unload – Unload a class</p> <h2>VERSION</h2>
<p>version 0.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::Unload;
    use Class::Inspector;
    use Some::Class;
    Class::Unload-&gt;unload( 'Some::Class' );
    Class::Inspector-&gt;loaded( 'Some::Class' ); # Returns false
    require Some::Class; # Reloads the class</code></pre><h2>METHODS</h2> <h3>unload $class</h3>
<p>Unloads the given class by clearing out its symbol table and removing it from %INC. If it's a Moose class, the metaclass is also removed.</p> <h2>SEE ALSO</h2>
<p>Class::Inspector</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Matt S. Trout, James Mastros and Uri Guttman for various tips and pointers.</p> <h2>AUTHOR</h2>
<p>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Dagfinn Ilmari Mannsåker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
