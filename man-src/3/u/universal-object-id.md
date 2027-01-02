---
title: "UNIVERSAL::Object::ID(3)"
name: "universal-object-id"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-object-id/"
description: "UNIVERSAL::Object::ID – Supply a unique object identifier to every object"
---

<p>UNIVERSAL::Object::ID – Supply a unique object identifier to every object</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;  # for example
    use UNIVERSAL::Object::ID;
    my $date = DateTime-&gt;now;
    print $date-&gt;object_id;</code></pre><h2>DESCRIPTION</h2>
<p>Loading UNIVERSAL::Object::ID makes the &quot;Object::ID&quot; role available to every object.</p>
<p>Use at your own risk, polluting UNIVERSAL is not to be taken lightly. The best place to use this module is in your own personal or internal use code rather than a widely distributed software library. Or you can use Method::Lexical to safely apply the UNIVERSAL effect to just your lexical scope.</p> <h2>SEE ALSO</h2>
<p>Object::ID, Method::Lexical</p>
