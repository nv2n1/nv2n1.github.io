---
title: "Pod::ParseUtils(3)"
name: "pod-parseutils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-parseutils/"
description: "Pod::ParseUtils – helpers for POD parsing and conversion"
---

<p>Pod::ParseUtils – helpers for POD parsing and conversion</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::ParseUtils;
  my $list = new Pod::List;
  my $link = Pod::Hyperlink-&gt;new('Pod::Parser');</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE: This module is considered legacy; modern Perl releases (5.31.1 and</b> <b>higher) are going to remove Pod-Parser from core and use Pod::Simple</b> <b>for all things POD.</b></p>
<p><b>Pod::ParseUtils</b> contains a few object-oriented helper packages for POD parsing and processing (i.e. in POD formatters and translators).</p> <h3>Pod::List</h3>
<p><b>Pod::List</b> can be used to hold information about POD lists (written as =over ... =item ... =back) for further processing. The following methods are available:</p>
<dl> 
<dt>Pod::List-&gt;<b>new()</b></dt> 
<dd>Create a new list object. Properties may be specified through a hash reference like this:  <pre>  my $list = Pod::List-&gt;new({ -start =&gt; $., -indent =&gt; 4 });
    </pre> <p>See the individual methods/properties for details.</p> </dd> 
<dt>$list-&gt;<b>file()</b></dt> 
<dd>Without argument, retrieves the file name the list is in. This must have been set before by either specifying <b>-file</b> in the <b>new()</b> method or by calling the <b>file()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>start()</b></dt> 
<dd>Without argument, retrieves the line number where the list started. This must have been set before by either specifying <b>-start</b> in the <b>new()</b> method or by calling the <b>start()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>indent()</b></dt> 
<dd>Without argument, retrieves the indent level of the list as specified in &quot;=over n&quot;. This must have been set before by either specifying <b>-indent</b> in the <b>new()</b> method or by calling the <b>indent()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>type()</b></dt> 
<dd>Without argument, retrieves the list type, which can be an arbitrary value, e.g. &quot;OL&quot;, &quot;UL&quot;, ... when thinking the HTML way. This must have been set before by either specifying <b>-type</b> in the <b>new()</b> method or by calling the <b>type()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>rx()</b></dt> 
<dd>Without argument, retrieves a regular expression for simplifying the individual item strings once the list type has been determined. Usage: E.g. when converting to HTML, one might strip the leading number in an ordered list as &quot;&lt;OL&gt;&quot; already prints numbers itself. This must have been set before by either specifying <b>-rx</b> in the <b>new()</b> method or by calling the <b>rx()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>item()</b></dt> 
<dd>Without argument, retrieves the array of the items in this list. The items may be represented by any scalar. If an argument has been given, it is pushed on the list of items.</dd> 
<dt>$list-&gt;<b>parent()</b></dt> 
<dd>Without argument, retrieves information about the parent holding this list, which is represented as an arbitrary scalar. This must have been set before by either specifying <b>-parent</b> in the <b>new()</b> method or by calling the <b>parent()</b> method with a scalar argument.</dd> 
<dt>$list-&gt;<b>tag()</b></dt> 
<dd>Without argument, retrieves information about the list tag, which can be any scalar. This must have been set before by either specifying <b>-tag</b> in the <b>new()</b> method or by calling the <b>tag()</b> method with a scalar argument.</dd>
</dl> <h3>Pod::Hyperlink</h3>
<p><b>Pod::Hyperlink</b> is a class for manipulation of POD hyperlinks. Usage:</p>

<pre>  my $link = Pod::Hyperlink-&gt;new('alternative text|page/&quot;section in page&quot;');
</pre>
<p>The <b>Pod::Hyperlink</b> class is mainly designed to parse the contents of the &quot;L&lt;...&gt;&quot; sequence, providing a simple interface for accessing the different parts of a POD hyperlink for further processing. It can also be used to construct hyperlinks.</p>
<dl> 
<dt>Pod::Hyperlink-&gt;<b>new()</b></dt> 
<dd>The <b>new()</b> method can either be passed a set of key/value pairs or a single scalar value, namely the contents of a &quot;L&lt;...&gt;&quot; sequence. An object of the class &quot;Pod::Hyperlink&quot; is returned. The value &quot;undef&quot; indicates a failure, the error message is stored in $@.</dd> 
<dt>$link-&gt;parse($string)</dt> 
<dd>This method can be used to (re)parse a (new) hyperlink, i.e. the contents of a &quot;L&lt;...&gt;&quot; sequence. The result is stored in the current object. Warnings are stored in the <b>warnings</b> property. E.g. sections like &quot;L&lt;<a href="/docs/linux/man/2-open/">open</a>(2)&gt;&quot; are deprecated, as they do not point to Perl documents. &quot;L&lt;DBI::foo(3p)&gt;&quot; is wrong as well, the manpage section can simply be dropped.</dd> 
<dt>$link-&gt;markup($string)</dt> 
<dd>Set/retrieve the textual value of the link. This string contains special markers &quot;P&lt;&gt;&quot; and &quot;Q&lt;&gt;&quot; that should be expanded by the translator's interior sequence expansion engine to the formatter-specific code to highlight/activate the hyperlink. The details have to be implemented in the translator.</dd> 
<dt>$link-&gt;<b>text()</b></dt> 
<dd>This method returns the textual representation of the hyperlink as above, but without markers (read only). Depending on the link type this is one of the following alternatives (the + and * denote the portions of the text that are marked up):  <pre>  +perl+                    L&lt;perl&gt;
  *$|* in +perlvar+         L&lt;perlvar/$|&gt;
  *OPTIONS* in +perldoc+    L&lt;perldoc/&quot;OPTIONS&quot;&gt;
  *DESCRIPTION*             L&lt;&quot;DESCRIPTION&quot;&gt;
    </pre> </dd> 
<dt>$link-&gt;<b>warning()</b></dt> 
<dd>After parsing, this method returns any warnings encountered during the parsing process.</dd> 
<dt>$link-&gt;<b>file()</b></dt> 
 
<dt>$link-&gt;<b>line()</b></dt> 
<dd>Just simple slots for storing information about the line and the file the link was encountered in. Has to be filled in manually.</dd> 
<dt>$link-&gt;<b>page()</b></dt> 
<dd>This method sets or returns the POD page this link points to.</dd> 
<dt>$link-&gt;<b>node()</b></dt> 
<dd>As above, but the destination node text of the link.</dd> 
<dt>$link-&gt;<b>alttext()</b></dt> 
<dd>Sets or returns an alternative text specified in the link.</dd> 
<dt>$link-&gt;<b>type()</b></dt> 
<dd>The node type, either &quot;section&quot; or &quot;item&quot;. As an unofficial type, there is also &quot;hyperlink&quot;, derived from e.g. &quot;L&lt;http://perl.com&gt;&quot;</dd> 
<dt>$link-&gt;<b>link()</b></dt> 
<dd>Returns the link as contents of &quot;L&lt;&gt;&quot;. Reciprocal to <b>parse()</b>.</dd>
</dl> <h3>Pod::Cache</h3>
<p><b>Pod::Cache</b> holds information about a set of POD documents, especially the nodes for hyperlinks. The following methods are available:</p>
<dl> 
<dt>Pod::Cache-&gt;<b>new()</b></dt> 
<dd>Create a new cache object. This object can hold an arbitrary number of POD documents of class Pod::Cache::Item.</dd> 
<dt>$cache-&gt;<b>item()</b></dt> 
<dd>Add a new item to the cache. Without arguments, this method returns a list of all cache elements.</dd> 
<dt>$cache-&gt;find_page($name)</dt> 
<dd>Look for a POD document named $name in the cache. Returns the reference to the corresponding Pod::Cache::Item object or undef if not found.</dd>
</dl> <h3>Pod::Cache::Item</h3>
<p><b>Pod::Cache::Item</b> holds information about individual POD documents, that can be grouped in a Pod::Cache object. It is intended to hold information about the hyperlink nodes of POD documents. The following methods are available:</p>
<dl> 
<dt>Pod::Cache::Item-&gt;<b>new()</b></dt> 
<dd>Create a new object.</dd> 
<dt>$cacheitem-&gt;<b>page()</b></dt> 
<dd>Set/retrieve the POD document name (e.g. &quot;Pod::Parser&quot;).</dd> 
<dt>$cacheitem-&gt;<b>description()</b></dt> 
<dd>Set/retrieve the POD short description as found in the &quot;=head1 NAME&quot; section.</dd> 
<dt>$cacheitem-&gt;<b>path()</b></dt> 
<dd>Set/retrieve the POD file storage path.</dd> 
<dt>$cacheitem-&gt;<b>file()</b></dt> 
<dd>Set/retrieve the POD file name.</dd> 
<dt>$cacheitem-&gt;<b>nodes()</b></dt> 
<dd>Add a node (or a list of nodes) to the document's node list. Note that the order is kept, i.e. start with the first node and end with the last. If no argument is given, the current list of nodes is returned in the same order the nodes have been added. A node can be any scalar, but usually is a pair of node string and unique id for the &quot;find_node&quot; method to work correctly.</dd> 
<dt>$cacheitem-&gt;find_node($name)</dt> 
<dd>Look for a node or index entry named $name in the object. Returns the unique id of the node (i.e. the second element of the array stored in the node array) or undef if not found.</dd> 
<dt>$cacheitem-&gt;<b>idx()</b></dt> 
<dd>Add an index entry (or a list of them) to the document's index list. Note that the order is kept, i.e. start with the first node and end with the last. If no argument is given, the current list of index entries is returned in the same order the entries have been added. An index entry can be any scalar, but usually is a pair of string and unique id.</dd>
</dl> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Marek Rouchal &lt;marekr@cpan.org&gt;, borrowing a lot of things from pod2man and pod2roff as well as other POD processing tools by Tom Christiansen, Brad Appleton and Russ Allbery.</p>
<p><b>Pod::ParseUtils</b> is part of the Pod::Parser distribution.</p> <h2>SEE ALSO</h2>
<p>pod2man, pod2roff, Pod::Parser, Pod::Checker, pod2html</p>
