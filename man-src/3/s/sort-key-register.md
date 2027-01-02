---
title: "Sort::Key::Register(3)"
name: "sort-key-register"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key-register/"
description: "Sort::Key::Register – tell Sort::Key how to sort new data types."
---

<p>Sort::Key::Register – tell Sort::Key how to sort new data types.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sort::Key::Register Person =&gt;
      sub { $_-&gt;surname, $_-&gt;name },
      qw(string string);
  use Sort::Key::Register 'Color::Component' =&gt; 'integer';
  use Sort::Key::Register Color =&gt;
      sub { $_-&gt;R, $_-&gt;G, $_-&gt;B },
      ('Color::Component') x 3;</code></pre><h2>DESCRIPTION</h2>
<p>Sort::Key::Register allows one to register new data types with Sort::Key so that they can be sorted as natively supported ones.</p>
<p>It works as a pragma module and doesn't export any function, all its functionality is provided via &quot;use&quot;:</p>

<pre>  use Sort::Key::Register ...
</pre>
<p>To avoid collisions between modules registering types with the same name, you should qualify them with the package name.</p>

<pre>  use Sort::Key::Register 'MyPkg::foo' =&gt; sub { $_ }, '-int';
  # or using __PACKAGE__:
  use Sort::Key::Register __PACKAGE__, sub { $_ }, '-int';
</pre> <h3>USAGE</h3>
<dl> 
<dt>use Sort::Key::Register $name =&gt; \&amp;multikeygen, @keytypes;</dt> 
<dd>registers type $name. <p>&amp;multikeygen is the multi-key extraction function for the type and @keytypes are the types of the extracted keys.</p> </dd> 
<dt>use Sort::Key::Register $name =&gt; $keytype;</dt> 
<dd>this 'use' is useful for simple types that are sorted as another type already registered, maybe changing the direction of the sort (ascending or descending).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sort::Key, Sort::Key::Maker.</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño, &lt;sfandino@yahoo.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2014 by Salvador Fandiño</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
