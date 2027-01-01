---
title: "Mouse::Object(3)"
name: "mouse-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-object/"
description: "Mouse::Object – The base object for Mouse classes"
---

<p>Mouse::Object – The base object for Mouse classes</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>METHODS</h2> <h3>&quot;$class-&gt;new(%args | \%args) -&gt; Object&quot;</h3>
<p>Instantiates a new &quot;Mouse::Object&quot;. This is obviously intended for subclasses.</p> <h3>&quot;$class-&gt;BUILDARGS(@args) -&gt; HashRef&quot;</h3>
<p>Lets you override the arguments that &quot;new&quot; takes. It must return a HashRef of parameters.</p> <h3>&quot;$object-&gt;BUILDALL(\%args)&quot;</h3>
<p>Calls &quot;BUILD&quot; on each class in the class hierarchy. This is called at the end of &quot;new&quot;.</p> <h3>&quot;$object-&gt;BUILD(\%args)&quot;</h3>
<p>You may put any business logic initialization in BUILD methods. You don't need to redispatch or return any specific value.</p> <h3>&quot;$object-&gt;DEMOLISHALL&quot;</h3>
<p>Calls &quot;DEMOLISH&quot; on each class in the class hierarchy. This is called at &quot;DESTROY&quot; time.</p> <h3>&quot;$object-&gt;DEMOLISH&quot;</h3>
<p>You may put any business logic deinitialization in DEMOLISH methods. You don't need to redispatch or return any specific value.</p> <h3>&quot;$object-&gt;does($role_name) -&gt; Bool&quot;</h3>
<p>This will check if the invocant's class <b>does</b> a given $role_name. This is similar to &quot;isa&quot; for object, but it checks the roles instead.</p> <h3>&quot;$object-&gt;dump($maxdepth) -&gt; Str&quot;</h3>
<p>This is a handy utility for dumping an object with Data::Dumper. By default, the maximum depth is 3, to avoid making a mess.</p> <h3>&quot;$object-&gt;meta() -&gt; MetaClass&quot;</h3>
<p>This is a method which provides access to the object's metaclass.</p> <h2>SEE ALSO</h2>
<p>Moose::Object</p>
