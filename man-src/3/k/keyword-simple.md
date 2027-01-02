---
title: "Keyword::Simple(3)"
name: "keyword-simple"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyword-simple/"
description: "Keyword::Simple – define new keywords in pure Perl"
---

<p>Keyword::Simple – define new keywords in pure Perl</p> <h2>SYNOPSIS</h2>
<pre><code> package Some::Module;
 
 use Keyword::Simple;
 
 sub import {
     # create keyword 'provided', expand it to 'if' at parse time
     Keyword::Simple::define 'provided', sub {
         my ($ref) = @_;
         substr($$ref, 0, 0) = 'if';  # inject 'if' at beginning of parse buffer
     };
 }
 
 sub unimport {
     # lexically disable keyword again
     Keyword::Simple::undefine 'provided';
 }
 'ok'</code></pre><h2>DESCRIPTION</h2>
<p>Warning: This module is still new and experimental. The API may change in future versions. The code may be buggy.</p>
<p>This module lets you implement new keywords in pure Perl. To do this, you need to write a module and call &quot;Keyword::Simple::define&quot; in your &quot;import&quot; method. Any keywords defined this way will be available in the lexical scope that's currently being compiled.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;Keyword::Simple::define&quot;</dt> 
<dd>Takes two arguments, the name of a keyword and a coderef. Injects the keyword in the lexical scope currently being compiled. For every occurrence of the keyword, your coderef will be called with one argument: A reference to a scalar holding the rest of the source code (following the keyword). <p>You can modify this scalar in any way you like and after your coderef returns, perl will continue parsing from that scalar as if its contents had been the real source code in the first place.</p> </dd> 
<dt>&quot;Keyword::Simple::undefine&quot;</dt> 
<dd>Takes one argument, the name of a keyword. Disables that keyword in the lexical scope that's currently being compiled. You can call this from your &quot;unimport&quot; method to make the &quot;no Foo;&quot; syntax work.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>This module depends on the pluggable keyword API introduced in perl 5.12. Older versions of perl are not supported.</p>
<p>Every new keyword is actually a complete statement by itself. The parsing magic only happens afterwards. This means that e.g. the code in the &quot;SYNOPSIS&quot; actually does this:</p>

<pre>  provided ($foo &gt; 2) {
    ...
  }
  # expands to
  ; if
  ($foo &gt; 2) {
    ...
  }
</pre>
<p>The &quot;;&quot; represents a no-op statement, the &quot;if&quot; was injected by the Perl code, and the rest of the file is unchanged.</p>
<p>This also means your new keywords can only occur at the beginning of a statement, not embedded in an expression.</p>
<p>Keywords in the replacement part of a &quot;s//.../e&quot; substitution aren't handled correctly and break parsing.</p>
<p>There are barely any tests.</p> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>After installing, you can find documentation for this module with the &quot;perldoc&quot; command.</p>

<pre>    perldoc Keyword::Simple
</pre>
<p>You can also look for information at &lt;https://metacpan.org/pod/Keyword::Simple&gt;.</p>
<p>To see a list of open bugs, visit &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Keyword-Simple&gt;.</p>
<p>To report a new bug, send an email to &quot;bug-Keyword-Simple [at] rt.cpan.org&quot;.</p> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2012, 2013 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
