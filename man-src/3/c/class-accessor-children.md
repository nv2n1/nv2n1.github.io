---
title: "Class::Accessor::Children(3)"
name: "class-accessor-children"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-children/"
description: "Class::Accessor::Children – Automated child-class/accessor generation"
---

<p>Class::Accessor::Children – Automated child-class/accessor generation</p> <h2>SYNOPSIS</h2>
<pre><code>BEFORE (WITHOUT THIS)
    package MyClass::Foo;
    use base qw( Class:Accessor );
    __PACKAGE__-&gt;mk_ro_accessors(qw( jacob michael joshua ethan ));
    package MyClass::Bar;
    use base qw( Class:Accessor );
    __PACKAGE__-&gt;mk_ro_accessors(qw( emily emma madison isabella ));
    package MyClass::Baz;
    use base qw( Class:Accessor );
    __PACKAGE__-&gt;mk_ro_accessors(qw( haruka haruto miyu yuto ));
AFTER (WITH THIS)
    package MyClass;
    use base qw( Class::Accessor::Children );
    __PACKAGE__-&gt;mk_child_ro_accessors(
        Foo =&gt; [qw( jacob michael joshua ethan )],
        Bar =&gt; [qw( emily emma madison isabella )],
        Baz =&gt; [qw( haruka haruto miyu yuto )],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module automagically generates child classes which have accessor/mutator methods.</p>
<p>This module inherits &quot;Class::Accessor&quot; to make accessors.</p> <h2>METHODS</h2>
<p>This module provides the following methods in addition to all methods provided by &quot;Class::Accessor&quot;.</p> <h3>mk_child_accessors</h3>
<pre>    MyClass-&gt;mk_child_accessors( Foo =&gt; \@fields, ... );
</pre>
<p>This generates a child class named &quot;MyClass::Foo&quot; which have accessor/mutator methods each named in &quot;\@fields&quot;.</p> <h3>mk_child_ro_accessors</h3>
<pre>    MyClass-&gt;mk_child_ro_accessors( Bar =&gt; \@fields, ... );
</pre>
<p>This generates a child class named &quot;MyClass::Bar&quot; which have read-only accessors (ie. true accessors).</p> <h3>mk_child_wo_accessors</h3>
<pre>    MyClass-&gt;mk_child_wo_accessors( Baz =&gt; \@fields, ... );
</pre>
<p>This generates a child class named &quot;MyClass::Baz&quot; which have write-only accessor (ie. mutators).</p> <h2>SEE ALSO</h2>
<p>Class::Accessor</p> <h2>AUTHOR</h2>
<p>Yusuke Kawasaki &lt;http://www.kawa.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2007 Yusuke Kawasaki. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
