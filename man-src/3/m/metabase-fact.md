---
title: "Metabase::Fact(3)"
name: "metabase-fact"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-fact/"
description: "Metabase::Fact – base class for Metabase Facts"
---

<p>Metabase::Fact – base class for Metabase Facts</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  # defining the fact class
  package MyFact;
  use Metabase::Fact::Hash;
  our @ISA = qw/Metabase::Fact::Hash/;
  # using the fact class
  my $fact = TestReport-&gt;new(
    resource   =&gt; 'RJBS/Metabase-Fact-0.001.tar.gz',
    content    =&gt; {
      status =&gt; 'FAIL',
      time   =&gt; 3029,
    },
  );
  $client-&gt;send_fact($fact);</code></pre><h2>DESCRIPTION</h2>
<p>Metabase is a framework for associating content and metadata with arbitrary resources. A Metabase can be used to store test reports, reviews, coverage analysis reports, reports on static analysis of coding style, or anything else for which datatypes are constructed.</p>
<p>Metabase::Fact is a base class for Facts (really opinions or analyses) that can be sent to or retrieved from a Metabase repository.</p> <h3>Structure of a Fact object</h3>
<p>A Fact object associates a &quot;content&quot; attribute with a &quot;resource&quot; attribute and a &quot;creator&quot; attribute.</p>
<p>The &quot;resource&quot; attribute must be in a URI format that can be validated via a Metabase::Resource subclass. The &quot;content&quot; attribute is an opaque scalar with subclass-specific meaning. The &quot;creator&quot; attribute is a URI with a &quot;metabase:user&quot; scheme and type (see Metabase::Resource::metabase).</p>
<p>Facts have three sets of metadata associate with them. Metadata are generally for use in indexing, searching and managing Facts.</p>
<ul> <li>&quot;core metadata&quot; describe universal properties of all Facts and are used to submit, store, manage and retrieve Facts within the Metabase framework.</li> <li>&quot;resource metadata&quot; describe index properties derived from the &quot;resource&quot; attribute. (As these can be regenerated from the &quot;resource&quot; -- which is part of &quot;core metadata&quot; -- they are not stored with a serialized Fact.)</li> <li>&quot;content metadata&quot; describe index properties derived from the &quot;content&quot; attribute. (As these can be regenerated from the &quot;content&quot; -- which is part of &quot;core metadata&quot; -- they are not stored with a serialized Fact.)</li>
</ul>
<p>Each of the three metadata sets has an associated accessor: &quot;core_metadata&quot;, &quot;resource_metadata&quot; and &quot;content_metadata&quot;.</p>
<p>Each of the three sets also has an accessor that returns a hashref with a data type for each possible element in the set: &quot;core_metadata_types&quot;, &quot;resource_metadata_types&quot; and &quot;content_metadata_types&quot;.</p>
<p>Data types are loosely based on Data::RX. For example:</p>

<pre>  '//str'  -- indicates a value that should be compared stringwise
  '//num'  -- indicates a value that should be compared numerically
  '//bool' -- indicates a valut that is true or false
</pre>
<p>When searching on metadata, you must join the set name to the metadata element name with a period character. For example:</p>

<pre>  core.guid
  core.creator
  core.resource
  resource.scheme
  content.size
  content.score
</pre> <h2>ATTRIBUTES</h2>
<p>Unless otherwise noted, all attributes are read-only and are either provided as arguments to the constructor or are generated during construction. All attributes (except &quot;content&quot;) are also part of &quot;core metadata&quot;.</p> <h3>Arguments provided to new</h3>
<p><i>content (required)</i></p>
<p>A reference to the actual information associated with the fact. The exact form of the content is up to each Fact class to determine.</p>
<p><i>resource (required)</i></p>
<p>The canonical resource (URI) the Fact relates to. For CPAN distributions, this would be a &quot;cpan:///distfile/...&quot; URI. (See URI::cpan.) The associated accessor returns a Metabase::Resource subclass.</p>
<p><i>creator (optional)</i></p>
<p>A Metabase::User::Profile URI that indicates the creator of the Fact. If not set during Fact creation, it will be set by the Metabase when a Fact is submitted based on the submitter Profile. The &quot;set_creator&quot; mutator may be called to set &quot;creator&quot;, but only if it is not previously set. The associated accessor returns a Metabase::Resource subclass or &quot;undef&quot; if the creator has not been set.</p>
<p><i>guid (optional)</i></p>
<p>The Fact object's Globally Unique IDentifier. This is generated automatically if not provided. Generally, users should not provide a &quot;guid&quot; argument, but it is permitted for use in special cases where a non-random &quot;guid&quot; is necessary.</p> <h3>Generated during construction</h3>
<p>These attributes are generated automatically during the call to &quot;new&quot;.</p>
<p><i>type</i></p>
<p>The class name, with double-colons converted to dashes to be more URI-friendly. e.g. &quot;Metabase::Fact&quot; would be &quot;Metabase-Fact&quot;.</p>
<p><i>schema_version</i></p>
<p>The &quot;schema_version&quot; of the Fact subclass that created the object. This may or may not be the same as the current &quot;schema_version&quot; of the class if newer versions of the class have been released since the object was created.</p>
<p><i>creation_time</i></p>
<p>Fact creation time in UTC expressed in extended ISO 8601 format with a &quot;Z&quot; (Zulu) suffix. For example:</p>

<pre>  2010-01-10T12:34:56Z
</pre>
<p><i>update_time</i></p>
<p>When the fact was created, stored or otherwise updated, expressed an ISO 8601 UTC format as with &quot;creation_time&quot;. The &quot;touch&quot; method may be called at any time to update the value to the current time. This attribute generally only has local significance within a particular Metabase repository. For example, it may be used to sort Facts by when they were stored or changed in a Metabase.</p>
<p><i>valid</i></p>
<p>A boolean value indicating whether the fact is considered valid. It defaults to true. The &quot;set_valid&quot; method may be called to change the &quot;valid&quot; property, for example, to mark a fact invalid rather than deleting it. The value of &quot;valid&quot; is always normalized to return &quot;1&quot; for true and &quot;0&quot; for false.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  $fact = MyFact-&gt;new(
    resource =&gt; 'AUTHORID/Foo-Bar-1.23.tar.gz',
    content =&gt; $content_structure,
  );
</pre>
<p>Constructs a new Fact. The &quot;resource&quot; and &quot;content&quot; attributes are required. No other attributes should be provided to &quot;new&quot; except &quot;creator&quot;.</p> <h2>CLASS METHODS</h2> <h3>type</h3>
<pre>  $type = MyFact-&gt;type;
</pre>
<p>The &quot;type&quot; accessor may also be called as a class method.</p> <h3>class_from_type</h3>
<pre>  $class = MyFact-&gt;class_from_type( $type );
</pre>
<p>A utility function to invert the operation of the &quot;type&quot; method.</p> <h3>upgrade_fact</h3>
<pre>  MyFact-&gt;upgrade_fact( $struct );
</pre>
<p>This method will be called when initializing a fact from a data structure that claims to be of a schema version other than the schema version reported by the loaded class's &quot;default_schema_version&quot; method. It will be passed the hashref of args being used to initialized the fact object (generally the output of &quot;as_struct&quot; from an older version), and should alter that hash in place.</p> <h3>default_schema_version</h3>
<pre>  $version = MyFact-&gt;default_schema_version;
</pre>
<p>Defaults to 1. Subclasses should override this method if they make a backwards-incompatible change to the internals of the content attribute. Schema version numbers should be monotonically-increasing integers. The default schema version is used to set an objects schema_version attribution on creation.</p> <h2>PERSISTENCE METHODS</h2>
<p>The following methods are implemented by Metabase::Fact and subclasses generally should not need to override them.</p> <h3>save</h3>
<pre>  $fact-&gt;save($filename);
</pre>
<p>This method writes out the fact to a file in JSON format. If the file cannot be written, an exception is raised. If the save is successful, a true value is returned. Internally, it calls &quot;as_json&quot;.</p> <h3>load</h3>
<pre>  my $fact = Metabase::Fact-&gt;load($filename);
</pre>
<p>This method loads a fact from a JSON format file and returns it. If the file cannot be read or is not valid JSON, and exception is thrown. Internally, it calls &quot;from_json&quot;.</p> <h3>as_json</h3>
<p>This returns a JSON string containing the serialized object. Internally, it calls &quot;as_struct&quot;.</p> <h3>from_json</h3>
<p>This method regenerates a fact from a JSON string generated by &quot;as_json&quot;. Internally, it calls &quot;from_struct&quot;.</p> <h3>as_struct</h3>
<p>This returns a simple data structure that represents the fact and can be used for transmission over the wire. It serializes the content and core metadata, but not other metadata, which should be recomputed by the receiving end.</p> <h3>from_struct</h3>
<pre>  my $fact = Metabase::Fact-&gt;from_struct( $struct );
</pre>
<p>This takes the output of the &quot;as_struct&quot; method and reconstitutes a Fact object. If the class the struct represents is not loaded, &quot;from_struct&quot; will attempt to load the class or will throw an error.</p> <h2>OBJECT METHODS</h2>
<p>The following methods are implemented by Metabase::Fact and subclasses generally should not need to override them.</p> <h3>core_metadata</h3>
<p>This returns a hashref containing the fact's core metadata. This includes things like the guid, creation time, described resource, and so on.</p> <h3>core_metadata_types</h3>
<p>This returns a hashref of types for each core metadata element</p> <h3>resource_metadata</h3>
<p>This method returns metadata describing the resource.</p> <h3>resource_metadata_types</h3>
<p>This returns a hashref of types for each resource metadata element</p> <h3>set_creator</h3>
<pre>  $fact-&gt;set_creator($profile_uri);
</pre>
<p>This method sets the &quot;creator&quot; core metadata for the core metadata for the fact. If the fact's &quot;creator&quot; is already set, an exception will be thrown.</p> <h3>set_valid</h3>
<pre>  $fact-&gt;set_valid(0);
</pre>
<p>This method sets the &quot;valid&quot; core metadata to a boolean value.</p> <h3>touch</h3>
<pre>  $fact-&gt;touch
</pre>
<p>This method sets the &quot;update_time&quot; core metadata for the core metadata for the fact to the current time in ISO 8601 UTC format with a trailing &quot;Z&quot; (Zulu) suffice.</p> <h2>ABSTRACT METHODS</h2>
<p>Methods marked as <i>required</i> must be implemented by a Fact subclass. (The version in Metabase::Fact will die with an error if called.)</p>
<p>In the documentation below, the terms <i>must</i>, <i>must not</i>, <i>should</i>, etc. have their usual RFC 2119 meanings.</p>
<p>These methods MUST throw an exception if an error occurs.</p> <h3>content_as_bytes</h3>
<p><b>required</b></p>

<pre>  $string = $fact-&gt;content_as_bytes;
</pre>
<p>This method MUST serialize a Fact's content as bytes in a scalar and return it. The method for serialization is up to the individual fact class to determine. Some common subclasses are available to handle serialization for common data types. See Metabase::Fact::Hash and Metabase::Fact::String.</p> <h3>content_from_bytes</h3>
<p><b>required</b></p>

<pre>  $content = $fact-&gt;content_from_bytes( $string );
  $content = $fact-&gt;content_from_bytes( \$string );
</pre>
<p>Given a scalar, this method MUST regenerate and return the original content data structure. It MUST accept either a string or string reference as an argument. It MUST NOT overwrite the Fact's content attribute directly.</p> <h3>content_metadata</h3>
<p><b>optional</b></p>

<pre>  $content_meta = $fact-&gt;content_metadata;
</pre>
<p>If provided, this method MUST return a hash reference with content-specific indexing metadata. The key MUST be the name of the field for indexing and SHOULD provide dimensions to differentiate one set of content from another. Values MUST be simple scalars, not references.</p>
<p>Here is a hypothetical example of &quot;content_metadata&quot; for an image fact:</p>

<pre>  sub content_metadata {
    my $self = shift;
    return {
      width   =&gt; _compute_width  ( $self-&gt;content ),
      height  =&gt; _compute_height ( $self-&gt;content ),
      caption =&gt; _extract_caption( $self-&gt;content ),
    }
  }
</pre>
<p>Field names should be valid perl identifiers, consisting of alphanumeric characters or underscores. Hyphens and periods are allowed, but are not recommended.</p> <h3>content_metadata_types</h3>
<p><b>optional</b></p>

<pre>  my $typemap = $fact-&gt;content_metadata_types;
</pre>
<p>This method is used to identify the datatypes of keys in the data structure provided by &quot;content_metadata&quot;. If provided, it MUST return a hash reference. It SHOULD contain a key for every key that could appear in the data structure generated by &quot;content_metadata&quot; and provide a value corresponding to a datatype for each key. It MAY contain keys that do not always appear in the result of &quot;content_metadata&quot;.</p>
<p>Data types are loosely based on Data::RX. Type SHOULD be one of the following:</p>

<pre>  '//str' -- indicates a value that should be compared stringwise
  '//num' -- indicates a value that should be compared numerically
  '//bool' -- indicates a boolean value where &quot;1&quot; is true and &quot;0&quot; is false
</pre>
<p>Here is a hypothetical example of &quot;content_metadata_types&quot; for an image fact:</p>

<pre>  sub content_metadata_types {
    return {
      width   =&gt; '//num',
      height  =&gt; '//num',
      caption =&gt; '//str',
    }
  }
</pre>
<p>Consumers of &quot;content_metadata_types&quot; SHOULD assume that any &quot;content_metadata&quot; key not found in the result of &quot;content_metadata_types&quot; is a '//str' resource.</p> <h3>validate_content</h3>
<p><b>required</b></p>

<pre> eval { $fact-&gt;validate_content };
</pre>
<p>This method SHOULD check for the validity of content within the Fact. It MUST throw an exception if the fact content is invalid. (The return value is ignored.)</p> <h3>validate_resource</h3>
<p><b>optional</b></p>

<pre> eval { $fact-&gt;validate_resource };
</pre>
<p>This method SHOULD check whether the resource type is relevant for the Fact subclass. It SHOULD use Metabase::Resource to create a resource object and evaluate the resource object scheme and type. It MUST throw an exception if the resource type is invalid. Otherwise, it MUST return a valid Metabase::Resource subclass. For example:</p>

<pre>  sub validate_resource {
    my ($self) = @_;
    # Metabase::Resource-&gt;new dies if invalid
    my $obj = Metabase::Resource-&gt;new($self-&gt;resource);
    if ($obj-&gt;scheme eq 'cpan' &amp;&amp; $obj-&gt;type eq 'distfile') {
      return $obj;
    }
    else {
      my $fact_type = $self-&gt;type;
      Carp::confess(&quot;'$resource' does not apply to '$fact_type'&quot;);
    }
  }
</pre>
<p>The default &quot;validate_resource&quot; accepts any resource that can initialize a &quot;Metabase::Resource&quot; object.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Metabase-Fact/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Metabase-Fact&gt;</p>

<pre>  git clone https://github.com/dagolden/Metabase-Fact.git
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Nathan Gary Glenn &lt;nglenn@cpan.org&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
