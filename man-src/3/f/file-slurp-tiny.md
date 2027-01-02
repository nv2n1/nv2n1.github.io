---
title: "File::Slurp::Tiny(3)"
name: "file-slurp-tiny"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-slurp-tiny/"
description: "File::Slurp::Tiny – A simple, sane and efficient file slurper [DISCOURAGED]"
---

<p>File::Slurp::Tiny – A simple, sane and efficient file slurper [DISCOURAGED]</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Slurp::Tiny 'read_file';
 my $content = read_file($filename);</code></pre><h2>DISCOURAGED</h2>
<p><b>This module is discouraged in favor of File::Slurper</b>. While a useful experiment, it turned out to be both too similar to File::Slurp (still containing most problematic features of File::Slurp's interface) and yet not similar enough to be a true drop-in replacement.</p>
<p>Bugs will still be fixed, but new features will probably not be added.</p> <h2>DESCRIPTION</h2>
<p>This module provides functions for fast and correct slurping and spewing. All functions are optionally exported.</p> <h2>FUNCTIONS</h2> <h3>read_file($filename, %options)</h3>
<p>Reads file $filename into a scalar. By default it returns this scalar. Can optionally take these named arguments:</p>
<ul> <li>binmode <p>Set the layers to read the file with. The default will be something sensible on your platform.</p> </li> <li>buf_ref <p>Pass a reference to a scalar to read the file into, instead of returning it by value. This has performance benefits.</p> </li> <li>scalar_ref <p>If set to true, &quot;read_file&quot; will return a reference to a scalar containing the file content.</p> </li>
</ul> <h3>read_lines($filename, %options)</h3>
<p>Reads file $filename into a list/array. By default it returns this list. Can optionally take these named arguments:</p>
<ul> <li>binmode <p>Set the layers to read the file with. The default will be something sensible on your platform.</p> </li> <li>array_ref <p>Pass a reference to an array to read the lines into, instead of returning them by value. This has performance benefits.</p> </li> <li>chomp <p>&quot;chomp&quot; the lines.</p> </li>
</ul> <h3>write_file($filename, $content, %options)</h3>
<p>Open $filename, and write $content to it. Can optionally take this named argument:</p>
<dl> 
<dt>•</dt> 
<dd>binmode <p>Set the layers to write the file with. The default will be something sensible on your platform.</p> </dd>
</dl> <h3>read_dir($dirname, %options)</h3>
<p>Open &quot;dirname&quot; and return all entries except &quot;.&quot; and &quot;..&quot;. Can optionally take this named argument:</p>
<dl> 
<dt>•</dt> 
<dd>prefix <p>This will prepend $dir to the entries</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Path::Tiny <p>A minimalistic abstraction not only around</p> </li> <li>File::Slurp <p>Another file slurping tool.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
