---
title: "HTML::FormFu::Deflator::PathClassFile(3)"
name: "html-formfu-deflator-pathclassfile"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator-pathclassfile/"
description: "HTML::FormFu::Deflator::PathClassFile – Deflator for Path::Class::File objects"
---

<p>HTML::FormFu::Deflator::PathClassFile – Deflator for Path::Class::File objects</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $form-&gt;deflator( PathClassFile =&gt; 'file' )
        -&gt;relative( 'root' );
    ---
    elements:
        - type: Text
          deflator:
              - type: PathClassFile
                relative: root</code></pre><h2>DESCRIPTION</h2>
<p>Deflator for Path::Class::File objects.</p>
<p>There are three types of deflation:</p>
<dl> 
<dt>relative</dt> 
<dd>Set this to 1 to deflate to a relative path. Anything else than 1 specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>absolute</dt> 
<dd>Set this to 1 to deflate to an absolute path. Anything else than 1 specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>basename</dt> 
<dd>Set this to 1 to get the name of the file without the directory portion.</dd>
</dl>
<p>As you cannot set values for a File element, this deflator will only work on regular form elements.</p> <h2>AUTHOR</h2>
<p>Moritz Onken, &quot;onken@houseofdesign.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
