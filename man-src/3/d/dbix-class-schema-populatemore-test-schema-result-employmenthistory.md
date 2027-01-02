---
title: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::EmploymentHistory(3)"
name: "dbix-class-schema-populatemore-test-schema-result-employmenthistory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-test-schema-result-employmenthistory/"
description: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::EmploymentHistory – Information about a Persons as an Employee;"
---

<p>DBIx::Class::Schema::PopulateMore::Test::Schema::Result::EmploymentHistory – Information about a Persons as an Employee;</p> <h2>DESCRIPTION</h2>
<p>Additional Information about a person when working for a company</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>PACKAGE METHODS</h2>
<p>This module defines the following package methods</p> <h3>table</h3>
<p>Name of the Physical table in the database</p> <h3>add_columns</h3>
<p>Add columns and meta information</p>
<p><i>fk_person_id, fk_company_id</i></p>
<p>two fields making up a key to the CompanyPerson</p>
<p><i>started</i></p>
<p>The date we started working for the company</p> <h3>primary_key</h3>
<p>Sets the Primary keys for this table</p> <h3>employment_history</h3>
<p>each instance of a company_person has a related employment history</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
