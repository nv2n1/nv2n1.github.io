---
title: "pod2projdocs(1)"
name: "pod2projdocs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2projdocs/"
description: "pod2projdocs – generates CPAN like project documents from pod."
---

<p>pod2projdocs – generates CPAN like project documents from pod.</p> <h2>SYNOPSIS</h2>
<p>pod2projdocs [options]</p><pre><code> Options:
    -help         display this help and exist
    -out          directory path that you want to generate documents into
    -lib          your project's library-root-directory path
    -title        your project's title
    -desc         your project's description
    -noindex      don't create index for all generated pages
    -forcegen     generate documents each time, ignoring last modified timestamp
    -nosourcecode suppress inclusion of the original source code in the generated output
    -lang         set this language as xml:lang (default 'en')
    -except       the files matches this regex won't be parsed
 You can set each option with their first character,
 for example, you can write -o instead of -out.
 And you can generate documents from multiple library directories.
  pod2projdocs -o /path/to/outputdir -l /path/to/lib1 -l /path/to/lib2</code></pre><h2>DESCRIPTION</h2>
<p>generates CPAN like project documents from pod.</p> <h2>SEE ALSO</h2>
<p>Pod::ProjectDocs</p> <h2>AUTHORS</h2>
<dl> 
<dt>Lyo Kato &lt;lyo.kato@gmail.com&gt;</dt> 
 
<dt>Martin Gruner &lt;https://github.com/mgruner&gt; (current maintainer)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>© 2005 by Lyo Kato</dt> 
 
<dt>© 2018 by Martin Gruner</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
