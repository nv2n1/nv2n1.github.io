---
title: "Object::Pad::MOP::Method(3)"
name: "object-pad-mop-method"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-mop-method/"
description: "\"Object::Pad::MOP::Method\" – meta-object representation of a method of a \"Object::Pad\" class"
---

<p>&quot;Object::Pad::MOP::Method&quot; – meta-object representation of a method of a &quot;Object::Pad&quot; class</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent a method of a class implemented by Object::Pad. Accessors provide information about the method.</p>
<p>This API should be considered <b>experimental</b>, and will emit warnings to that effect. They can be silenced with</p>

<pre>   use Object::Pad qw( :experimental(mop) );
</pre> <h2>METHODS</h2> <h3>name</h3>
<pre>   $name = $metamethod-&gt;name;
</pre>
<p>Returns the name of the method, as a plain string.</p> <h3>class</h3>
<pre>   $metaclass = $metamethod-&gt;class;
</pre>
<p>Returns the Object::Pad::MOP::Class instance representing the class of which this method is a member.</p> <h3>is_common</h3>
<pre>   $bool = $metamethod-&gt;is_common;
</pre>
<p><i>Since version 0.62.</i></p>
<p>Returns true if the method is a class-common method, or false for a regular instance method.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
