---
title: "DBIx::Class::Schema::PopulateMore::Inflator(3)"
name: "dbix-class-schema-populatemore-inflator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-inflator/"
description: "DBIx::Class::Schema::PopulateMore::Inflator – Base Class for keyword Inflators"
---

<p>DBIx::Class::Schema::PopulateMore::Inflator – Base Class for keyword Inflators</p> <h2>DESCRIPTION</h2>
<p>When DBIx::Class::Schema::PopulateMore::Command executes, it uses a visitor object (see DBIx::Class::Schema::PopulateMore::Visitor to descend the key values of the data hash that is used to put stuff into the given tables. If it finds a value that matches a particular regexp, that means the value needs to be inflated and it's passed to the inflating dispatcher, which finds the correct Inflator based on the given namespace.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>name</h3>
<p>returns the name of this inflator. Should be something you expect to be unique across all defined inflators. Defaults to something based on the namespace.</p> <h3>inflate($command, $string)</h3>
<p>This is called by DBIx::Class::Schema::PopulateMore::Command dispatcher, when there is a match detected by the visitor.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
