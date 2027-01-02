---
title: "Metabase::Resource(3)"
name: "metabase-resource"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-resource/"
description: "Metabase::Resource – factory class for Metabase resource descriptors"
---

<p>Metabase::Resource – factory class for Metabase resource descriptors</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resource = Metabase::Resource-&gt;new(
    'cpan:///distfile/RJBS/Metabase-Fact-0.001.tar.gz',
  );
  my $resource_meta = $resource-&gt;metadata;
  my $typemap       = $resource-&gt;metadata_types;</code></pre><h2>DESCRIPTION</h2>
<p>Metabase is a framework for associating metadata with arbitrary resources. A Metabase can be used to store test reports, reviews, coverage analysis reports, reports on static analysis of coding style, or anything else for which Metabase::Fact types are constructed.</p>
<p>Resources in Metabase are URI's that consist of a scheme and scheme specific information. For example, a standard URI framework for a CPAN distribution is defined by the URI::cpan class.</p>

<pre>  cpan:///distfile/RJBS/URI-cpan-1.000.tar.gz
</pre>
<p>Metabase::Resource is a factory class for resource descriptors. It provide a common interface to extract scheme-specific indexing metadata from a scheme-specific resource subclass.</p>
<p>For example, the Metabase::Resource::cpan class will deconstruct the example above this into a Metabase resource metadata structure with the following elements:</p>

<pre>  type         =&gt; Metabase-Resource-cpan-distfile
  dist_file    =&gt; RJBS/URI-cpan-1.000.tar.gz
  cpan_id      =&gt; RJBS
  dist_name    =&gt; URI-cpan
  dist_version =&gt; 1.000
</pre>
<p>Only the &quot;type&quot; field is mandatory for all resources. The other fields are all specific to Metabase::Resource::cpan.</p> <h2>COMMON METHODS</h2> <h3>new</h3>
<pre>  my $resource = Metabase::Resource-&gt;new(
    'cpan:///distfile/RJBS/Metabase-Fact-0.001.tar.gz',
  );
</pre>
<p>Takes a single resource string argument and constructs a new Resource object from a resource subtype determined by the URI scheme. Throws an error if the required resource subclass is not available.</p> <h3>resource</h3>
<p>Returns the string used to initialize the resource object.</p> <h3>scheme</h3>
<p>Returns a string containing the scheme.</p> <h3>_cache (private)</h3>
<p>Returns a hash reference for subclasses to use to store data derived from the &quot;content&quot; string.</p> <h2>OVERLOADING</h2>
<p>Resources have stringification overloaded to call &quot;content&quot;. Equality (==) and inequality (!=) are overloaded to perform string comparison instead.</p> <h2>SUBCLASSING AND SUBCLASS METHODS</h2>
<p>Metabase::Resource relies on subclasses to implement scheme-specific parsing of the URI into relevant index metadata.</p>
<p>Subclasses SHOULD NOT implement a &quot;new&quot; constructor, as the Metabase::Resource constructor will load the subclass, construct the object, bless the object into the subclass, and then call &quot;validate&quot; on the object. Subclasses MAY store structured data derived from the content string during validation.</p>
<p>Subclasses SHOULD use the &quot;content&quot; method to access the resource string and the &quot;scheme&quot; method to access the scheme. Subclasses MAY use the &quot;_cache&quot; accessor to store derived metadata data. Subclasses MUST provide a &quot;metadata_types&quot; method to return data types for all elements stored in &quot;_cache&quot;.</p>
<p>All subclasses MUST implement the &quot;validate&quot;, &quot;metadata&quot; and &quot;metadata_types&quot; methods, as described below.</p>
<p>All methods MUST throw an exception if an error occurs.</p> <h3>validate</h3>
<pre>  $resource-&gt;validate
</pre>
<p>This method is called by the constructor. It SHOULD return true if the resource string is valid according to scheme-specific rules. It MUST die if the resource string is invalid.</p> <h3>metadata</h3>
<pre>  $meta = $resource-&gt;metadata;
</pre>
<p>This method MUST return a hash reference with resource-specific indexing metadata for the Resource. The key MUST be the name of the field for indexing. The &quot;scheme&quot; key MUST be present and the &quot;scheme&quot; value MUST be identical to the string from the &quot;scheme&quot; accessor. Other keys SHOULD provide dimensions to differentiate one resource from another in the context of &quot;scheme&quot;. If a scheme has subcategories, the key &quot;type&quot; SHOULD be used for the subcategory. Values MUST be simple scalars, not references.</p>
<p>Here is a hypothetical example of a &quot;metadata&quot; function for a metabase user resource like 'metabase:user:ec2726a4-070c-11df-a2e0-0018f34ec37c':</p>

<pre>  sub metadata {
    my $self = shift;
    my ($uuid) = $self =~ m{\Ametabase:user:(.+)\z};
    return {
      scheme  =&gt; 'metabase',
      type    =&gt; 'user',
      user    =&gt; $uuid,
    }
  }
</pre>
<p>Field names should be valid perl identifiers, consisting of alphanumeric characters or underscores. Hyphens and periods are allowed, but are not recommended.</p> <h3>metadata_types</h3>
<pre>  my $typemap = $resource-&gt;metadata_types;
</pre>
<p>This method is used to identify the datatypes of keys in the data structure provided by &quot;metadata&quot;. It MUST return a hash reference. It SHOULD contain a key for every key that could appear in the data structure generated by &quot;metadata&quot; and provide a value corresponding to a datatype for each key. It MAY contain keys that do not always appear in the result of &quot;metadata&quot;.</p>
<p>Data types are loosely based on Data::RX. Type SHOULD be one of the following:</p>

<pre>  '//str' -- indicates a value that should be compared stringwise
  '//num' -- indicates a value that should be compared numerically
</pre>
<p>Here is a hypothetical example of a &quot;metadata_types&quot; function for a metabase user resource like 'metabase:user:ec2726a4-070c-11df-a2e0-0018f34ec37c':</p>

<pre>  sub metadata_types {
    return {
      scheme  =&gt; '//str',
      type    =&gt; '//str',
      user    =&gt; '//str',
    }
  }
</pre>
<p>Consumers of &quot;metadata_types&quot; SHOULD assume that any &quot;metadata&quot; key not found in the result of &quot;metadata_types&quot; is a '//str' resource.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
