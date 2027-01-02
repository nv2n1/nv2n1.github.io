---
title: "DBIx::Class::Schema::PopulateMore::Test::Schema(3)"
name: "dbix-class-schema-populatemore-test-schema"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-test-schema/"
description: "DBIx::Class::Schema::PopulateMore::Test::Schema – Test Schema"
---

<p>DBIx::Class::Schema::PopulateMore::Test::Schema – Test Schema</p> <h2>DESCRIPTION</h2>
<p>Defines the base case for loading DBIC Schemas. This schema currently defines three sources, Person, FriendList, and Gender</p> <h2>PACKAGE METHODS</h2>
<p>The following is a list of package methods declared with this class.</p> <h3>load_components</h3>
<p>Load the components</p> <h3>load_namespaces</h3>
<p>Automatically load the classes and resultsets from their default namespaces.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>METHODS</h2>
<p>This module declares the following methods</p> <h3>connect_and_setup</h3>
<p>Creates a schema, deploys a database and sets the testing data. By default we use a DBD::SQLite database created</p> <h3>default_dsn</h3>
<p>returns a dsn string, suitable for passing to DBD::SQLite, creating the database as a temporary file.</p> <h3>setup</h3>
<p>deploy a database and populate it with the initial data</p> <h3>cleanup</h3>
<p>cleanup any temporary files</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
