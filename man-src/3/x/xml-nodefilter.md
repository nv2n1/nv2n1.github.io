---
title: "XML::NodeFilter(3)"
name: "xml-nodefilter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-nodefilter/"
description: "XML::NodeFilter – Generic XML::NodeFilter Class"
---

<p>XML::NodeFilter – Generic XML::NodeFilter Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::NodeFilter;
  my $filter = XML::NodeFilter-&gt;new();
  $your_iterator-&gt;set_filter( $filter );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Filters are objects that know how to &quot;filter out&quot; nodes. If a NodeIterator or a TreeWalker is given a NodeFilter, it applies the filter before it returns the next node. If the filter says to accept the node, the traversal logic returns it; otherwise, traversal looks for the next node and pretends that the node was rejected was not there.&quot;</p>
<p>This definition is given by the DOM Traversal and Range Specification. It explains pretty well, what this class is for: A XML::NodeFilter will receive a node from a traversal object, such as XML::LibXML::Iterator is one and tells if the given node should be returned to the caller or not.</p>
<p>Although I refere only to XML::LibXML here, XML::NodeFilter is implemented more open, so it can be used with other DOM implementations as well.</p> <h3>The Spec And The Implementation</h3>
<p>The DOM Traversal and Range Specification just defines the contstants and <b>accept_node()</b> for a node filter. The XML::NodeFilter implementation also adds the <b>what_to_show()</b> function to the class definition, since I think that it is a filters job to decide which node-types should be shown and which not.</p>
<p>Also XML::NodeFilter adds two constants which are not part of the specification. The first one is <b>FILTER_DECLINED</b>. It tells the traversal logic, that it should apply another filter in order to decide if the node should be visible or not. While the spec only defines the traversal logic to have either one or no filter applied, it showed that it leads to cleaner code if more filter could be used in conjunktion. If a traversal logic finds a single filter that returns <b>FILTER_DECLINED</b>, it should be handled as a synonym of <b>FILTER_ACCEPT</b>. While <b>FILTER_ACCEPT</b> is finite and would cause all other not to be executed, <b>FILTER_DECLINED</b> gives one more flexibility.</p>
<p>The second extension of the specification is the <b>SHOW_NONE</b> symbol. It was added for operational completeness, so one can explicitly switch the node type filter off (means all node types are rejected). This will cause the two calls of what_to_show have a different result:</p>

<pre>  $filter-&gt;what_to_show( undef );     # will set SHOW_ALL
  $filter-&gt;what_to_show( SHOW_NONE ); # will not set SHOW_ALL
</pre>
<p>Infact <b>SHOW_NONE</b> is a NULL flag, that means it can be added to any list of flags without altering it.</p>

<pre>  $filter-&gt;what_to_show( SHOW_ELEMENT | SHOW_TEXT | SHOW_NONE );
</pre>
<p>is therefore identical to</p>

<pre>  $filter-&gt;what_to_show( SHOW_ELEMENT | SHOW_TEXT );
</pre>
<p><b>SHOW_NONE</b> is especially useful to avoid numerically or even more ugly uninitialized values while building such flag lists dynamically.</p> <h3>How To write a Node Filter with XML::NodeFilter?</h3>
<p>Actually writing a node filter becomes very simple with XML::NodeFilter: Simply inherit your specialized node filter from XML::NodeFilter and implement your implement the function <b>accept_node()</b>. This name is more perlish than the name given by the specification. If your implementation needs to stay very close to the specification, you can alternatively implement <b>acceptNode()</b>. Implementing both functions makes no sense, since <b>accept_node()</b> should be preferred by the traversal logic. Because of this <b>acceptNode()</b> will only be called if no <b>accept_node()</b> implementation was given.</p>
<p>Example:</p>

<pre>   package My::NodeFilter;
   use XML::NodeFilter qw(:results);
   use vars qw(@ISA);
   @ISA = qw(XML::NodeFilter);
   use XML::LibXML::Common;
   sub accept_node {
       my $filter = shift;
       my $node   = shift;
       unless ( $node-&gt;getNodeType == ELEMENT_NODE
                and defined $node-&gt;getNamespaceURI ) {
          # ignore node without a defined namespace
          return FILTER_REJECT;
       }
       return FILTER_DECLINED;
   }
   1;
</pre>
<p>This example shows a simple nodefilter that will reject any element without a namespace defined. Note that FILTER_DECLINED is returned if the node was not rejected. This allows a traversal logic to apply another filter on the nodes with a namespace defined. If your application needs to use different filters on the namespaced elements depending on the state where you want to traverse your DOM but you need always to ignore elements without a namespace such a filter will enshure that you need not to add redundant code to your filter or even to choose a base class.</p> <h3>How To make use of a XML::NodeFilter Filter?</h3>
<p>If you need to write some traversal code yourself, you should call the node filters <b>accept_node()</b> function to test if the logic should return the current node. A node is not returned if any filter retunrs FILTER_SKIP or FILTER_REJECT. In this case you need to reinvoke your traversal code.</p>
<p>The following code snippet shows how you can make use of XML::NodeFilter in your traversal logic:</p>

<pre>  use XML::NodeFilter qw(:results);
  #...
  sub traversal_logic {
      my $refnode = shift;
      my @filters = @_;
      my $node = undef;
      TRAVERSE: while (1) {
            my $state = FILTER_DECLINED;
            # your traversal logic
            # ...
            last TRAVERSE unless defined $node;
            FILTER: foreach my $filter ( @filters ) {
                $state = $filter-&gt;accept_node($node);
                last TRAVERSE if     $state == FILTER_ACCEPT;
                last FILTER   unless $state == FILTER_DECLINED;
                        last TRAVERSE if $state == FILTER_DECLINED;
      }
      return $node;
  }
</pre>
<p>As you see the traversal code will call only <b>accept_node()</b> on each filter. Still this will work fine with filters, that have <b>acceptNode()</b> implemented: XML::NodeFilter calls <b>acceptNode()</b> if the original <b>accept_node()</b> function is called. This ashures that filters that use function names conform to the specification will work as well.</p>
<p>Note that XML::NodeFilter uses as default return value of <b>accept_node()</b> FILTER_ACCEPT rather than FILTER_DECLINED. This is done so you can write 100% specification conform traversal and filter logic.</p> <h3>Functions</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>As the constructor of this class it accepts some parameters in form of a hash. This parameter hash will be blessed into a hash reference. The only parameter used by the class itself is <b>-show</b>. This parameter may hold a bitmask of node filter flags as described below or a hash reference containing the same information. <p>If <b>-show</b> is omitted SHOW_ALL is assumed as default.</p> </dd> 
<dt><b>what_to_show()</b></dt> 
<dd>This function is added to the filter class, rather than assuming it is available directly from within a traversal logic. <b>what_to_show()</b> takes either a bitmask or a hash that holds the information what nodes should be filtered. <p>If <b>what_to_show()</b> is called without any parameter, it simply returns the bitmaks in scalar context; if called in array context it returns a hash containing the corresponding information: If a bit is set in the bitmask the corresponding key has the value 1; otherwise it has the value 0.</p> </dd> 
<dt><b>accept_node()</b></dt> 
<dd>This function is used to tell a calling traversal function if a given node should be returned to the caller or should be skipped. It has four possible return values: <p>FILTER_DECLINED to indicate that the filter itself would accept if no other (less significant) filters rejects or skips it. <b>NOTE</b> FILTER_DECLINED is not defined by the spec.</p> <p>FILTER_ACCEPT to indicate that a node is accepted regardless what other filters may indicate.</p> <p>FILTER_SKIP to indicate a node is skipped, but its descendants should be still available.</p> <p>FILTER_REJECT to indicate a node and all its descendants should be skipped by the traversal logic.</p> <p>By default <b>accept_node()</b> returns FILTER_ACCEPT.</p> </dd> 
<dt><b>acceptNode()</b></dt> 
<dd>Alternative function for <b>accept_node()</b>. This is only available for spec conformance. Any traversal logic should request <b>accept_node()</b>. Node filter implementations may choose either to implement <b>accept_node()</b> or <b>acceptNode()</b>. Implementing both makes no sense at all!</dd>
</dl> <h3>Constants</h3>
<ul> <li>FILTER_DECLINED (0) <p>Additional symbol to allow stacked node filters.</p> </li> <li>FILTER_ACCEPT (1) <p>Defined by the specification</p> </li> <li>FILTER_SKIP (2) <p>Defined by the specification</p> </li> <li>FILTER_REJECT (3) <p>Defined by the specification</p> </li> <li>SHOW_ALL <p>Defined by the specification</p> </li> <li>SHOW_ELEMENT <p>Defined by the specification</p> </li> <li>SHOW_ATTRIBUTE <p>Defined by the specification</p> </li> <li>SHOW_TEXT <p>Defined by the specification</p> </li> <li>SHOW_CDATA_SECTION <p>Defined by the specification</p> </li> <li>SHOW_ENTITY_REFERENCE <p>Defined by the specification</p> </li> <li>SHOW_ENTITY <p>Defined by the specification</p> </li> <li>SHOW_PROCESSING_INSTRUCTION <p>Defined by the specification</p> </li> <li>SHOW_COMMENT <p>Defined by the specification</p> </li> <li>SHOW_DOCUMENT <p>Defined by the specification</p> </li> <li>SHOW_DOCUMENT_TYPE <p>Defined by the specification</p> </li> <li>SHOW_DOCUMENT_FRAGMENT <p>Defined by the specification</p> </li> <li>SHOW_NOTATION <p>Defined by the specification</p> </li> <li>SHOW_NONE <p>Additional symbol to indicate a NULL filter. This is for operational completeness.</p> </li> <li>@FLAGNAMES <p>Contains the names of the FLAGS used by <b>what_to_show()</b>. The combining symbols SHOW_ALL and SHOW_NONE are not included by this list.</p> </li> <li>%FLAGMAPPING <p>This hash mapps flagnames (as listed by @FLAGNAMES) to their predefined values. The combining symbols SHOW_ALL and SHOW_NONE are not included by this list.</p> <p><b>NOTE:</b> @FLAGNAMES and %FALGMAPPING are not exported. To make use of them you have to use the fully quallified namespace as follows</p>  <pre>  # gives the value of the SHOW_ELEMENT.
  my $flag = $XML::NodeFilter::FLAGMAPPING{SHOW_ELEMENT};
    </pre> </li>
</ul> <h2>EXPORTS</h2>
<p>XML::NodeFilter will not export any symbols at all. Instead it gives two tags: ':results' and ':flags'.</p>
<dl> 
<dt>:results</dt> 
<dd>This tag exports the FILTER_* constants. This is useful to avoid hardcoded numerical values within the filter code or the traversal logic. These symbols are used by <b>accept_node()</b> and are required to indicate the state</dd> 
<dt>:flags</dt> 
<dd>Exports SHOW_* flags. Import these symbols if <b>what_to_show()</b> should be used conform to the specification rather than using named parameters.</dd>
</dl>
<p>Alternatively you might import ':all' to get all symbols exported by both of the tags just described.</p> <h2>AUTHOR</h2>
<p>Christian Glahn, &lt;christian.glahn@uibk.ac.at&gt;</p> <h2>SEE ALSO</h2>
<p>perl, XML::LibXML::Iterator, XML::LibXML::NodeFilter</p>
<p>W3C DOM Level 2 Traversal and Range Specification</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(c) 2002, Christian Glahn. All rights reserved.</p>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
