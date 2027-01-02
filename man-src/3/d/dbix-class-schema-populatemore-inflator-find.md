---
title: "DBIx::Class::Schema::PopulateMore::Inflator::Find(3)"
name: "dbix-class-schema-populatemore-inflator-find"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-inflator-find/"
description: "DBIx::Class::Schema::PopulateMore::Inflator::Find – Inflate via ResultSet->find"
---

<p>DBIx::Class::Schema::PopulateMore::Inflator::Find – Inflate via ResultSet-&gt;find</p> <h2>SYNOPSIS</h2>
<pre><code>    !Find:Rating.10 =&gt; $schema-&gt;resultset('Rating')-&gt;find(10);
    !Find:Rating.[key=10] =&gt; $schema-&gt;resultset('Rating')-&gt;find(10);</code></pre><h2>DESCRIPTION</h2>
<p>Given a Source.$value, do a $schema-&gt;Resultset('Source')-&gt;find($value) and use that value. We can't find anything, throw an exception.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>inflate($command, $string)</h3>
<p>This is called by Populate's dispatcher, when there is a match.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
