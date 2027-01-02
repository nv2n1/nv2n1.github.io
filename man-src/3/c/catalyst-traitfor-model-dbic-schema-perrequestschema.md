---
title: "Catalyst::TraitFor::Model::DBIC::Schema::PerRequestSchema(3)"
name: "catalyst-traitfor-model-dbic-schema-perrequestschema"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-model-dbic-schema-perrequestschema/"
description: "Catalyst::TraitFor::Model::DBIC::Schema::PerRequestSchema – Clone the schema with attributes for each requests"
---

<p>Catalyst::TraitFor::Model::DBIC::Schema::PerRequestSchema – Clone the schema with attributes for each requests</p> <h2>SYNOPSIS</h2>
<pre><code>    __PACKAGE__-&gt;config({
        traits =&gt; ['PerRequestSchema'],
    });
    sub per_request_schema_attributes {
        my ($self, $c) = @_;
        return (restricting_object =&gt; $c-&gt;user-&gt;obj);
    }
    ### OR ###
    sub per_request_schema {
        my ($self, $c) = @_;
        return $self-&gt;schema-&gt;schema_method($c-&gt;user-&gt;obj)
    }</code></pre><h2>DESCRIPTION</h2>
<p>Clones the schema for each new request with the attributes retrieved from your &quot;per_request_schema_attributes&quot; method, which you must implement. This method is passed the context.</p>
<p>Alternatively, you could also override the &quot;per_request_schema&quot; method if you need access to the schema clone and/or need to separate out the Model/Schema methods. (See examples above and the defaults in the code.)</p> <h2>SEE ALSO</h2>
<p>Catalyst::Model::DBIC::Schema, DBIx::Class::Schema</p> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Catalyst::Model::DBIC::Schema and &quot;CONTRIBUTORS&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>COPYRIGHT</h2>
<p>See &quot;COPYRIGHT&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
