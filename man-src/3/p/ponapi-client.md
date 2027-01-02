---
title: "PONAPI::Client(3)"
name: "ponapi-client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ponapi-client/"
description: "PONAPI::Client – Client to a {JSON:API} service (http://jsonapi.org/) v1.0"
---

<p>PONAPI::Client – Client to a {JSON:API} service (http://jsonapi.org/) v1.0</p> <h2>VERSION</h2>
<p>version 0.002012</p> <h2>SYNOPSIS</h2>
<pre><code>    use PONAPI::Client;
    my $client = PONAPI::Client-&gt;new(
        host =&gt; $host,
        port =&gt; $port,
    );
    $client-&gt;retrieve_all( type =&gt; $type );
    $client-&gt;retrieve(
        type =&gt; $type,
        id   =&gt; $id,
    );
    $client-&gt;retrieve_relationships(
        type     =&gt; $type,
        id       =&gt; $id,
        rel_type =&gt; $rel_type,
    );
    $client-&gt;retrieve_by_relationship(
        type     =&gt; $type,
        id       =&gt; $id,
        rel_type =&gt; $rel_type,
    );
    $client-&gt;create(
        type =&gt; $type,
        data =&gt; {
            attributes    =&gt; { ... },
            relationships =&gt; { ... },
        },
    );
    $client-&gt;delete(
        type =&gt; $type,
        id   =&gt; $id,
    );
    $client-&gt;update(
        type =&gt; $type,
        id   =&gt; $id,
        data =&gt; {
            type =&gt; $type,
            id   =&gt; $id,
            attributes    =&gt; { ... },
            relationships =&gt; { ... },
        }
    );
    $client-&gt;delete_relationships(
        type =&gt; $type,
        id   =&gt; $id,
        rel_type =&gt; $rel_type,
        data =&gt; [
            { type =&gt; $rel_type, id =&gt; $rel_id },
            ...
        ],
    );
    $client-&gt;create_relationships(
        type =&gt; $type,
        id   =&gt; $id,
        rel_type =&gt; $rel_type,
        data =&gt; [
            { type =&gt; $rel_type, id =&gt; $rel_id },
            ...
        ],
    );
    $client-&gt;update_relationships(
        type =&gt; $type,
        id   =&gt; $id,
        rel_type =&gt; $rel_type,
        # for a one-to-one:
        data =&gt; { type =&gt; $rel_type, id =&gt; $rel_id },
        # or for a one-to-many:
        data =&gt; [
            { type =&gt; $rel_type, id =&gt; $rel_id },
            ...
        ],
    );
    # If the endpoint uses an uncommon url format:
    $client-&gt;retrieve(
        type =&gt; 'foo',
        id   =&gt; 43,
        # Will generate a request to
        # host:port/type_foo_id_43
        uri_template =&gt; "type_{type}_id_{id}",
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PONAPI::Client&quot; is a {JSON:API} &lt;http://jsonapi.org/&gt; compliant client; it should be able to communicate with any API-compliant service.</p>
<p>The client does a handful of checks required by the spec, then uses Hijk to communicate with the service.</p>
<p>In most cases, all API methods return a response document:</p>

<pre>    my $response = $client-&gt;retrieve(...);
</pre>
<p>In list context however, all api methods will return the request status and the document:</p>

<pre>    my ($status, $response) = $client-&gt;retrieve(...)
</pre>
<p>Response documents will look something like these:</p>

<pre>    # Successful retrieve(type =&gt; 'articles', id =&gt; 2)
    {
        jsonapi  =&gt; { version =&gt; &quot;1.0&quot;         },
        links    =&gt; { self    =&gt; &quot;/articles/2&quot; },
        data     =&gt; { ... },
        meta     =&gt; { ... }, # May not be there
        included =&gt; [ ... ], # May not be there, see C&lt;include&gt;
    }
    # Successful retrieve_all( type =&gt; 'articles' )
    {
        jsonapi =&gt; { version =&gt; &quot;1.0&quot;       },
        links   =&gt; { self    =&gt; &quot;/articles&quot; }, # May include pagination links
        data    =&gt; [
            { ... },
            { ... },
            ...
        ],
        meta     =&gt; { ... }, # May not be there
        included =&gt; [ ... ], # May not be there, see C&lt;include&gt;
    }
    # Successful create(type =&gt; 'foo', data =&gt; { ... })
    {
        jsonapi =&gt; { version =&gt; &quot;1.0&quot;                 },
        links   =&gt; { self =&gt; &quot;/foo/$created_id&quot;       },
        data    =&gt; { type =&gt; 'foo', id =&gt; $created_id },
    }
    # Successful update(type =&gt; 'foo', id =&gt; 2, data =&gt; { ... })
    {
        jsonapi =&gt; { version =&gt; &quot;1.0&quot; },
        links   =&gt; { self =&gt; &quot;/foo/2&quot; }, # may not be there
        meta    =&gt; { ...              }, # may not be there
    }
    # Error, see http://jsonapi.org/format/#error-objects
    {
        jsonapi =&gt; { version =&gt; &quot;1.0&quot; },
        errors  =&gt; [
            { ... }, # error 1
            ...      # potentially others
        ],
    }
</pre>
<p>However, there are situations where the server may respond with a &quot;204 No Content&quot; and no response document; depending on the situation, it might be worth checking the status.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;PONAPI::Client&quot; object. Takes a couple of attributes:</p>
<dl> 
<dt>host</dt> 
<dd>The hostname (or IP address) of the service. Defaults to localhost.</dd> 
<dt>port</dt> 
<dd>Port of the service. Defaults to 5000.</dd> 
<dt>send_version_header</dt> 
<dd>Sends a &quot;X-PONAPI-Client-Version&quot; header set to the {JSON:API} version the client supports. Defaults to true.</dd>
</dl> <h3>retrieve_all</h3>
<pre>    retrieve_all( type =&gt; $type, %optional_arguments )
</pre>
<p>Retrieves <b>all</b> resources of the given type. In SQL, this is similar to &quot;SELECT * FROM $type&quot;.</p>
<p>This handles several arguments:</p>
<dl> 
<dt>fields</dt> 
<dd>Spec &lt;http://jsonapi.org/format/#fetching-sparse-fieldsets&gt;. <p>Instead of returning every attribute and relationship from a given resource, &quot;fields&quot; can be used to specify exactly what is returned.</p> <p>This excepts a hashref of arrayrefs, where the keys are types, and the values are either attribute names, or relationship names.</p>  <pre>    $client-&gt;retrieve_all(
        type   =&gt; 'people',
        fields =&gt; { people =&gt; [ 'name', 'age' ] }
    )
    </pre> <p>Note that an attribute not being in fields means the opposite to an attribute having empty fields:</p>  <pre>    # No attributes or relationships for both people and comments
    $client-&gt;retrieve_all(
        type   =&gt; 'people',
        fields =&gt; { people =&gt; [], comments =&gt; [] },
    );
    # No attributes or relationships for comments, but
    # ALL attributes and relationships for people
    $client-&gt;retrieve_all(
        type   =&gt; 'people',
        fields =&gt; { comments =&gt; [] },
    );
    </pre> </dd> 
<dt>include</dt> 
<dd>Spec &lt;http://jsonapi.org/format/#fetching-includes&gt;. <p>&quot;include&quot; can be used to fetch related resources. The example below is fetching both all the people, and all comments made by those people:</p>  <pre>    my $response = $client-&gt;retrieve_all(
        type   =&gt; 'people',
        include =&gt; ['comments']
    );
    </pre> <p>&quot;include&quot; expects an arrayref of relationship names. In the response, the resources fetched will be in an arrayref under the top-level &quot;included&quot; key:</p>  <pre>    say $_-&gt;{attributes}{body} for @{ $response-&gt;{included} }
    </pre> </dd> 
<dt>page</dt> 
<dd>Spec &lt;http://jsonapi.org/format/#fetching-pagination&gt;. <p>Requests that the server paginate the results. Each endpoint may have different pagination rules.</p> </dd> 
<dt>sort</dt> 
<dd>Spec &lt;http://jsonapi.org/format/#fetching-sorting&gt;. <p>Requests that the server sort the results in a given way:</p>  <pre>    $client-&gt;retrieve_all(
        type =&gt; 'people',
        sort =&gt; [qw/ age  /], # sort by age, ascending
    );
    $client-&gt;retrieve_all(
        type =&gt; 'people',
        sort =&gt; [qw/ -age /], # sort by age, descending
    );
    </pre> <p>Although not all endpoints will support this, it may be possible to sort by a relationship's attribute:</p>  <pre>    $client-&gt;retrieve_all(
        type =&gt; 'people',
        sort =&gt; [qw/ -comments.created_date /],
    );
    </pre> </dd> 
<dt>filter</dt> 
<dd>Spec &lt;http://jsonapi.org/format/#fetching-filtering&gt;. <p>This one is entirely dependent on the endpoint. It's usually employed to act as a &quot;WHERE&quot; clause:</p>  <pre>    $client-&gt;retrieve_all(
        type   =&gt; 'people',
        filter =&gt; {
            id  =&gt; [ 1, 2, 3, 4, 6 ], # IN ( 1, 2, ... )
            age =&gt; 34,                # age = 34
        },
    );
    </pre> <p>Sadly, more complex filters are currently not available.</p> </dd>
</dl> <h3>retrieve</h3>
<pre>    retrieve( type =&gt; $type, id =&gt; $id, %optional_arguments )
</pre>
<p>Similar to &quot;retrieve_all&quot;, but retrieves a single resource.</p> <h3>retrieve_relationships</h3>
<pre>    retrieve_relationships( type =&gt; $type, id =&gt; $id, rel_type =&gt; $rel_type, %optional_arguments )
</pre>
<p>Retrieves all of $id's relationships to $rel_type as resource identifiers; that is, as hashrefs that contain only &quot;type&quot; and &quot;id&quot;:</p>

<pre>    # retrieve_relationships(type=&gt;'people', id=&gt;2, rel_type=&gt;'comments')
    {
        jsonapi =&gt; { version =&gt; &quot;1.0&quot; },
        data    =&gt; [
            { type =&gt; 'comments', id =&gt; 4  },
            { type =&gt; 'comments', id =&gt; 9  },
            { type =&gt; 'comments', id =&gt; 14 },
        ]
    }
</pre>
<p>These two do roughly the same thing:</p>

<pre>    my $response      = $client-&gt;retrieve( type =&gt; $type, id =&gt; $id );
    my $relationships = $response-&gt;{data}{relationships}{$rel_type};
    say join &quot;, &quot;, map $_-&gt;{id}, @$relationships;
    my $response = $client-&gt;retrieve_relationships(
        type     =&gt; $type,
        id       =&gt; $id,
        rel_type =&gt; $rel_type,
    );
    my $relationships = $response-&gt;{data};
    say join &quot;, &quot;, map $_-&gt;{id}, @$relationships;
</pre>
<p>However, &quot;retrieve_relationships&quot; also allows you to page those relationships, which may be quite useful.</p>
<p>Keep in mind that &quot;retrieve_relationships&quot; will return an arrayref for one-to-many relationships, and a hashref for one-to-ones.</p> <h3>retrieve_by_relationship</h3>
<pre>    retrieve_by_relationship( type =&gt; $type, id =&gt; $id, rel_type =&gt; $rel_type, %optional_arguments )
</pre>
<p>&quot;retrieve_relationships&quot; on steroids. It behaves the same way, but will retrieve full resources, not just resource identifiers; because of this, you can also potentially apply more complex filters and sorts.</p> <h3>create</h3>
<pre>    create( type =&gt; $type, data =&gt; { ... }, id =&gt; $optional )
</pre>
<p>Create a resource of type $type using $data to populate it. Data <b>must</b> include the type, and may include two other keys: &quot;attributes&quot; and &quot;relationships&quot;:</p>

<pre>    $client-&gt;create(
        type =&gt; 'comments',
        data =&gt; {
            type          =&gt; 'comments',
            attributes    =&gt; { body =&gt; 'abc' },
            relationships =&gt; {
                author   =&gt; { type =&gt; 'people', id =&gt; 55 },
                liked_by =&gt; [
                    { type =&gt; 'people', id =&gt; 55  },
                    { type =&gt; 'people', id =&gt; 577 },
                ],
            }
        }
    }
</pre>
<p>An optional &quot;id&quot; may be provided, in which case the server may choose to use it when creating the new resource.</p> <h3>update</h3>
<pre>    update( type =&gt; $type, id =&gt; $id, data =&gt; { ... } )
</pre>
<p>Can be used to update the resource. Data <b>must</b> have &quot;type&quot; and &quot;id&quot; keys:</p>

<pre>    $client-&gt;create(
        type =&gt; 'comments',
        id   =&gt; 5,
        data =&gt; {
            type          =&gt; 'comments',
            id            =&gt; 5,
            attributes    =&gt; { body =&gt; 'new body!' },
            relationships =&gt; {
                author   =&gt; undef, # no author
                liked_by =&gt; [
                    { type =&gt; 'people', id =&gt; 79 },
                ],
            }
        }
    }
</pre>
<p>An empty arrayref (&quot;[]&quot;) can be used to clear one-to-many relationships, and &quot;undef&quot; to clear one-to-one relationships.</p>
<p>A successful &quot;update&quot; will always return a response document; see the spec for more details.</p>
<p>Spec &lt;http://jsonapi.org/format/#crud-updating&gt;.</p> <h3>delete</h3>
<pre>    delete( type =&gt; $type, id =&gt; $id )
</pre>
<p>Deletes the resource.</p> <h3>update_relationships</h3>
<pre>   update_relationships( type =&gt; $type, id =&gt; $id, rel_type =&gt; $rel_type, data =&gt; $data )
</pre>
<p>Update a resource's relationships. Basically a shortcut to using &quot;update&quot;.</p>
<p>For one-to-one relationships, &quot;data&quot; can be either a single hashref, or undef. For one-to-many relationships, &quot;data&quot; can be an arrayref; an empty arrayref means 'clear the relationship'.</p> <h3>create_relationships</h3>
<pre>   create_relationships( type =&gt; $type, id =&gt; $id, rel_type =&gt; $rel_type, data =&gt; [{ ... }] )
</pre>
<p>Adds to the specified one-to-many relationship.</p> <h3>delete_relationships</h3>
<pre>   delete_relationships( type =&gt; $type, id =&gt; $id, rel_type =&gt; $rel_type, data =&gt; [{ ... }] )
</pre>
<p>Deletes from the specified one-to-many relationship.</p> <h2>Endpoint URI format</h2>
<p>By default, &quot;PONAPI::Client&quot; assumes urls on the endpoint are in this format:</p>

<pre>    retrieve_all:               /$type
    retrieve:                   /$type/$id
    retrieve_by_relationships:  /$type/$id/$rel_type
    retrieve_relationships:     /$type/$id/relationships/$rel_type
    create:                     /$type or /$type/$id
    delete:                     /$type/$id
    update:                     /$type/$id
    update_relationships:       /$type/$id/relationships/$rel_type
    create_relationships:       /$type/$id/relationships/$rel_type
    delete_relationships:       /$type/$id/relationships/$rel_type
    # Will generate a request to /foo/99
    $client-&gt;retrieve(
        type =&gt; 'foo',
        id   =&gt; 99,
    );
</pre>
<p>However, if another format is needed, two approaches are possible:</p> <h3>URI paths have a common prefix</h3>
<p>If all the endpoint urls have a common prefix, ala &quot;/v1/articles&quot; instead of simply &quot;/articles&quot;, then you can just set &quot;uri_base&quot; as needed:</p>

<pre>    $client-&gt;retrieve(
        type     =&gt; 'foo',
        id       =&gt; 99,
        uri_base =&gt; '/v1'
    );
</pre>
<p>We can also set this when creating the client; if done this way, all requests generated from this client will include the base:</p>

<pre>    my $new_client = PONAPI::Client-&gt;new(
        uri_base =&gt; '/v1',
        ...
    );
    # This will generate a request to /v1/foo/99
    $new_client-&gt;retrieve(
        type =&gt; 'foo',
        id   =&gt; 99,
    );
</pre> <h3>Completely different uris</h3>
<p>If the endpoint's expected formats are wildly different, you can specify &quot;uri_template&quot; with your request:</p>

<pre>    # Will generate a request to id_here_99_and_type_there/foo
    $client-&gt;retrieve(
        type =&gt; 'foo',
        id   =&gt; 99,
        uri_template =&gt; 'id_here_{id}_and_type_there/{type}'
    );
</pre>
<p>These placeholders are recognized:</p>
<ul> <li>type</li> <li>id</li> <li>rel_type</li>
</ul>
<p>This can only be done on a per-request basis.</p> <h2>AUTHORS</h2>
<ul> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Brian Fraser &lt;hugmeir@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019 by Mickey Nasriachi, Stevan Little, Brian Fraser.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
