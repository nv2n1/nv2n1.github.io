---
title: "XML::LibXML::XPathContext(3)"
name: "xml-libxml-xpathcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-xpathcontext/"
description: "XML::LibXML::XPathContext – XPath Evaluation"
---

<p>XML::LibXML::XPathContext – XPath Evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>  my $xpc = XML::LibXML::XPathContext-&gt;new();
  my $xpc = XML::LibXML::XPathContext-&gt;new($node);
  $xpc-&gt;registerNs($prefix, $namespace_uri)
  $xpc-&gt;unregisterNs($prefix)
  $uri = $xpc-&gt;lookupNs($prefix)
  $xpc-&gt;registerVarLookupFunc($callback, $data)
  $data = $xpc-&gt;getVarLookupData();
  $callback = $xpc-&gt;getVarLookupFunc();
  $xpc-&gt;unregisterVarLookupFunc($name);
  $xpc-&gt;registerFunctionNS($name, $uri, $callback)
  $xpc-&gt;unregisterFunctionNS($name, $uri)
  $xpc-&gt;registerFunction($name, $callback)
  $xpc-&gt;unregisterFunction($name)
  @nodes = $xpc-&gt;findnodes($xpath)
  @nodes = $xpc-&gt;findnodes($xpath, $context_node )
  $nodelist = $xpc-&gt;findnodes($xpath, $context_node )
  $object = $xpc-&gt;find($xpath )
  $object = $xpc-&gt;find($xpath, $context_node )
  $value = $xpc-&gt;findvalue($xpath )
  $value = $xpc-&gt;findvalue($xpath, $context_node )
  $bool = $xpc-&gt;exists( $xpath_expression, $context_node );
  $xpc-&gt;setContextNode($node)
  my $node = $xpc-&gt;getContextNode;
  $xpc-&gt;setContextPosition($position)
  my $position = $xpc-&gt;getContextPosition;
  $xpc-&gt;setContextSize($size)
  my $size = $xpc-&gt;getContextSize;
  $xpc-&gt;setContextNode($node)</code></pre><h2>DESCRIPTION</h2>
<p>The XML::LibXML::XPathContext class provides an almost complete interface to libxml2's XPath implementation. With XML::LibXML::XPathContext, it is possible to evaluate XPath expressions in the context of arbitrary node, context size, and context position, with a user-defined namespace-prefix mapping, custom XPath functions written in Perl, and even a custom XPath variable resolver.</p> <h2>EXAMPLES</h2> <h3>Namespaces</h3>
<p>This example demonstrates registerNs() method. It finds all paragraph nodes in an XHTML document.</p>

<pre>  my $xc = XML::LibXML::XPathContext-&gt;new($xhtml_doc);
  $xc-&gt;registerNs('xhtml', 'http://www.w3.org/1999/xhtml');
  my @nodes = $xc-&gt;findnodes('//xhtml:p');
</pre> <h3>Custom XPath functions</h3>
<p>This example demonstrates registerFunction() method by defining a function filtering nodes based on a Perl regular expression:</p>

<pre>  sub grep_nodes {
    my ($nodelist,$regexp) =  @_;
    my $result = XML::LibXML::NodeList-&gt;new;
    for my $node ($nodelist-&gt;get_nodelist()) {
      $result-&gt;push($node) if $node-&gt;textContent =~ $regexp;
    }
    return $result;
  };
  my $xc = XML::LibXML::XPathContext-&gt;new($node);
  $xc-&gt;registerFunction('grep_nodes', \&amp;grep_nodes);
  my @nodes = $xc-&gt;findnodes('//section[grep_nodes(para,&quot;\bsearch(ing|es)?\b&quot;)]');
</pre> <h3>Variables</h3>
<p>This example demonstrates registerVarLookup() method. We use XPath variables to recycle results of previous evaluations:</p>

<pre>  sub var_lookup {
    my ($varname,$ns,$data)=@_;
    return $data-&gt;{$varname};
  }
  my $areas = XML::LibXML-&gt;new-&gt;parse_file('areas.xml');
  my $empl = XML::LibXML-&gt;new-&gt;parse_file('employees.xml');
  my $xc = XML::LibXML::XPathContext-&gt;new($empl);
  my %variables = (
    A =&gt; $xc-&gt;find('/employees/employee[@salary&gt;10000]'),
    B =&gt; $areas-&gt;find('/areas/area[district='Brooklyn']/street'),
  );
  # get names of employees from $A working in an area listed in $B
  $xc-&gt;registerVarLookupFunc(\&amp;var_lookup, \%variables);
  my @nodes = $xc-&gt;findnodes('$A[work_area/street = $B]/name');
</pre> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  my $xpc = XML::LibXML::XPathContext-&gt;new();
    </pre> <p>Creates a new XML::LibXML::XPathContext object without a context node.</p>  <pre>  my $xpc = XML::LibXML::XPathContext-&gt;new($node);
    </pre> <p>Creates a new XML::LibXML::XPathContext object with the context node set to $node.</p> </dd> 
<dt>registerNs</dt> 
<dd> <pre>  $xpc-&gt;registerNs($prefix, $namespace_uri)
    </pre> <p>Registers namespace $prefix to $namespace_uri.</p> </dd> 
<dt>unregisterNs</dt> 
<dd> <pre>  $xpc-&gt;unregisterNs($prefix)
    </pre> <p>Unregisters namespace $prefix.</p> </dd> 
<dt>lookupNs</dt> 
<dd> <pre>  $uri = $xpc-&gt;lookupNs($prefix)
    </pre> <p>Returns namespace URI registered with $prefix. If $prefix is not registered to any namespace URI returns &quot;undef&quot;.</p> </dd> 
<dt>registerVarLookupFunc</dt> 
<dd> <pre>  $xpc-&gt;registerVarLookupFunc($callback, $data)
    </pre> <p>Registers variable lookup function $callback. The registered function is executed by the XPath engine each time an XPath variable is evaluated. It takes three arguments: $data, variable name, and variable ns-URI and must return one value: a number or string or any &quot;XML::LibXML::&quot; object that can be a result of findnodes: Boolean, Literal, Number, Node (e.g. Document, Element, etc.), or NodeList. For convenience, simple (non-blessed) array references containing only XML::LibXML::Node objects can be used instead of an XML::LibXML::NodeList.</p> </dd> 
<dt>getVarLookupData</dt> 
<dd> <pre>  $data = $xpc-&gt;getVarLookupData();
    </pre> <p>Returns the data that have been associated with a variable lookup function during a previous call to &quot;registerVarLookupFunc&quot;.</p> </dd> 
<dt>getVarLookupFunc</dt> 
<dd> <pre>  $callback = $xpc-&gt;getVarLookupFunc();
    </pre> <p>Returns the variable lookup function previously registered with &quot;registerVarLookupFunc&quot;.</p> </dd> 
<dt>unregisterVarLookupFunc</dt> 
<dd> <pre>  $xpc-&gt;unregisterVarLookupFunc($name);
    </pre> <p>Unregisters variable lookup function and the associated lookup data.</p> </dd> 
<dt>registerFunctionNS</dt> 
<dd> <pre>  $xpc-&gt;registerFunctionNS($name, $uri, $callback)
    </pre> <p>Registers an extension function $name in $uri namespace. $callback must be a CODE reference. The arguments of the callback function are either simple scalars or &quot;XML::LibXML::*&quot; objects depending on the XPath argument types. The function is responsible for checking the argument number and types. Result of the callback code must be a single value of the following types: a simple scalar (number, string) or an arbitrary &quot;XML::LibXML::*&quot; object that can be a result of findnodes: Boolean, Literal, Number, Node (e.g. Document, Element, etc.), or NodeList. For convenience, simple (non-blessed) array references containing only XML::LibXML::Node objects can be used instead of a XML::LibXML::NodeList.</p> </dd> 
<dt>unregisterFunctionNS</dt> 
<dd> <pre>  $xpc-&gt;unregisterFunctionNS($name, $uri)
    </pre> <p>Unregisters extension function $name in $uri namespace. Has the same effect as passing &quot;undef&quot; as $callback to registerFunctionNS.</p> </dd> 
<dt>registerFunction</dt> 
<dd> <pre>  $xpc-&gt;registerFunction($name, $callback)
    </pre> <p>Same as &quot;registerFunctionNS&quot; but without a namespace.</p> </dd> 
<dt>unregisterFunction</dt> 
<dd> <pre>  $xpc-&gt;unregisterFunction($name)
    </pre> <p>Same as &quot;unregisterFunctionNS&quot; but without a namespace.</p> </dd> 
<dt>findnodes</dt> 
<dd> <pre>  @nodes = $xpc-&gt;findnodes($xpath)
  @nodes = $xpc-&gt;findnodes($xpath, $context_node )
  $nodelist = $xpc-&gt;findnodes($xpath, $context_node )
    </pre> <p>Performs the xpath statement on the current node and returns the result as an array. In scalar context, returns an XML::LibXML::NodeList object. Optionally, a node may be passed as a second argument to set the context node for the query.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> </dd> 
<dt>find</dt> 
<dd> <pre>  $object = $xpc-&gt;find($xpath )
  $object = $xpc-&gt;find($xpath, $context_node )
    </pre> <p>Performs the xpath expression using the current node as the context of the expression, and returns the result depending on what type of result the XPath expression had. For example, the XPath &quot;1 * 3 + 	 52&quot; results in an XML::LibXML::Number object being returned. Other expressions might return a XML::LibXML::Boolean object, or a XML::LibXML::Literal object (a string). Each of those objects uses Perl's overload feature to ``do the right thing'' in different contexts. Optionally, a node may be passed as a second argument to set the context node for the query.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> </dd> 
<dt>findvalue</dt> 
<dd> <pre>  $value = $xpc-&gt;findvalue($xpath )
  $value = $xpc-&gt;findvalue($xpath, $context_node )
    </pre> <p>Is exactly equivalent to:</p>  <pre>  $xpc-&gt;find( $xpath, $context_node )-&gt;to_literal;
    </pre> <p>That is, it returns the literal value of the results. This enables you to ensure that you get a string back from your search, allowing certain shortcuts. This could be used as the equivalent of &lt;xsl:value-of select=``some_xpath''/&gt;. Optionally, a node may be passed in the second argument to set the context node for the query.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> </dd> 
<dt>exists</dt> 
<dd> <pre>  $bool = $xpc-&gt;exists( $xpath_expression, $context_node );
    </pre> <p>This method behaves like <i>findnodes</i>, except that it only returns a boolean value (1 if the expression matches a node, 0 otherwise) and may be faster than <i>findnodes</i>, because the XPath evaluation may stop early on the first match (this is true for libxml2 &gt;= 2.6.27).</p> <p>For XPath expressions that do not return node-set, the method returns true if the returned value is a non-zero number or a non-empty string.</p> </dd> 
<dt>setContextNode</dt> 
<dd> <pre>  $xpc-&gt;setContextNode($node)
    </pre> <p>Set the current context node.</p> </dd> 
<dt>getContextNode</dt> 
<dd> <pre>  my $node = $xpc-&gt;getContextNode;
    </pre> <p>Get the current context node.</p> </dd> 
<dt>setContextPosition</dt> 
<dd> <pre>  $xpc-&gt;setContextPosition($position)
    </pre> <p>Set the current context position. By default, this value is -1 (and evaluating XPath function position() in the initial context raises an XPath error), but can be set to any value up to context size. This usually only serves to cheat the XPath engine to return given position when position() XPath function is called. Setting this value to -1 restores the default behavior.</p> </dd> 
<dt>getContextPosition</dt> 
<dd> <pre>  my $position = $xpc-&gt;getContextPosition;
    </pre> <p>Get the current context position.</p> </dd> 
<dt>setContextSize</dt> 
<dd> <pre>  $xpc-&gt;setContextSize($size)
    </pre> <p>Set the current context size. By default, this value is -1 (and evaluating XPath function last() in the initial context raises an XPath error), but can be set to any non-negative value. This usually only serves to cheat the XPath engine to return the given value when last() XPath function is called. If context size is set to 0, position is automatically also set to 0. If context size is positive, position is automatically set to 1. Setting context size to -1 restores the default behavior.</p> </dd> 
<dt>getContextSize</dt> 
<dd> <pre>  my $size = $xpc-&gt;getContextSize;
    </pre> <p>Get the current context size.</p> </dd> 
<dt>setContextNode</dt> 
<dd> <pre>  $xpc-&gt;setContextNode($node)
    </pre> <p>Set the current context node.</p> </dd>
</dl> <h2>BUGS AND CAVEATS</h2>
<p>XML::LibXML::XPathContext objects <i>are</i> reentrant, meaning that you can call methods of an XML::LibXML::XPathContext even from XPath extension functions registered with the same object or from a variable lookup function. On the other hand, you should rather avoid registering new extension functions, namespaces and a variable lookup function from within extension functions and a variable lookup function, unless you want to experience untested behavior.</p> <h2>AUTHORS</h2>
<p>Ilya Martynov and Petr Pajas, based on XML::LibXML and XML::LibXSLT code by Matt Sergeant and Christian Glahn.</p> <h2>HISTORICAL REMARK</h2>
<p>Prior to XML::LibXML 1.61 this module was distributed separately for maintenance reasons.</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
