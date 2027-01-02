---
title: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Person(3)"
name: "dbix-class-schema-populatemore-test-schema-result-person"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-test-schema-result-person/"
description: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Person – A Person Class"
---

<p>DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Person – A Person Class</p> <h2>DESCRIPTION</h2>
<p>Tests for this type of FK relationship</p> <h2>PACKAGE METHODS</h2>
<p>This module defines the following package methods</p> <h3>table</h3>
<p>Name of the Physical table in the database</p> <h3>add_columns</h3>
<p>Add columns and meta information</p>
<p><i>person_id</i></p>
<p>Primary Key which is an auto generated autoinc</p>
<p><i>fk_gender_id</i></p>
<p>foreign key to the Gender table</p>
<p><i>name</i></p>
<p>Just an ordinary name</p>
<p><i>age</i></p>
<p>The person's age</p>
<p><i>created</i></p>
<p>When the person was added to the database</p> <h3>primary_key</h3>
<p>Sets the Primary keys for this table</p> <h3>friendlist</h3>
<p>Each Person might have a resultset of friendlist</p> <h3>gender</h3>
<p>This person's gender</p> <h3>fanlist</h3>
<p>A resultset of the people listing me as a friend (if any)</p> <h3>friends</h3>
<p>A resultset of Persons who are in my FriendList</p> <h3>fans</h3>
<p>A resultset of people that have me in their friendlist</p> <h3>companies_person</h3>
<p>Each Person might have a resultset from the company_person table. This is a bridge table in a many-many type relationship</p> <h3>companies</h3>
<p>A resultset of Companies via a resultset of connecting CompanyPersons</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
