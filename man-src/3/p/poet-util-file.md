---
title: "Poet::Util::File(3)"
name: "poet-util-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-util-file/"
description: "Poet::Util::File – File utilities"
---

<p>Poet::Util::File – File utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw(:file);
    # In a module...
    use Poet qw(:file);
    # In a component...
    &lt;%class&gt;
    use Poet qw(:file);
    &lt;/%class&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This group of utilities includes</p>
<dl> 
<dt>basename, dirname</dt> 
<dd>From File::Basename.</dd> 
<dt>mkpath, make_path, rmtree, remove_tree</dt> 
<dd>From File::Path.</dd> 
<dt>read_file, write_file, read_dir</dt> 
<dd>From File::Slurp.</dd> 
<dt>abs2rel canonpath catdir catfile rel2abs</dt> 
<dd>From File::Spec::Functions.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
