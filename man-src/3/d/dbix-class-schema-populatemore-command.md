---
title: "DBIx::Class::Schema::PopulateMore::Command(3)"
name: "dbix-class-schema-populatemore-command"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-command/"
description: "DBIx::Class::Schema::PopulateMore::Command – Command Class to Populate a Schema"
---

<p>DBIx::Class::Schema::PopulateMore::Command – Command Class to Populate a Schema</p> <h2>DESCRIPTION</h2>
<p>This is a command pattern class to manage the job of populating a DBIx::Class::Schema with information. We break this out because the actual job is a bit complex, is likely to grow more complex, and so that we can more easily identify refactorable and reusable parts.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h3>schema</h3>
<p>This is the Schema we are populating</p> <h3>exception_cb</h3>
<p>contains a callback to the exception method supplied by DBIC</p> <h3>definitions</h3>
<p>This is an arrayref of information used to populate tables in the database</p> <h3>match_condition</h3>
<p>How we know the value is really something to inflate or perform a substitution on. This get's the namespace of the substitution plugin and it's other data.</p> <h3>visitor</h3>
<p>We define a visitor so that we can perform the value inflations and or substitutions. This is still a little work in progress, but it's getting neater</p> <h3>rs_index</h3>
<p>The index of previously inflated resultsets. Basically when we create a new row in the table, we cache the result object so that it can be used as a dependency in creating another.</p>
<p>Eventually will be moved into the constructor for a plugin</p> <h3>set_rs_index</h3>
<p>Set an index value to an inflated result</p> <h3>get_rs_index</h3>
<p>given an index, returns the related inflated resultset</p> <h3>inflator_loader</h3>
<p>Loads each of the available inflators, provider access to the objects</p> <h3>inflator_dispatcher</h3>
<p>Holds an object that can perform dispatching to the inflators.</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>_build_visitor</h3>
<p>lazy build for the &quot;visitor&quot; attribute.</p> <h3>_build_inflator_loader</h3>
<p>lazy build for the &quot;inflator_loader&quot; attribute</p> <h3>_build_inflator_dispatcher</h3>
<p>lazy build for the &quot;inflator_dispatcher&quot; attribute</p> <h3>execute</h3>
<p>The command classes main method. Returns a Hash of the created result rows, where each key is the named index and the value is the row object.</p> <h3>dispatch_inflator</h3>
<p>Dispatch to the correct inflator</p> <h3>create_fixture({})</h3>
<p>Given a hash suitable for a DBIx::Class::Resultset create method, attempt to update or create a row in the named source.</p>
<p>returns the newly created row or throws an exception if there is a failure</p> <h3>merge_fields_values</h3>
<p>Given a fields and values, combine to a hash suitable for using in a create_fixture row statement.</p> <h3>field_value</h3>
<p>Correctly create an array from the fields, values variables, skipping those where the value is undefined.</p> <h3>coerce_to_array</h3>
<p>given a value that is either an arrayref or a scalar, put it into array context and return that array.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
