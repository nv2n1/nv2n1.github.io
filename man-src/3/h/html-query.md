---
title: "HTML::Query(3)"
name: "html-query"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-query/"
description: "HTML::Query – jQuery-like selection queries for HTML::Element"
---

<p>HTML::Query – jQuery-like selection queries for HTML::Element</p> <h2>SYNOPSIS</h2>
<p>Creating an "HTML::Query" object using the Query() constructor subroutine:</p><pre><code>    use HTML::Query 'Query';
    # using named parameters
    $q = Query( text  =&gt; $text  );          # HTML text
    $q = Query( file  =&gt; $file  );          # HTML file
    $q = Query( tree  =&gt; $tree  );          # HTML::Element object
    $q = Query( query =&gt; $query );          # HTML::Query object
    $q = Query(
        text  =&gt; $text1,                    # or any combination
        text  =&gt; $text2,                    # of the above
        file  =&gt; $file1,
        file  =&gt; $file2,
        tree  =&gt; $tree,
        query =&gt; $query,
    );
    # passing elements as positional arguments
    $q = Query( $tree );                    # HTML::Element object(s)
    $q = Query( $tree1, $tree2, $tree3, ... );
    # or from one or more existing queries
    $q = Query( $query1 );                  # HTML::Query object(s)
    $q = Query( $query1, $query2, $query3, ... );
    # or a mixture
    $q = Query( $tree1, $query1, $tree2, $query2 );
    # the final argument (in all cases) can be a selector
    my $spec = 'ul.menu li a';              # &lt;ul class="menu"&gt;..&lt;li&gt;..&lt;a&gt;
    $q = Query( $tree, $spec );
    $q = Query( $query, $spec );
    $q = Query( $tree1, $tree2, $query1, $query2, $spec );
    $q = Query( text  =&gt; $text,  $spec );
    $q = Query( file  =&gt; $file,  $spec );
    $q = Query( tree  =&gt; $tree,  $spec );
    $q = Query( query =&gt; $query, $spec );
    $q = Query(
        text =&gt; $text,
        file =&gt; $file,
        # ...etc...
        $spec
    );</code></pre><p>Or using the OO new() constructor method (which the Query() subroutine maps onto):</p><pre><code>    use HTML::Query;
    $q = HTML::Query-&gt;new(
        # accepts the same arguments as Query()
    )</code></pre><p>Or by monkey-patching a query() method into HTML::Element.</p><pre><code>    use HTML::Query 'query';                # note lower case 'q'
    use HTML::TreeBuilder;
    # build a tree
    my $tree = HTML::TreeBuilder-&gt;new;
    $tree-&gt;parse_file($filename);
    # call the query() method on any element
    my $query = $tree-&gt;query($spec);</code></pre><p>Once you have a query, you can start selecting elements:</p><pre><code>    @r = $q-&gt;query('a')-&gt;get_elements();            # all &lt;a&gt;...&lt;/a&gt; elements
    @r = $q-&gt;query('a#menu')-&gt;get_elements();       # all &lt;a&gt; with "menu" id
    @r = $q-&gt;query('#menu')-&gt;get_elements();        # all elements with "menu" id
    @r = $q-&gt;query('a.menu')-&gt;get_elements();       # all &lt;a&gt; with "menu" class
    @r = $q-&gt;query('.menu')-&gt;get_elements();        # all elements with "menu" class
    @r = $q-&gt;query('a[href]')-&gt;get_elements();      # all &lt;a&gt; with 'href' attr
    @r = $q-&gt;query('a[href=foo]')-&gt;get_elements();  # all &lt;a&gt; with 'href="foo"' attr
    # you can specify elements within elements...
    @r = $q-&gt;query('ul.menu li a')-&gt;get_elements(); # &lt;ul class="menu"&gt;...&lt;li&gt;...&lt;a&gt;
    # and use commas to delimit multiple path specs for different elements
    @r = $q-&gt;query('table tr td a, form input[type=submit]')-&gt;get_elements();
    # query() in scalar context returns a new query
    $r = $q-&gt;query('table')-&gt;get_elements();;       # find all tables
    $s = $r-&gt;query('tr')-&gt;get_elements();           # find all rows in all those tables
    $t = $s-&gt;query('td')-&gt;get_elements();           # and all cells in those rows...</code></pre><p>Inspecting query elements:</p><pre><code>    # get number of elements in query
    my $size  = $q-&gt;size
    # get first/last element in query
    my $first = $q-&gt;first;
    my $last  = $q-&gt;last;
    # convert query to list or list ref of HTML::Element objects
    my $list = $q-&gt;list;            # list ref in scalar context
    my @list = $q-&gt;list;            # list in list context</code></pre><p>All other methods are mapped onto the HTML::Element objects in the query:</p><pre><code>    print $query-&gt;as_trimmed_text;  # print trimmed text for each element
    print $query-&gt;as_HTML;          # print each element as HTML
    $query-&gt;delete;                 # call delete() on each element</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;HTML::Query&quot; module is an add-on for the HTML::Tree module set. It provides a simple way to select one or more elements from a tree using a query syntax inspired by jQuery. This selector syntax will be reassuringly familiar to anyone who has ever written a CSS selector.</p>
<p>&quot;HTML::Query&quot; is not an attempt to provide a complete (or even near-complete) implementation of jQuery in Perl (see Ingy's pQuery module for a more ambitious attempt at that). Rather, it borrows some of the tried and tested selector syntax from jQuery (and CSS) that can easily be mapped onto the look_down() method provided by the HTML::Element module.</p> <h3>Creating a Query</h3>
<p>The easiest way to create a query is using the exportable <b>Query()</b> subroutine.</p>

<pre>    use HTML::Query 'Query';        # note capital 'Q'
</pre>
<p>It accepts a &quot;text&quot; or &quot;file&quot; named parameter and will create an &quot;HTML::Query&quot; object from the HTML source text or file, respectively.</p>

<pre>    my $query = Query( text =&gt; $text );
    my $query = Query( file =&gt; $file );
</pre>
<p>This delegates to HTML::TreeBuilder to parse the HTML into a tree of HTML::Element objects. The root element returned is then wrapped in an &quot;HTML::Query&quot; object.</p>
<p>If you already have one or more HTML::Element objects that you want to query then you can pass them to the <b>Query()</b> subroutine as arguments. For example, you can explicitly use HTML::TreeBuilder to parse an HTML document into a tree:</p>

<pre>    use HTML::TreeBuilder;
    my $tree = HTML::TreeBuilder-&gt;new;
    $tree-&gt;parse_file($filename);
</pre>
<p>And then create an &quot;HTML::Query&quot; object for the tree either using an explicit &quot;tree&quot; named parameter:</p>

<pre>    my $query = Query( tree =&gt; $tree );
</pre>
<p>Or implicitly using positional arguments.</p>

<pre>    my $query = Query( $tree );
</pre>
<p>If you want to query across multiple elements, then pass each one as a positional argument.</p>

<pre>    my $query = Query( $tree1, $tree2, $tree3 );
</pre>
<p>You can also create a new query from one or more existing queries,</p>

<pre>    my $query = Query( query =&gt; $query );   # named parameter
    my $query = Query( $query1, $query2 );  # positional arguments.
</pre>
<p>You can mix and match these different parameters and positional arguments to create a query across several different sources.</p>

<pre>    $q = Query(
        text  =&gt; $text1,
        text  =&gt; $text2,
        file  =&gt; $file1,
        file  =&gt; $file2,
        tree  =&gt; $tree,
        query =&gt; $query,
    );
</pre>
<p>The <b>Query()</b> subroutine is a simple wrapper around the <b>new()</b> constructor method. You can instantiate your objects manually if you prefer. The <b>new()</b> method accepts the same arguments as for the <b>Query()</b> subroutine (in fact, the <b>Query()</b> subroutine simply forwards all arguments to the <b>new()</b> method).</p>

<pre>    use HTML::Query;
    my $query = HTML::Query-&gt;new(
        # same argument format as for Query()
    );
</pre>
<p>A final way to use &quot;HTML::Query&quot; is to have it add a <b>query()</b> method to HTML::Element. The &quot;query&quot; import hook (all lower case) can be specified to make this so.</p>

<pre>    use HTML::Query 'query';                # note lower case 'q'
    use HTML::TreeBuilder;
    my $tree = HTML::TreeBuilder-&gt;new;
    $tree-&gt;parse_file($filename);
    # now all HTML::Elements have a query() method
    my @items = $tree-&gt;query('ul li')-&gt;get_elements();  # find all list items
</pre>
<p>This approach, often referred to as <i>monkey-patching</i>, should be used carefully and sparingly. It involves a violation of HTML::Element's namespace that could have unpredictable results with a future version of the module (e.g. one which defines its own query() method that does something different). Treat it as something that is great to get a quick job done right now, but probably not something to be used in production code without careful consideration of the implications.</p> <h3>Selecting Elements</h3>
<p>Having created an &quot;HTML::Query&quot; object by one of the methods outlined above, you can now fetch descendant elements in the tree using a simple query syntax. For example, to fetch all the &quot;&lt;a&gt;&quot; elements in the tree, you can write:</p>

<pre>    @links = $query-&gt;query('a')-&gt;get_elements();
</pre>
<p>Or, if you want the elements that have a specific &quot;class&quot; attribute defined with a value of, say &quot;menu&quot;, you can write:</p>

<pre>    @links = $query-&gt;query('a.menu')-&gt;get_elements();
</pre>
<p>More generally, you can look for the existence of any attribute and optionally provide a specific value for it.</p>

<pre>    @links = $query-&gt;query('a[href]')-&gt;get_elements();            # any href attribute
    @links = $query-&gt;query('a[href=index.html]')-&gt;get_elements(); # specific value
</pre>
<p>You can also find an element (or elements) by specifying an id.</p>

<pre>    @links = $query-&gt;query('#menu')-&gt;get_elements();         # any element with id=&quot;menu&quot;
    @links = $query-&gt;query('ul#menu')-&gt;get_elements();       # ul element with id=&quot;menu&quot;
</pre>
<p>You can provide multiple selection criteria to find elements within elements within elements, and so on. For example, to find all links in a menu, you can write:</p>

<pre>    # matches: &lt;ul class=&quot;menu&quot;&gt; &lt;li&gt; &lt;a&gt;
    @links = $query-&gt;query('ul.menu li a')-&gt;get_elements();
</pre>
<p>You can separate different criteria using commas. For example, to fetch all table rows and &quot;span&quot; elements with a &quot;foo&quot; class:</p>

<pre>    @elems = $query-&gt;('table tr, span.foo')-&gt;get_elements();
</pre> <h3>Query Results</h3>
<p>When called in list context, as shown in the examples above, the <b>query()</b> method returns a list of HTML::Element objects matching the search criteria. In scalar context, the <b>query()</b> method returns a new &quot;HTML::Query&quot; object containing the HTML::Element objects found. You can then call the <b>query()</b> method against that object to further refine the query. The <b>query()</b> method applies the selection to all elements stored in the query.</p>

<pre>    my $tables = $query-&gt;query('table');             # query for tables
    my $rows   = $tables-&gt;query('tr');               # requery for all rows in those tables
    my $cells  = $rows-&gt;query('td')-&gt;get_elements(); # return back all the cells in those rows
</pre> <h3>Inspection Methods</h3>
<p>The <b>size()</b> method returns the number of elements in the query. The <b>first()</b> and <b>last()</b> methods return the first and last items in the query, respectively.</p>

<pre>    if ($query-&gt;size) {
        print &quot;from &quot;, $query-&gt;first-&gt;as_trimmed_text, &quot; to &quot;, $query-&gt;last-&gt;as_trimmed_text;
    }
</pre>
<p>If you want to extract the HTML::Element objects from the query you can call the <b>list()</b> method. This returns a list of HTML::Element objects in list context, or a reference to a list in scalar context.</p>

<pre>    @elems = $query-&gt;list;
    $elems = $query-&gt;list;
</pre> <h3>Element Methods</h3>
<p>Any other methods are automatically applied to each element in the list. For example, to call the as_trimmed_text() method on all the HTML::Element objects in the query, you can write:</p>

<pre>    print $query-&gt;as_trimmed_text;
</pre>
<p>In list context, this method returns a list of the return values from calling the method on each element. In scalar context it returns a reference to a list of return values.</p>

<pre>    @text_blocks = $query-&gt;as_trimmed_text;
    $text_blocks = $query-&gt;as_trimmed_text;
</pre>
<p>See HTML::Element for further information on the methods it provides.</p> <h2>QUERY SYNTAX</h2> <h3>Basic Selectors</h3>
<p><i>element</i></p>
<p>Matches all elements of a particular type.</p>

<pre>    @elems = $query-&gt;query('table')-&gt;get_elements();     # &lt;table&gt;
</pre>
<p><i>#id</i></p>
<p>Matches all elements with a specific id attribute.</p>

<pre>    @elems = $query-&gt;query('#menu')-&gt;get_elements()     # &lt;ANY id=&quot;menu&quot;&gt;
</pre>
<p>This can be combined with an element type:</p>

<pre>    @elems = $query-&gt;query('ul#menu')-&gt;get_elements();  # &lt;ul id=&quot;menu&quot;&gt;
</pre>
<p><i>.class</i></p>
<p>Matches all elements with a specific class attribute.</p>

<pre>    @elems = $query-&gt;query('.info')-&gt;get_elements();     # &lt;ANY class=&quot;info&quot;&gt;
</pre>
<p>This can be combined with an element type and/or element id:</p>

<pre>    @elems = $query-&gt;query('p.info')-&gt;get_elements();     # &lt;p class=&quot;info&quot;&gt;
    @elems = $query-&gt;query('p#foo.info')-&gt;get_elements(); # &lt;p id=&quot;foo&quot; class=&quot;info&quot;&gt;
    @elems = $query-&gt;query('#foo.info')-&gt;get_elements();  # &lt;ANY id=&quot;foo&quot; class=&quot;info&quot;&gt;
</pre>
<p>The selectors listed above can be combined in a whitespace delimited sequence to select down through a hierarchy of elements. Consider the following table:</p>

<pre>    &lt;table class=&quot;search&quot;&gt;
      &lt;tr class=&quot;result&quot;&gt;
        &lt;td class=&quot;value&quot;&gt;WE WANT THIS ELEMENT&lt;/td&gt;
      &lt;/tr&gt;
      &lt;tr class=&quot;result&quot;&gt;
        &lt;td class=&quot;value&quot;&gt;AND THIS ONE&lt;/td&gt;
      &lt;/tr&gt;
      ...etc..
    &lt;/table&gt;
</pre>
<p>To locate the cells that we're interested in, we can write:</p>

<pre>    @elems = $query-&gt;query('table.search tr.result td.value')-&gt;get_elements();
</pre> <h3>Attribute Selectors</h3>
<p>W3C CSS 2 specification defines new constructs through which to select based on specific attributes within elements. See the following link for the spec: &lt;http://www.w3.org/TR/css3-selectors/#attribute-selectors&gt;</p>
<p><i>[attr]</i></p>
<p>Matches elements that have the specified attribute, including any where the attribute has no value.</p>

<pre>    @elems = $query-&gt;query('[href]')-&gt;get_elements();        # &lt;ANY href=&quot;...&quot;&gt;
</pre>
<p>This can be combined with any of the above selectors. For example:</p>

<pre>    @elems = $query-&gt;query('a[href]')-&gt;get_elements();       # &lt;a href=&quot;...&quot;&gt;
    @elems = $query-&gt;query('a.menu[href]')-&gt;get_elements();  # &lt;a class=&quot;menu&quot; href=&quot;...&quot;&gt;
</pre>
<p>You can specify multiple attribute selectors. Only those elements that match <i>all</i> of them will be selected.</p>

<pre>    @elems = $query-&gt;query('a[href][rel]')-&gt;get_elements();  # &lt;a href=&quot;...&quot; rel=&quot;...&quot;&gt;
</pre>
<p><i>[attr=value]</i></p>
<p>Matches elements that have an attribute set to a specific value. The value can be quoted in either single or double quotes, or left unquoted.</p>

<pre>    @elems = $query-&gt;query('[href=index.html]')-&gt;get_elements();
    @elems = $query-&gt;query('[href=&quot;index.html&quot;]')-&gt;get_elements();
    @elems = $query-&gt;query(&quot;[href='index.html']&quot;)-&gt;get_elements();
</pre>
<p>You can specify multiple attribute selectors. Only those elements that match <i>all</i> of them will be selected.</p>

<pre>    @elems = $query-&gt;query('a[href=index.html][rel=home]')-&gt;get_elements();
</pre>
<p><i>[attr|=value]</i></p>
<p>Matches any element X whose foo attribute has a hyphen-separated list of values beginning (from the left) with bar. The value can be quoted in either single or double quotes, or left unquoted.</p>

<pre>    @elems = $query-&gt;query('[lang|=en]')-&gt;get_elements();
    @elems = $query-&gt;query('p[class|=&quot;example&quot;]')-&gt;get_elements();
    @elems = $query-&gt;query(&quot;img[alt|='fig']&quot;)-&gt;get_elements();
</pre>
<p>You can specify multiple attribute selectors. Only those elements that match <i>all</i> of them will be selected.</p>

<pre>    @elems = $query-&gt;query('p[class|=&quot;external&quot;][lang|=&quot;en&quot;]')-&gt;get_elements();
</pre>
<p><i>[attr~=value]</i></p>
<p>Matches any element X whose foo attribute value is a list of space-separated values, one of which is exactly equal to bar. The value can be quoted in either single or double quotes, or left unquoted.</p>

<pre>    @elems = $query-&gt;query('[lang~=en]')-&gt;get_elements();
    @elems = $query-&gt;query('p[class~=&quot;example&quot;]')-&gt;get_elements();
    @elems = $query-&gt;query(&quot;img[alt~='fig']&quot;)-&gt;get_elements();
</pre>
<p>You can specify multiple attribute selectors. Only those elements that match <i>all</i> of them will be selected.</p>

<pre>    @elems = $query-&gt;query('p[class~=&quot;external&quot;][lang~=&quot;en&quot;]')-&gt;get_elements();
</pre>
<p>KNOWN BUG: you can't have a &quot;]&quot; character in the attribute value because it confuses the query parser. Fixing this is TODO.</p> <h3>Universal Selector</h3>
<p>W3C CSS 2 specification defines a new construct through which to select any element within the document below a given hierarchy.</p>
<p>http://www.w3.org/TR/css3-selectors/#universal-selector</p>

<pre>  @elems = $query-&gt;query('*')-&gt;get_elements();
</pre> <h3>Combinator Selectors</h3>
<p>W3C CSS 2 specification defines new constructs through which to select based on hierarchy with the DOM. See the following link for the spec: &lt;http://www.w3.org/TR/css3-selectors/#combinators&gt;</p>
<p><i>Immediate Descendents (children)</i></p>
<p>When you combine selectors with whitespace elements are selected if they are descended from the parent in some way. But if you just want to select the children (and not the grandchildren, great-grandchildren, etc) then you can combine the selectors with the &quot;&gt;&quot; character.</p>

<pre> @elems = $query-&gt;query('a &gt; img')-&gt;get_elements();
</pre>
<p><i>Non-Immediate Descendents</i></p>
<p>If you just want any descendents that aren't children then you can combine selectors with the &quot;*&quot; character.</p>

<pre> @elems = $query-&gt;query('div * a')-&gt;get_elements();
</pre>
<p><i>Immediate Siblings</i></p>
<p>If you want to use a sibling relationship then you can can join selectors with the &quot;+&quot; character.</p>

<pre> @elems = $query-&gt;query('img + span')-&gt;get_elements();
</pre> <h3>Pseudo-classes</h3>
<p>W3C CSS 2 and CSS 3 specifications define new concepts of pseudo-classes to permit formatting based on information that lies outside the document tree. See the following link for the most recent spec: &lt;http://www.w3.org/TR/css3-selectors/#pseudo-classes&gt;</p>
<p>HTML::Query currently has limited support for CSS 2, and no support for CSS 3.</p>
<p>Patches are *highly* encouraged to help add support here.</p>
<p><i>-child pseudo-classes</i></p>
<p>If you want to return child elements within a certain position then -child pseudo-classes (:first-child, :last-child) are what you're looking for.</p>

<pre> @elems = $query-&gt;query('table td:first-child')-&gt;get_elements;
</pre>
<p><i>Link pseudo-classes: :link and :visited</i></p>
<p>Unsupported.</p>
<p>The :link pseudo-class is to be implemented, currently unsupported.</p>
<p>It is not possible to locate :visited outside of a browser context due to it's dynamic nature.</p>
<p><i>Dynamic pseudo-classes</i></p>
<p>Unsupported.</p>
<p>It is not possible to locate these classes(:hover, :active, :focus) outside of a browser context due to their dynamic nature.</p>
<p><i>Language pseudo-class</i></p>
<p>Unsupported.</p>
<p>Functionality for the :lang pseudo-class is largely replicated by using an attribute selector for lang combined with a universal selector query.</p>
<p>If this is insufficient I'd love to see a patch adding support for it.</p>
<p><i>Other pseudo-classes</i></p>
<p>W3C CSS 3 added a number of new behaviors that need support. At this time there is no support for them, but we should work on adding support.</p>
<p>Patches are very welcome.</p> <h3>Pseudo-elements</h3>
<p>W3C CSS 2 and CSS 3 specification defines new concepts of pseudo-elements to permit formatting based on information that lies outside the document tree. See the following link for the most recent spec: &lt;http://www.w3.org/TR/css3-selectors/#pseudo-elements&gt;</p>
<p>At this time there is no support for pseudo-elements, but we are working on adding support.</p>
<p>Patches are very welcome.</p> <h3>Combining Selectors</h3>
<p>You can combine basic and hierarchical selectors into a single query by separating each part with a comma. The query will select all matching elements for each of the comma-delimited selectors. For example, to find all &quot;a&quot;, &quot;b&quot; and &quot;i&quot; elements in a tree:</p>

<pre>    @elems = $query-&gt;query('a, b, i')-&gt;get_elements();
</pre>
<p>Each of these selectors can be arbitrarily complex.</p>

<pre>    @elems = $query-&gt;query(
        'table.search[width=100%] tr.result[valign=top] td.value,
         form.search input[type=submit],
         a[href=index.html]'
    )-&gt;get_elements();
</pre> <h2>EXPORT HOOKS</h2> <h3>Query</h3>
<p>The Query() constructor subroutine (note the capital letter) can be exported as a convenient way to create &quot;HTML::Query&quot; objects. It simply forwards all arguments to the <b>new()</b> constructor method.</p>

<pre>    use HTML::Query 'Query';
    my $query = Query( file =&gt; $file, 'ul.menu li a' );
</pre> <h3>query</h3>
<p>The query() export hook can be called to monkey-patch a <b>query()</b> method into the HTML::Element module.</p>
<p>This is considered questionable behaviour in polite society which regards it as a violation of the inner sanctity of the HTML::Element.</p>
<p>But if you're the kind of person that doesn't mind a bit of occasional namespace abuse for the sake of getting the job done, then go right ahead. Just don't blame me if it all blows up later.</p>

<pre>    use HTML::Query 'query';                # note lower case 'q'
    use HTML::TreeBuilder;
    # build a tree
    my $tree = HTML::TreeBuilder-&gt;new;
    $tree-&gt;parse_file($filename);
    # call the query() method on any element
    my $query = $tree-&gt;query('ul li a');
</pre> <h2>METHODS</h2>
<p>The &quot;HTML::Query&quot; object is a subclass of Badger::Base and inherits all of its method.</p> <h3>new(@elements,$selector)</h3>
<p>This constructor method is used to create a new &quot;HTML::Query&quot; object. It expects a list of any number (including zero) of HTML::Element or &quot;HTML::Query&quot; objects.</p>

<pre>    # single HTML::Element object
    my $query = HTML::Query-&gt;new($elem);
    # multiple element object
    my $query = HTML::Query-&gt;new($elem1, $elem2, $elem3, ...);
    # copy elements from an existing query
    my $query = HTML::Query-&gt;new($another_query);
    # copy elements from several queries
    my $query = HTML::Query-&gt;new($query1, $query2, $query3);
    # or a mixture
    my $query = HTML::Query-&gt;new($elem1, $query1, $elem2, $query3);
</pre>
<p>You can also use named parameters to specify an alternate source for a element.</p>

<pre>    $query = HTML::Query-&gt;new( file =&gt; $file );
    $query = HTML::Query-&gt;new( text =&gt; $text );
</pre>
<p>In this case, the HTML::TreeBuilder module is used to parse the source file or text into a tree of HTML::Element objects.</p>
<p>For the sake of completeness, you can also specify element trees and queries using named parameters:</p>

<pre>    $query = HTML::Query-&gt;new( tree  =&gt; $tree );
    $query = HTML::Query-&gt;new( query =&gt; $query );
</pre>
<p>You can freely mix and match elements, queries and named sources. The query will be constructed as an aggregate across them all.</p>

<pre>    $q = HTML::Query-&gt;new(
        text  =&gt; $text1,
        text  =&gt; $text2,
        file  =&gt; $file1,
        file  =&gt; $file2,
        tree  =&gt; $tree,
        query =&gt; $query1,
    );
</pre>
<p>The final, optional argument can be a selector specification. This is immediately passed to the <b>query()</b> method which will return a new query with only those elements selected.</p>

<pre>    my $spec = 'ul.menu li a';              # &lt;ul class=&quot;menu&quot;&gt;..&lt;li&gt;..&lt;a&gt;
    my $query = HTML::Query-&gt;new( $tree, $spec );
    my $query = HTML::Query-&gt;new( text =&gt; $text, $spec );
    my $query = HTML::Query-&gt;new(
        text =&gt; $text,
        file =&gt; $file,
        $spec
    );
</pre>
<p>The list of arguments can also be passed by reference to a list.</p>

<pre>    my $query = HTML::Query-&gt;new(\@args);
</pre> <h3>query($spec)</h3>
<p>This method locates the descendant elements identified by the $spec argument for each element in the query. It then internally stores the results for requerying or return. See <b>get_elements()</b>.</p>

<pre>    my $query = HTML::Query-&gt;new(\@args);
    my $results = $query-&gt;query($spec);
</pre>
<p>See &quot;QUERY SYNTAX&quot; for the permitted syntax of the $spec argument.</p> <h3><b>get_elements()</b></h3>
<p>This method returns the stored results from a query. In list context it returns a list of matching HTML::Element objects. In scalar context it returns a reference to the results array.</p>

<pre>    my $query = HTML::Query-&gt;new(\@args);
    my $results = $query-&gt;query($spec);
    my @elements  = $results-&gt;query($spec)-&gt;get_elements();
    my $elements  = $results-&gt;query($spec)-&gt;get_elements();
</pre> <h3><b>get_specificity()</b></h3>
<p>Calculate the specificity for any given passed selector, a critical factor in determining how best to apply the cascade</p>
<p>A selector's specificity is calculated as follows:</p>
<p>* count the number of ID attributes in the selector (= a) * count the number of other attributes and pseudo-classes in the selector (= b) * count the number of element names in the selector (= c) * ignore pseudo-elements.</p>
<p>The specificity is based only on the form of the selector. In particular, a selector of the form &quot;[id=p33]&quot; is counted as an attribute selector (a=0, b=0, c=1, d=0), even if the id attribute is defined as an &quot;ID&quot; in the source document's DTD.</p>
<p>See the following spec for additional details: &lt;http://www.w3.org/TR/CSS21/cascade.html#specificity&gt;</p> <h3><b>size()</b></h3>
<p>Returns the number of elements in the query.</p> <h3><b>first()</b></h3>
<p>Returns the first element in the query.</p>

<pre>    my $elem = $query-&gt;first;
</pre>
<p>If the query is empty then an exception will be thrown. If you would rather have an undefined value returned then you can use the &quot;try&quot; method inherited from Badger::Base. This effectively wraps the call to first() in an &quot;eval&quot; block to catch any exceptions thrown.</p>

<pre>    my $elem = $query-&gt;try('first') || warn &quot;no first element\n&quot;;
</pre> <h3><b>last()</b></h3>
<p>Similar to <b>first()</b>, but returning the last element in the query.</p>

<pre>    my $elem = $query-&gt;last;
</pre> <h3><b>list()</b></h3>
<p>Returns a list of the HTML::Element object in the query in list context, or a reference to a list in scalar context.</p>

<pre>    my @elems = $query-&gt;list;
    my $elems = $query-&gt;list;
</pre> <h3>AUTOLOAD</h3>
<p>The &quot;AUTOLOAD&quot; method maps any other method calls to the HTML::Element objects in the list. When called in list context it returns a list of the values returned from calling the method on each element. In scalar context it returns a reference to a list of return values.</p>

<pre>    my @text_blocks = $query-&gt;as_trimmed_text;
    my $text_blocks = $query-&gt;as_trimmed_text;
</pre> <h2>KNOWN BUGS</h2> <h3>Attribute Values</h3>
<p>It is not possible to use &quot;]&quot; in an attribute value. This is due to a limitation in the parser which will be fixed RSN.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>MAINTAINER</h2>
<p>Kevin Kamel &lt;kamelkev@mailermailer.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Vivek Khera &lt;vivek@khera.org&gt; Michael Peters &lt;wonko@cpan.org&gt; David Gray &lt;cpan@doesntsuck.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>HTML::Tree, HTML::Element, HTML::TreeBuilder, pQuery, &lt;http://jQuery.com/&gt;</p>
