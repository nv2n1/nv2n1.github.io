---
title: "Catalyst::Action::Serialize(3)"
name: "catalyst-action-serialize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-serialize/"
description: "Catalyst::Action::Serialize – Serialize Data in a Response"
---

<p>Catalyst::Action::Serialize – Serialize Data in a Response</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Controller::Bar;
    __PACKAGE__-&gt;config(
        'default'   =&gt; 'text/x-yaml',
        'stash_key' =&gt; 'rest',
        'map'       =&gt; {
            'text/html'          =&gt; [ 'View', 'TT', ],
            'text/x-yaml'        =&gt; 'YAML',
            'text/x-data-dumper' =&gt; [ 'Data::Serializer', 'Data::Dumper' ],
        }
    );
    sub end :ActionClass('Serialize') {}</code></pre><h2>DESCRIPTION</h2>
<p>This action will serialize the body of an HTTP Response. The serializer is selected by introspecting the HTTP Requests content-type header.</p>
<p>It requires that your Catalyst controller is properly configured to set up the mapping between Content Type's and Serialization classes.</p>
<p>The specifics of serializing each content-type is implemented as a plugin to Catalyst::Action::Serialize.</p>
<p>Typically, you would use this ActionClass on your &quot;end&quot; method. However, nothing is stopping you from choosing specific methods to Serialize:</p>

<pre>  sub foo :Local :ActionClass('Serialize') {
     .. populate stash with data ..
  }
</pre>
<p>When you use this module, the request class will be changed to Catalyst::Request::REST.</p> <h2>CONFIGURATION</h2> <h3>map</h3>
<p>Takes a hashref, mapping Content-Types to a given serializer plugin.</p> <h3>default</h3>
<p>This is the 'fall-back' Content-Type if none of the requested or acceptable types is found in the &quot;map&quot;. It must be an entry in the &quot;map&quot;.</p> <h3>stash_key</h3>
<p>Specifies the key of the stash entry holding the data that is to be serialized. So if the value is &quot;rest&quot;, we will serialize the data under:</p>

<pre>  $c-&gt;stash-&gt;{'rest'}
</pre> <h3>content_type_stash_key</h3>
<p>Specifies the key of the stash entry that optionally holds an overriding Content-Type. If set, and if the specified stash entry has a valid value, then it takes priority over the requested content types.</p>
<p>This can be useful if you want to dynamically force a particular content type, perhaps for debugging.</p> <h2>HELPFUL PEOPLE</h2>
<p>Daisuke Maki pointed out that early versions of this Action did not play well with others, or generally behave in a way that was very consistent with the rest of Catalyst.</p> <h2>CUSTOM ERRORS</h2>
<p>For building custom error responses when serialization fails, you can create an ActionRole (and use Catalyst::Controller::ActionRole to apply it to the &quot;end&quot; action) which overrides &quot;unsupported_media_type&quot; and/or &quot;serialize_bad_request&quot; methods.</p> <h2>SEE ALSO</h2>
<p>You likely want to look at Catalyst::Controller::REST, which implements a sensible set of defaults for doing a REST controller.</p>
<p>Catalyst::Action::Deserialize, Catalyst::Action::REST</p> <h2>AUTHORS</h2>
<p>See Catalyst::Action::REST for authors.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
