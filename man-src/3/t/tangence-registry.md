---
title: "Tangence::Registry(3)"
name: "tangence-registry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-registry/"
description: "\"Tangence::Registry\" – object manager for a \"Tangence\" server"
---

<p>&quot;Tangence::Registry&quot; – object manager for a &quot;Tangence&quot; server</p> <h2>DESCRIPTION</h2>
<p>This subclass of Tangence::Object acts as a container for all the exposed objects in a Tangence server. The registry is used to create exposed objects, and manages their lifetime. It maintains a reference to all the objects it creates, so it can dispatch incoming messages from clients to them.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $registry = Tangence::Registry-&gt;new;
</pre>
<p>Returns a new instance of a &quot;Tangence::Registry&quot; object. An entire server requires one registry object; it will be shared among all the client connections to that server.</p> <h2>METHODS</h2> <h3>get_by_id</h3>
<pre>   $obj = $registry-&gt;get_by_id( $id );
</pre>
<p>Returns the object with the given object ID.</p>
<p>This method is exposed to clients.</p> <h3>construct</h3>
<pre>   $obj = $registry-&gt;construct( $type, @args );
</pre>
<p>Constructs a new exposed object of the given type, and returns it. Any additional arguments are passed to the object's constructor.</p> <h3>load_tanfile</h3>
<pre>   $registry-&gt;load_tanfile( $tanfile );
</pre>
<p>Loads additional Tangence class and struct definitions from the given <i>.tan</i> file.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
