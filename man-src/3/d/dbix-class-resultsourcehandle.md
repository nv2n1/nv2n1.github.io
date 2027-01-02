---
title: "DBIx::Class::ResultSourceHandle(3)"
name: "dbix-class-resultsourcehandle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsourcehandle/"
description: "DBIx::Class::ResultSourceHandle – Serializable pointers to ResultSource instances"
---

<p>DBIx::Class::ResultSourceHandle – Serializable pointers to ResultSource instances</p> <h2>DESCRIPTION</h2>
<p>Currently instances of this class are used to allow proper serialization of ResultSources (which may contain unserializable elements like &quot;CODE&quot; references).</p>
<p>Originally this module was used to remove the fixed link between Rows/ResultSets and the actual result source objects in order to obviate the need of keeping a schema instance constantly in scope, while at the same time avoiding leaks due to circular dependencies. This is however no longer needed after introduction of a proper mutual-assured-destruction contract between a &quot;Schema&quot; instance and its &quot;ResultSource&quot; registrants.</p> <h2>METHODS</h2> <h3>new</h3> <h3>resolve</h3>
<p>Resolve the moniker into the actual ResultSource object</p> <h3>STORABLE_freeze</h3>
<p>Freezes a handle.</p> <h3>STORABLE_thaw</h3>
<p>Thaws frozen handle. Resets the internal schema reference to the package variable $thaw_schema. The recommended way of setting this is to use &quot;$schema-&gt;thaw($ice)&quot; which handles this for you.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
