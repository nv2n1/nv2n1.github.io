---
title: "Catalyst::Action::Deserialize(3)"
name: "catalyst-action-deserialize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-deserialize/"
description: "Catalyst::Action::Deserialize – Deserialize Data in a Request"
---

<p>Catalyst::Action::Deserialize – Deserialize Data in a Request</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Controller::Bar;
    __PACKAGE__-&gt;config(
        'default'   =&gt; 'text/x-yaml',
        'stash_key' =&gt; 'rest',
        'map'       =&gt; {
            'text/x-yaml'        =&gt; 'YAML',
            'text/x-data-dumper' =&gt; [ 'Data::Serializer', 'Data::Dumper' ],
        },
    );
    sub begin :ActionClass('Deserialize') {}</code></pre><h2>DESCRIPTION</h2>
<p>This action will deserialize HTTP POST, PUT, OPTIONS and DELETE requests. It assumes that the body of the HTTP Request is a serialized object. The serializer is selected by introspecting the requests content-type header.</p>
<p>If you want deserialize any other HTTP method besides POST, PUT, OPTIONS and DELETE you can do this by setting the &quot;deserialize_http_methods&quot; list via &quot;action_args&quot;. Just modify the config in your controller and define a list of HTTP methods the deserialization should happen for:</p>

<pre>    __PACKAGE__-&gt;config(
        action_args =&gt; {
            '*' =&gt; {
                deserialize_http_methods =&gt; [qw(POST PUT OPTIONS DELETE GET)]
            }
        }
    );
</pre>
<p>See also &quot;action_args&quot; in Catalyst::Controller.</p>
<p>The specifics of deserializing each content-type is implemented as a plugin to Catalyst::Action::Deserialize. You can see a list of currently implemented plugins in Catalyst::Controller::REST.</p>
<p>The results of your Deserializing will wind up in $c-&gt;req-&gt;data. This is done through the magic of Catalyst::Request::REST.</p>
<p>While it is common for this Action to be called globally as a &quot;begin&quot; method, there is nothing stopping you from using it on a single routine:</p>

<pre>   sub foo :Local :Action('Deserialize') {}
</pre>
<p>Will work just fine.</p>
<p>When you use this module, the request class will be changed to Catalyst::Request::REST.</p> <h2>RFC 7231 Compliance Mode</h2>
<p>To maintain backwards compatibility with the module's original functionality, where it was assumed the deserialize and serialize content types are the same, an optional compliance mode can be enabled to break this assumption.</p>

<pre>    __PACKAGE__-&gt;config(
        'compliance_mode'    =&gt; 1,
        'default'            =&gt; 'text/x-yaml',
        'stash_key'          =&gt; 'rest',
        'map'                =&gt; {
            'text/x-yaml'        =&gt; 'YAML',
            'text/x-data-dumper' =&gt; [ 'Data::Serializer', 'Data::Dumper' ],
        },
        'deserialize_default =&gt; 'application/json',
        'deserialize_map'    =&gt; {
            'application/json'   =&gt; 'JSON',
        },
    );
</pre>
<p>Three extra keys are added to the controller configuration. compliance_mode, a boolean to enable the mode. And a parallel set of content type mappings 'deserialize_default' and 'deserialize_map' to mirror the default/map configuration keys.</p>
<p>The module will use the default/map keys when negotiating the serializing content type specified by the client in the Accept header. And will use the deserialize_default/deserialize_map in conjunction with the Content-Type header where the client is giving the content type being sent in the request.</p> <h2>CUSTOM ERRORS</h2>
<p>For building custom error responses when de-serialization fails, you can create an ActionRole (and use Catalyst::Controller::ActionRole to apply it to the &quot;begin&quot; action) which overrides &quot;unsupported_media_type&quot; and/or &quot;serialize_bad_request&quot; methods.</p> <h2>SEE ALSO</h2>
<p>You likely want to look at Catalyst::Controller::REST, which implements a sensible set of defaults for a controller doing REST.</p>
<p>Catalyst::Action::Serialize, Catalyst::Action::REST</p> <h2>AUTHORS</h2>
<p>See Catalyst::Action::REST for authors.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
