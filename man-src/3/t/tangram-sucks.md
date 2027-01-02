---
title: "Tangram::Sucks(3)"
name: "tangram-sucks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-sucks/"
description: "Tangram::Sucks – what there is to be improved in Tangram"
---

<p>Tangram::Sucks – what there is to be improved in Tangram</p> <h2>DESCRIPTION</h2>
<p>Tangram has taken a concept very familiar to programmers in Java land to its logical completion.</p>
<p>This document is an attempt by the coders of Tangram to summarise the major problems that are inherant in the design, describe cases for which the Tangram metaphor does not work well, and list long standing TO-DO items.</p> <h3>DESIGN CAVEATS</h3>
<dl> 
<dt><b>query language does not cover all SQL expressions</b></dt> 
<dd>Whilst there is no underlying fault with the query object metaphor <i>per se</i>, there are currently lots of queries that cannot be expressed in current versions of Tangram, and adding new parts to the language is not easy.</dd> 
<dt><b>some loss of encapsulation with queries</b></dt> 
<dd>It could be said this is not a problem. After all, adding properties to a schema of an object is akin to declaring them as &quot;public&quot;. <p>Some people banter on about <i>data access patterns</i>, which the Tangram schema represents. But OO terms like that are usually treated as buzzwords anyway.</p> </dd>
</dl> <h3>HARD PROBLEMS</h3>
<dl> 
<dt><b>partial column select</b></dt> 
<dd>This optimisation has some serious dangers associated with it. <p>It could either be</p> </dd> 
<dt><b>no support for SQL UPDATE</b></dt> 
<dd>It may be possible to write a version of &quot;$storage-&gt;select()&quot; that does this, which would look something like:  <pre>  $storage-&gt;update
      ( $r_object,
        set =&gt; [ $r_object-&gt;{bar} == $r_object-&gt;{baz} + 2 ],
        filter =&gt; ($r_object-&gt;{frop} != undef)
      );
    </pre> </dd> 
<dt><b>no explicit support for re-orgs</b></dt> 
<dd>The situation where you have a large amount of schema reshaping to do, with a complex enough data structure can turn into a fairly difficult problem. <p>It is possible to have two Tangram stores with different schema and simply load objects from one and put them in the other - however the on-demand autoloading combined with the automatic insertion of unknown objects will result in the entire database being loaded into core if it is sufficiently interlinked.</p> </dd> 
<dt><b>replace SQL expression core</b></dt> 
<dd>The whole SQL expression core needs to be replaced with a SQL abstraction module that is a little better planned. For instance, there should be placeholders used in a lot more places where the code just sticks in an integer etc.</dd> 
<dt><b>support for `large' collections</b></dt> 
<dd>Where it is impractical or undesirable to load all of a collection into memory, when you are adding a member and then updating the container, it should be possible to do this without loading the entire collection into memory. <p>This could actually be achieved with a new Tangram::Type.</p> </dd>
</dl> <h3>MISSING FEATURES</h3>
<dl> 
<dt><b>concise query expressions</b></dt> 
<dd>For simple selects, the query syntax is too long. Getting remote objects should take less code.</dd> 
<dt><b>non-ID joins</b></dt> 
<dd>We can't join on anything but &quot;ID&quot; values</dd> 
<dt><b>tables with no primary key</b></dt> 
<dd>We can't map tables unless they have a primary key, and it is called &quot;id&quot; (or, at least, the same name as the rest of the schema).</dd> 
<dt><b>tables with multi-column primary keys</b></dt> 
<dd>We can't map tables when they have multiple primary keys. Well, you can, but only if you make a view with an ID column which is functionally derived from the multi-part keys. But that sucks.</dd> 
<dt><b>tables with auto_increment keys</b></dt> 
<dd>These suck, but Tangram could still support them without requiring schema hacks.</dd> 
<dt><b>tables without a `type' column</b></dt> 
<dd>The 'type' column is unneeded for base tables which do not have sub-classes.</dd> 
<dt><b>tables with custom `type' columns</b></dt> 
<dd>For mapping schemata where some clever person has invented their own special way of representing types using discrete column values.</dd> 
<dt><b>tables with implicit (presence) `type' columns</b></dt> 
<dd>It should be possible to infer the type value based on knowledge of the schema, and the tables which have rows.</dd> 
<dt><b>fully symmetric relationships</b></dt> 
<dd>back-refs are read-only.</dd> 
<dt><b>bulk inserts</b></dt> 
<dd>Inserting lots of similar objects should be more efficient. Right now it generates a new DBI statement handler for each object.</dd> 
<dt><b>`empty subclass' schema support</b></dt> 
<dd>You should not need to explicitly add new classes to a schema if a superclass of them is already in the schema.</dd> 
<dt><b>warn about column redefinitions</b></dt> 
<dd>Defining a column twice should be an error. Reported by Mark Lawrence.</dd>
</dl>
