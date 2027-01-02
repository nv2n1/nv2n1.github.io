---
title: "DBIx::Class::Schema::PopulateMore::Visitor(3)"
name: "dbix-class-schema-populatemore-visitor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-visitor/"
description: "DBIx::Class::Schema::PopulateMore::Visitor – Visitor for the Populate Data"
---

<p>DBIx::Class::Schema::PopulateMore::Visitor – Visitor for the Populate Data</p> <h2>SYNOPSIS</h2>
<pre><code>    ##Example Usage</code></pre><p>See Tests for more example usage.</p><h2>DESCRIPTION</h2>
<p>When populating a table, sometimes we need to inflate values that we won't know of in advance. For example we might have a column that is FK to another column in another table. We want to make it easy to 'tag' a value as something other than a real value to be inserted into the table.</p>
<p>Right now we only have one substitution to do, which is the FK one mentioned above, but we might eventually create other substitution types so we've broken this out to make it neat and easy to do so.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>update_callback</h3>
<p>The coderef to be execute should the match condition succeed</p> <h3>match_condition</h3>
<p>How we know the value is really something to inflate or perform a substitution on. This get's the namespace of the substitution plugin and it's other data.</p>
<p>The default behavior (where there is no substitution namespace, is to do the inflate to resultset. This is the most common usecase.</p> <h3>seen</h3>
<p>Used to collect up ref addresses of arrays/hashes we have already seen</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>callback</h3>
<p>Given a coderef, sets the current callback and returns self so that we can chain</p> <h3>visit</h3>
<p>A simple visitor that only expects to perform replacements on values</p> <h3>visit_value</h3>
<p>Here is where we make the choice as to if this value needs to be inflated via a plugin</p> <h3>match_or_not</h3>
<p>We break this out to handle the ugliness surrounding dealing with undef values and also to make it easier on subclassers.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p>
<p>visit method culled from code in Data::Visitor::Lite which is copyright 2011 Daichi Hiroki &lt;hirokidaichi {at} gmail.com&gt;</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
