---
title: "IO::File::WithFilename(3)"
name: "io-file-withfilename"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-file-withfilename/"
description: "IO::File::WithFilename – filehandles that know their origin"
---

<p>IO::File::WithFilename – filehandles that know their origin</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::File::WithFilename;
    my $fh = IO::File::WithFilename-&gt;new('../movies/kin-dza-dza.ogg', O_RDONLY);
    print $fh-&gt;filename, "\n";
    print "$fh\n"; # same as above</code></pre><h2>DESCRIPTION</h2>
<p>This module does everything that &quot;IO::File&quot; does, but implements &quot;filename&quot; method, that &quot;File::Temp&quot; objects have. It lets you write the code that is ignorant of what classes of objects it works with.</p>
<p>If you want to check if it is safe to call &quot;filename&quot; method, you are recommended to call &quot;can&quot; method rather than to check an object's inheritance:</p>

<pre>    print $obj-&gt;filename, &quot;\n&quot; if eval { $obj-&gt;can('filename') };
</pre> <h3>EXPORT</h3>
<p>Same as &quot;IO::File&quot;, i. e. &quot;O_XXX&quot; constants from the &quot;Fcntl&quot; module (if this module is available).</p> <h2>SEE ALSO</h2>
<p>IO::File, File::Temp</p> <h2>AUTHOR</h2>
<p>Ivan Fomichev, &lt;ifomichev@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Ivan Fomichev</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
