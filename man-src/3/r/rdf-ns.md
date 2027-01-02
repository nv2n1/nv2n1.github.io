---
title: "RDF::NS(3)"
name: "rdf-ns"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-ns/"
description: "RDF::NS – Just use popular RDF namespace prefixes from prefix.cc"
---

<p>RDF::NS – Just use popular RDF namespace prefixes from prefix.cc</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::NS '20230619';              # check at compile time
  my $ns = RDF::NS-&gt;new('20230619');   # check at runtime
  $ns-&gt;foaf;               # http://xmlns.com/foaf/0.1/
  $ns-&gt;foaf_Person;        # http://xmlns.com/foaf/0.1/Person
  $ns-&gt;foaf('Person');     # http://xmlns.com/foaf/0.1/Person
  $ns-&gt;uri('foaf:Person'); # http://xmlns.com/foaf/0.1/Person
  use RDF::NS;             # get rid if typing '$' by defining a constant
  use constant NS =&gt; RDF::NS-&gt;new('20111208');
  NS-&gt;foaf_Person;         # http://xmlns.com/foaf/0.1/Person
  $ns-&gt;SPAQRL('foaf');     # PREFIX foaf: &lt;http://xmlns.com/foaf/0.1/&gt;
  $ns-&gt;TTL('foaf');        # @prefix foaf: &lt;http://xmlns.com/foaf/0.1/&gt; .
  $ns-&gt;XMLNS('foaf');      # xmlns:foaf="http://xmlns.com/foaf/0.1/"
  # load your own mapping from a file
  $ns = RDF::NS-&gt;new("mapping.txt");
  # select particular mappings
  %map = $ns-&gt;SELECT('rdf,dc,foaf');
  $uri = $ns-&gt;SELECT('foo|bar|doz'); # returns first existing namespace
  # instances of RDF::NS are just blessed hash references
  $ns-&gt;{'foaf'};           # http://xmlns.com/foaf/0.1/
  bless { foaf =&gt; 'http://xmlns.com/foaf/0.1/' }, 'RDF::NS';
  print (scalar keys %$ns) . "prefixes\n";
  $ns-&gt;COUNT;              # also returns the number of prefixes</code></pre><h2>DESCRIPTION</h2>
<p>Hardcoding URI namespaces and prefixes for RDF applications is neither fun nor maintainable. In the end we all use more or less the same prefix definitions, as collected at &lt;http://prefix.cc&gt;. This module includes all these prefixes as defined at specific snapshots in time. These snapshots correspond to version numbers of this module. By selecting particular versions, you make sure that changes at prefix.cc won't affect your programs.</p>
<p>The command line client rdfns is installed automatically with this module:</p>

<pre>  $ rdfns rdf,foaf.ttl
  @prefix foaf: &lt;http://xmlns.com/foaf/0.1/&gt; .
  @prefix rdf: &lt;http://www.w3.org/1999/02/22-rdf-syntax-ns#&gt; .
</pre>
<p>This module does not require RDF::Trine, which is recommended nevertheless. (at least version 0.140). If you prefer RDF::NS to return instances of RDF::Trine::Node::Resource instead of plain strings, use RDF::NS::Trine. RDF::NS::URIS is a similar module that returns instances of URI.</p>
<p>The code repository of this module contains an update script &lt;https://github.com/nichtich/RDF-NS/blob/master/update.pl&gt; to download the current prefix-namespace mappings from &lt;http://prefix.cc&gt;.</p> <h2>GENERAL METHODS</h2>
<p>In most cases you only need the following lowercase methods.</p> <h3>new ( [ $file_or_date ] [ %options ] )</h3>
<p>Create a new namespace mapping from a selected file, date, or hash reference. The special string &quot;any&quot; or the value 1 can be used to get the newest mapping, but you should better select a specific version, as mappings can change, violating backwards compatibility. Supported options include &quot;warn&quot; to enable warnings and &quot;at&quot; to specify a date.</p> <h3>&quot;<i>prefix</i>&quot;</h3>
<p>Returns the namespace for <i>prefix</i> if namespace prefix is defined. For instance &quot;$ns-&gt;foaf&quot; returns &quot;http://xmlns.com/foaf/0.1/&quot;.</p> <h3>&quot;<i>prefix_name</i>&quot;</h3>
<p>Returns the namespace plus local name, if namespace prefix is defined. For instance &quot;$ns-&gt;foaf_Person&quot; returns &quot;http://xmlns.com/foaf/0.1/Person&quot;.</p> <h3>uri ( $short | &quot;&lt;$URI&gt;&quot; )</h3>
<p>Expand a prefixed URI, such as &quot;foaf:Person&quot; or &quot;foaf_Person&quot;. Alternatively you can expand prefixed URIs with method calls, such as &quot;$ns-&gt;foaf_Person&quot;. If you pass an URI wrapped in &quot;&lt;&quot; and &quot;&gt;&quot;, it will not be expanded but returned as given.</p> <h2>SERIALIZATION METHODS</h2> <h3>TTL ( prefix[es] )</h3>
<p>Returns a Turtle/Notation3 @prefix definition or a list of such definitions in list context. Prefixes can be passed as single arguments or separated by commas, vertical bars, and spaces.</p> <h3>SPARQL ( prefix[es] )</h3>
<p>Returns a SPARQL PREFIX definition or a list of such definitions in list context. Prefixes can be passed as single arguments or separated by commas, vertical bars, and spaces.</p> <h3>XMLNS ( prefix[es] )</h3>
<p>Returns an XML namespace declaration or a list of such declarations in list context. Prefixes can be passed as single arguments or separated by commas, vertical bars, and spaces.</p> <h3>TXT ( prefix[es] )</h3>
<p>Returns a list of tabular-separated prefix-namespace-mappings.</p> <h3>BEACON ( prefix[es] )</h3>
<p>Returns a list of BEACON format prefix definitions (not including prefixes).</p> <h2>LOOKUP METHODS</h2> <h3>PREFIX ( $uri )</h3>
<p>Get a prefix of a namespace URI, if it is defined. This method does a reverse lookup which is less performant than the other direction. If multiple prefixes are defined, the first in sorted order is returned. If you need to call this method frequently and with deterministic response, better create a reverse hash (method REVERSE).</p> <h3>PREFIXES ( $uri )</h3>
<p>Get all known prefixes of a namespace URI in sorted order.</p> <h3>REVERSE</h3>
<p>Calling &quot;$ns-&gt;REVERSE&quot; is equal to &quot;RDF::SN-&gt;new($ns)&quot;. See RDF::SN for details.</p> <h3>SELECT ( prefix[es] )</h3>
<p>In list context, returns a sorted list of prefix-namespace pairs, which can be used to assign to a hash. In scalar context, returns the namespace of the first prefix that was found. Prefixes can be passed as single arguments or separated by commas, vertical bars, and spaces.</p> <h2>INTERNAL METHODS</h2> <h3>SET ( $prefix =&gt; $namespaces [, $warn ] )</h3>
<p>Set or add a namespace mapping. Errors are ignored unless enabled as warnings with the third argument. Returns true if the mapping was successfully added.</p> <h3>MAP ( $code [, prefix[es] ] )</h3>
<p>Internally used to map particular or all prefixes. Prefixes can be selected as single arguments or separated by commas, vertical bars, and spaces. In scalar context, $_ is set to the first existing prefix (if found) and $code is called. In list context, found prefixes are sorted at mapped with $code.</p> <h3>GET ( $uri )</h3>
<p>This method is used internally to create URIs as return value of the URI method and all lowercase shortcut methods, such as &quot;foaf_Person&quot;. By default it just returns $uri unmodified.</p> <h2>SEE ALSO</h2>
<p>There are several other CPAN modules to deal with IRI namespaces, for instance RDF::Trine::Namespace, RDF::Trine::NamespaceMap, URI::NamespaceMap, RDF::Prefixes, RDF::Simple::NS, RDF::RDFa::Parser::Profile::PrefixCC, Class::RDF::NS, XML::Namespace, XML::CommonNS etc.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013- by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
