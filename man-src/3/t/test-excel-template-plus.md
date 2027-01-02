---
title: "Test::Excel::Template::Plus(3)"
name: "test-excel-template-plus"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-excel-template-plus/"
description: "Test::Excel::Template::Plus – Testing module for use with Excel::Template::Plus"
---

<p>Test::Excel::Template::Plus – Testing module for use with Excel::Template::Plus</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 1;
  use Test::Excel::Template::Plus;
  my $template = Excel::Template::Plus-&gt;new(
      engine   =&gt; 'TT',
      template =&gt; 'test.tmpl',
      config   =&gt; { INCLUDE  =&gt; [ '/templates' ] },
      params   =&gt; { ... }
  );
  $template-&gt;write_file('test.xls');
  # compare the file we just made with
  # an existing example file ...
  cmp_excel_files("test.xls", "t/xls/test.xls", '... the excel files matched');</code></pre><h2>DISCLAIMER</h2>
<p>This module is woefully incomplete. It works for my <b>very</b> basic purposes right now, but it is surely going to need <b>lots</b> or work in the future to make it really usable.</p> <h2>DESCRIPTION</h2>
<p>This module attempts to provide a means of testing and comparing dynamically generated excel files. Currently it only supports comparing two excel files for some approximation of strutural (values within cells) and visual (formatting of said cells) equivalence.</p>
<p>As a by product of the implementation, elements may get compared which don't really need comparing, and things which do need comparing may be skipped. This will get refined as time goes by and the module is used in more heavyweight situations.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>cmp_excel_files($file1, </b><b>$file2</b><b>, </b><b>$msg</b><b>)</b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2014 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
