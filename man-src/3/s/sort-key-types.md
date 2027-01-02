---
title: "Sort::Key::Types(3)"
name: "sort-key-types"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key-types/"
description: "Sort::Key::Types – handle Sort::Key data types"
---

<p>Sort::Key::Types – handle Sort::Key data types</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sort::Key::Types qw(register_type);
  register_type(Color =&gt; sub { $_-&gt;R, $_-&gt;G, $_-&gt;B }, qw(int, int, int));
  # you better
  # use Sort::Key::Register ...</code></pre><h2>DESCRIPTION</h2>
<p>The Sort::Key family of modules can be extended to support new key types using this module (or the more friendly Sort::Key::Register).</p> <h3>FUNCTIONS</h3>
<p>The following functions are provided:</p>
<dl> 
<dt>Sort::Key::register_type($name, \&amp;gensubkeys, @subkeystypes)</dt> 
<dd>registers a new datatype named $name defining how to convert it to a multi-key. <p>&amp;gensubkeys should convert the object of type $name passed on $_ to a list of values composing the multi-key.</p> <p>@subkeystypes is the list of types for the generated multi-keys.</p> <p>For instance:</p>  <pre>  Sort::Key::Types::register_type
                 'Person',
                 sub { $_-&gt;surname,
                       $_-&gt;name,
                       $_-&gt;middlename },
                 qw(str str str);
  Sort::Key::Types::register_type
                 'Color',
                 sub { $_-&gt;R, $_-&gt;G, $_-&gt;B },
                 qw(int int int);
    </pre> <p>Once a datatype has been registered it can be used in the same way as types supported natively, even for defining new types, i.e.:</p>  <pre>  Sort::Key::Types::register_type
                 'Family',
                 sub { $_-&gt;father, $_-&gt;mother },
                 qw(Person Person);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Sort::Key, Sort::Key::Merger, Sort::Key::Register.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007, 2014 by Salvador Fandiño, &lt;sfandino@yahoo.com&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
