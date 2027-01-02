---
title: "Wiki::Toolkit::Search::Lucy(3)"
name: "wiki-toolkit-search-lucy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-search-lucy/"
description: "Wiki::Toolkit::Search::Lucy – Use Lucy to search your Wiki::Toolkit wiki."
---

<p>Wiki::Toolkit::Search::Lucy – Use Lucy to search your Wiki::Toolkit wiki.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $search = Wiki::Toolkit::Search::Lucy-&gt;new( path =&gt; "/var/lucy/wiki" );
  my %wombat_nodes = $search-&gt;search_nodes( "wombat" );</code></pre><p>Provides Lucy-based search methods for Wiki::Toolkit.</p><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $search = Wiki::Toolkit::Search::Lucy-&gt;new(
      path =&gt; &quot;/var/lucy/wiki&quot;,
      metadata_fields =&gt; [ &quot;category&quot;, &quot;locale&quot;, &quot;address&quot; ],
      boost =&gt; { title =&gt; 2.5 },
      content_munger =&gt; sub {
                            my $content = shift;
                            $content =~ s/secretword//gs;
                            return $content;
                        },
      node_filter =&gt; sub {
                         my %args = @_;
                         return $args{content} =~ /REDIRECT/ ? 0 : 1;
                        },
  );
    </pre> <p>The &quot;path&quot; parameter is mandatory. &quot;path&quot; must be a directory for storing the indexed data. It should exist and be writeable.</p> <p>The other four parameters are optional:</p> <p>&quot;metadata_fields&quot; should be a reference to an array of metadata field names.</p> <p>&quot;boost&quot; should be a reference to a hash in which the keys are fields and the values are numbers - see Lucy::Plan::FieldType for more info. Only &quot;title&quot; is currently supported as a field value.</p> <p>&quot;content_munger&quot; should be a reference to a subroutine which takes the node content as a string and returns another string which will be indexed in place of the original content.</p> <p>&quot;node_filter&quot; should be a reference to a subroutine which takes the named arguments &quot;node&quot;, &quot;content&quot;, and &quot;metadata&quot; and returns either true (yes, index this node) or false (no, don't index this node).</p> <p>Content munging takes place BEFORE node filtering.</p> </dd> 
<dt><b>index_node</b></dt> 
<dd> <pre>  $search-&gt;index_node( $node, $content, $metadata );
    </pre> <p>Indexes or reindexes the given node in the search engine indexes. You must supply both the node name and its content, but metadata is optional.</p> <p>If you do supply metadata, it should be a reference to a hash where the keys are the names of the metadata fields and the values are either scalars or references to arrays of scalars. For example:</p>  <pre>  $search-&gt;index_node( &quot;Calthorpe Arms&quot;, &quot;Nice pub in Bloomsbury.&quot;,
                       { category =&gt; [ &quot;Pubs&quot;, &quot;Bloomsbury&quot; ],
                         postcode =&gt; &quot;WC1X 8JR&quot; } );
    </pre> <p>Only those metadata fields which were supplied to -&gt;new will be taken notice of - others will be silently ignored.</p> <p>If &quot;content_munger&quot; has been supplied to &quot;new&quot; as a subroutine reference, then $content will be run through this before indexing.</p> <p>If &quot;node_filter&quot; has been supplied to &quot;new&quot; as a subroutine reference, then this will be used to check whether the node should be indexed or ignored.</p> <p>Content munging takes place BEFORE node filtering.</p> </dd> 
<dt><b>search_nodes</b></dt> 
<dd> <pre>  # Find all the nodes which contain the word 'expert'.
  my %results = $search-&gt;search_nodes( &quot;expert&quot; );
    </pre> <p>Returns a (possibly empty) hash whose keys are the node names and whose values are the scores.</p> <p>Defaults to AND searches (if $and_or is not supplied, or is anything other than &quot;OR&quot; or &quot;or&quot;).</p> <p>Searches are case-insensitive.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Search::Base.</p>
