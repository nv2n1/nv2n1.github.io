---

title: "inline2test(1)"
name: "inline2test"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inline2test/"
description: "inline2test – The Test::Inline 2 Test Compiler"
---

<p>inline2test – The Test::Inline 2 Test Compiler</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>&quot;inline2test&quot; is the Test::Inline 2 test compiler.</p>
<p>It's job is to scan through an arbitrary tree of Perl source code files, locate inline test sections, extract them, convert them to test scripts, and write them to an output path.</p> <h2>SYNOPIS</h2>
<pre>  &gt; inline2test ./inline2test.conf
  
  # In your inline2test.conf
  input=lib
  output=t
  execute=0
  verbose=1
  readonly=1
  header=inline2text.txt
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
