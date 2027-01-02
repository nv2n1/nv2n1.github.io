---
title: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Company(3)"
name: "dbix-class-schema-populatemore-test-schema-result-company"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-test-schema-result-company/"
description: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Company – A Company Class"
---

<p>DBIx::Class::Schema::PopulateMore::Test::Schema::Result::Company – A Company Class</p> <h2>DESCRIPTION</h2>
<p>Companies are entities people work for. A person can work for one or more companies. For the purposed of making this easy (for now) we will say that a company can exist without employees and that there is no logic preventing a person from working for more than one company at a time.</p> <h2>PACKAGE METHODS</h2>
<p>This module defines the following package methods</p> <h3>table</h3>
<p>Name of the Physical table in the database</p> <h3>add_columns</h3>
<p>Add columns and meta information</p>
<p><i>company_id</i></p>
<p>Primary Key which is an auto generated autoinc</p>
<p><i>name</i></p>
<p>The company's name</p> <h3>primary_key</h3>
<p>Sets the Primary keys for this table</p> <h3>company_persons</h3>
<p>Each Company might have a resultset from the company_person table. This is a bridge table in a many-many type relationship</p> <h3>employees</h3>
<p>A resultset of Persons via a resultset of connecting CompanyPersons</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
