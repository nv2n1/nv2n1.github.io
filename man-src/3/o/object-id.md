---
title: "Object::ID(3)"
name: "object-id"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-id/"
description: "Object::ID – A unique identifier for any object"
---

<p>Object::ID – A unique identifier for any object</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Object;
    # Imports the object_id method
    use Object::ID;</code></pre><h2>DESCRIPTION</h2>
<p>This is a unique identifier for any object, regardless of its type, structure or contents. Its features are:</p>

<pre>    * Works on ANY object of any type
    * Does not modify the object in any way
    * Does not change with the object's contents
    * Is O(1) to calculate (ie. doesn't matter how big the object is)
    * The id is unique for the life of the process
    * The id is always a true value
</pre> <h2>USAGE</h2>
<p>Object::ID is a role, rather than inheriting its methods they are imported into your class. To make your class use Object::ID, simply &quot;use Object::ID&quot; in your class.</p>

<pre>    package My::Class;
    use Object::ID;
</pre>
<p>Then write your class however you want.</p> <h2>METHODS</h2>
<p>The following methods are made available to your class.</p> <h3>object_id</h3>
<pre>    my $id = $object-&gt;object_id;
</pre>
<p>Returns an identifier unique to the $object.</p>
<p>The identifier is not related to the content of the object. It is only unique for the life of the process. There is no guarantee as to the format of the identifier from version to version.</p>
<p>For example:</p>

<pre>    my $obj = My::Class-&gt;new;
    my $copy = $obj;
    # This is true, $obj and $copy refer to the same object
    $obj-&gt;object_id eq $copy-&gt;object_id;
    my $obj2 = My::Class-&gt;new;
    # This is false, $obj and $obj2 are different objects.
    $obj-&gt;object_id eq $obj2-&gt;object_id;
    use Clone;
    my $clone = clone($obj);
    # This is false, even though they contain the same data.
    $obj-&gt;object_id eq $clone-&gt;object_id;
</pre> <h3>object_uuid</h3>
<pre>    my $uuid = $object-&gt;object_uuid
</pre>
<p>Like &quot;$object-&gt;object_id&quot; but returns a UUID unique to the $object.</p>
<p>Only works if Data::UUID is installed.</p>
<p>See Data::UUID for more details about UUID.</p> <h2>FAQ</h2> <h3>Why not just use the object's reference?</h3>
<p>References are not unique over the life of a process. Perl will reuse references of destroyed objects, as demonstrated by this code snippet:</p>

<pre>    {
        package Foo;
        sub new {
            my $class = shift;
            my $string = shift;
            return bless {}, $class;
        }
    }
    for(1..3) {
        my $obj = Foo-&gt;new;
        print &quot;Object's reference is $obj\n&quot;;
    }
</pre>
<p>This will print, for example, &quot;Object's reference is Foo=HASH(0x803704)&quot; three times.</p> <h3>How much memory does it use?</h3>
<p>Very little.</p>
<p>Object::ID stores the ID and address of each object you've asked the ID of. Once the object has been destroyed it no longer stores it. In other words, you only pay for what you use. When you're done with it, you don't pay for it any more.</p> <h2>LICENSE</h2>
<p>Copyright 2010, Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>THANKS</h2>
<p>Thank you to Vincent Pit for coming up with the implementation.</p>
