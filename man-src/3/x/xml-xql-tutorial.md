---
title: "XML::XQL::Tutorial(3)"
name: "xml-xql-tutorial"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xql-tutorial/"
description: "XML::XQL::Tutorial – Describes the XQL query syntax"
---

<p>XML::XQL::Tutorial – Describes the XQL query syntax</p> <h2>DESCRIPTION</h2>
<p>This document describes basic the features of the XML Query Language (XQL.) A proposal for the XML Query Language (XQL) specification was submitted to the XSL Working Group in September 1998. The spec can be found at &lt;http://www.w3.org/TandS/QL/QL98/pp/xql.html&gt;. Since it is only a proposal at this point, things may change, but it is very likely that the final version will be close to the proposal. Most of this document was copied straight from the spec.</p>
<p>See also the XML::XQL man page.</p> <h2>INTRODUCTION</h2>
<p>XQL (XML Query Language) provides a natural extension to the XSL pattern language. It builds upon the capabilities XSL provides for identifying classes of nodes, by adding Boolean logic, filters, indexing into collections of nodes, and more.</p>
<p>XQL is designed specifically for XML documents. It is a general purpose query language, providing a single syntax that can be used for queries, addressing, and patterns. XQL is concise, simple, and powerful.</p>
<p>XQL is designed to be used in many contexts. Although it is a superset of XSL patterns, it is also applicable to providing links to nodes, for searching repositories, and for many other applications.</p>
<p>Note that the term XQL is a working term for the language described in this proposal. It is not their intent that this term be used permanently. Also, beware that another query language exists called XML-QL, which uses a syntax very similar to SQL.</p>
<p>The XML::XQL module has added functionality to the XQL spec, called <i>XQL+</i>. To allow only XQL functionality as described in the spec, use the XML::XQL::Strict module. Note that the XQL spec makes the distinction between core XQL and XQL extensions. This implementation makes no distinction and the Strict module, therefore, implements everything described in the XQL spec. See the XML::XQL man page for more information about the Strict module. This tutorial will clearly indicate when referring to XQL+.</p> <h2>XQL Patterns</h2>
<p>This section describes the core XQL notation. These features should be part of every XQL implementation, and serve as the base level of functionality for its use in different technologies.</p>
<p>The basic syntax for XQL mimics the URI directory navigation syntax, but instead of specifying navigation through a physical file structure, the navigation is through elements in the XML tree.</p>
<p>For example, the following URI means find the foo.jpg file within the bar directory:</p>

<pre>     bar/foo.jpg
</pre>
<p>Similarly, in XQL, the following means find the collection of fuz elements within baz elements:</p>

<pre>     baz/fuz
</pre>
<p>Throughout this document you will find numerous samples. They refer to the data shown in the sample file at the end of this man page.</p> <h2>Context</h2>
<p>A <i>context</i> is the set of nodes against which a query operates. For the entire query, which is passed to the XML::XQL::Query constructor through the <i>Expr</i> option, the context is the list of input nodes that is passed to the <b>query()</b> method.</p>
<p>XQL allows a query to select between using the current context as the input context and using the 'root context' as the input context. The 'root context' is a context containing only the root-most element of the document. When using XML::DOM, this is the Document object.</p>
<p>By default, a query uses the current context. A query prefixed with '/' (forward slash) uses the root context. A query may optionally explicitly state that it is using the current context by using the './' (dot, forward slash) prefix. Both of these notations are analogous to the notations used to navigate directories in a file system.</p>
<p>The './' prefix is only required in one situation. A query may use the '//' operator to indicate recursive descent. When this operator appears at the beginning of the query, the initial '/' causes the recursive decent to perform relative to the root of the document or repository. The prefix './/' allows a query to perform a recursive descent relative to the current context.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements within the current context. Since the period is really not used alone, this example forward-references other features:  <pre>     ./author
    </pre> <p>Note that this is equivalent to:</p>  <pre>     author
    </pre> <p>Find the root element (bookstore) of this document:</p>  <pre>     /bookstore
    </pre> <p>Find all author elements anywhere within the current document:</p>  <pre>     //author
    </pre> <p>Find all books where the value of the style attribute on the book is equal to the value of the specialty attribute of the bookstore element at the root of the document:</p>  <pre>     book[/bookstore/@specialty = @style]
    </pre> </dd>
</dl> <h2>Query Results</h2>
<p>The collection returned by an XQL expression preserves document order, hierarchy, and identity, to the extent that these are defined. That is, a collection of elements will always be returned in document order without repeats. Note that the spec states that the order of attributes within an element is undefined, but that this implementation does keep attributes in document order. See the XML::XQL man page for more details regarding <i>Document Order</i>.</p> <h2>Collections - 'element' and '.'</h2>
<p>The collection of all elements with a certain tag name is expressed using the tag name itself. This can be qualified by showing that the elements are selected from the current context './', but the current context is assumed and often need not be noted explicitly.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all first-name elements. These examples are equivalent:  <pre>     ./first-name
     first-name
    </pre> <p>Find all unqualified book elements:</p>  <pre>     book
    </pre> <p>Find all first.name elements:</p>  <pre>     first.name
    </pre> </dd>
</dl> <h2>Selecting children and descendants - '/' and '//'</h2>
<p>The collection of elements of a certain type can be determined using the path operators ('/' or '//'). These operators take as their arguments a collection (left side) from which to query elements, and a collection indicating which elements to select (right side). The child operator ('/')selects from immediate children of the left-side collection, while the descendant operator ('//') selects from arbitrary descendants of the left-side collection. In effect, the '//' can be thought of as a substitute for one or more levels of hierarchy. Note that the path operators change the context as the query is performed. By stringing them together users can 'drill down' into the document.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all first-name elements within an author element. Note that the author children of the current context are found, and then first-name children are found relative to the context of the author elements:  <pre>     author/first-name
    </pre> <p>Find all title elements, one or more levels deep in the bookstore (arbitrary descendants):</p>  <pre>     bookstore//title
    </pre> <p>Note that this is different from the following query, which finds all title elements that are grandchildren of bookstore elements:</p>  <pre>     bookstore/*/title
    </pre> <p>Find emph elements anywhere inside book excerpts, anywhere inside the bookstore:</p>  <pre>     bookstore//book/excerpt//emph
    </pre> <p>Find all titles, one or more levels deep in the current context. Note that this situation is essentially the only one where the period notation is required:</p>  <pre>     .//title
    </pre> </dd>
</dl> <h2>Collecting element children - '*'</h2>
<p>An element can be referenced without using its name by substituting the '*' collection. The '*' collection returns all elements that are children of the current context, regardless of their tag name.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all element children of author elements:  <pre>     author/*
    </pre> <p>Find all last-names that are grand-children of books:</p>  <pre>     book/*/last-name
    </pre> <p>Find the grandchildren elements of the current context:</p>  <pre>     */*
    </pre> <p>Find all elements with specialty attributes. Note that this example uses subqueries, which are covered in Filters, and attributes, which are discussed in Finding an attribute:</p>  <pre>     *[@specialty]
    </pre> </dd>
</dl> <h2>Finding an attribute - '@'</h2>
<p>Attribute names are preceded by the '@' symbol. XQL is designed to treat attributes and sub-elements impartially, and capabilities are equivalent between the two types wherever possible.</p>
<p>Note: attributes cannot contain subelements. Thus, attributes cannot have path operators applied to them in a query. Such expressions will result in a syntax error. The XQL spec states that attributes are inherently unordered and indices cannot be applied to them, but this implementation allows it.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find the style attribute of the current element context:  <pre>     @style
    </pre> <p>Find the exchange attribute on price elements within the current context:</p>  <pre>     price/@exchange
    </pre> <p>The following example is not valid:</p>  <pre>     price/@exchange/total
    </pre> <p>Find all books with style attributes. Note that this example uses subqueries, which are covered in Filters:</p>  <pre>     book[@style]
    </pre> <p>Find the style attribute for all book elements:</p>  <pre>     book/@style
    </pre> </dd>
</dl> <h2>XQL Literals</h2>
<p>XQL query expressions may contain literal values (i.e. constants.) Numbers (integers and floats) are wrapped in XML::XQL::Number objects and strings in XML::XQL::Text objects. Booleans (as returned by <b>true()</b> and <b>false()</b>) are wrapped in XML::XQL::Boolean objects.</p>
<p>Strings must be enclosed in single or double quotes. Since XQL does not allow escaping of special characters, it's impossible to create a string with both a single and a double quote in it. To remedy this, XQL+ has added the q// and qq// string delimiters which behave just like they do in Perl.</p>
<p>For Numbers, exponential notation is not allowed. Use the XQL+ function <b>eval()</b> to circumvent this problem. See XML::XQL man page for details.</p>
<p>The empty list or undef is represented by [] (i.e. reference to empty array) in this implementation.</p>
<dl> 
<dt>Example</dt> 
<dd>Integer Numbers:  <pre>     234
     -456
    </pre> <p>Floating point Numbers:</p>  <pre>     1.23
     -0.99
    </pre> <p>Strings:</p>  <pre>     &quot;some text with 'single' quotes&quot;
     'text with &quot;double&quot; quotes'
    </pre> <p>Not allowed:</p>  <pre>     1.23E-4         (use eval(&quot;1.23E-4&quot;, &quot;Number&quot;) in XQL+)          
     &quot;can't use \&quot;double \&quot;quotes&quot;  (use q/can't use &quot;double&quot; quotes/ in XQL+)
    </pre> </dd>
</dl> <h2>Grouping - '()'</h2>
<p>Parentheses can be used to group collection operators for clarity or where the normal precedence is inadequate to express an operation.</p> <h2>Filters - '[]'</h2>
<p>Constraints and branching can be applied to any collection by adding a filter clause '[ ]' to the collection. The filter is analogous to the SQL WHERE clause with ANY semantics. The filter contains a query within it, called the subquery. The subquery evaluates to a Boolean, and is tested for each element in the collection. Any elements in the collection failing the subquery test are omitted from the result collection.</p>
<p>For convenience, if a collection is placed within the filter, a Boolean TRUE is generated if the collection contains any members, and a FALSE is generated if the collection is empty. In essence, an expression such as author/degree implies a collection-to-Boolean conversion function like the following mythical 'there-exists-a' method.</p>

<pre>     author[.there-exists-a(degree)]
</pre>
<p>Note that any number of filters can appear at a given level of an expression. Empty filters are not allowed.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all books that contain at least one excerpt element:  <pre>     book[excerpt]
    </pre> <p>Find all titles of books that contain at least one excerpt element:</p>  <pre>     book[excerpt]/title
    </pre> <p>Find all authors of books where the book contains at least one excerpt, and the author has at least one degree:</p>  <pre>     book[excerpt]/author[degree]
    </pre> <p>Find all books that have authors with at least one degree:</p>  <pre>     book[author/degree]
    </pre> <p>Find all books that have an excerpt and a title:</p>  <pre>     book[excerpt][title]
    </pre> </dd>
</dl> <h3>Any and all semantics - '$any$' and '$all$'</h3>
<p>Users can explicitly indicate whether to use any or all semantics through the $any$ and $all$ keywords.</p>
<p>$any$ flags that a condition will hold true if any item in a set meets that condition. $all$ means that all elements in a set must meet the condition for the condition to hold true.</p>
<p>$any$ and $all$ are keywords that appear before a subquery expression within a filter.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements where one of the last names is Bob:  <pre>     author[last-name = 'Bob']
     author[$any$ last-name = 'Bob']
    </pre> <p>Find all author elements where none of the last-name elements are Bob:</p>  <pre>     author[$all$ last-name != 'Bob']
    </pre> <p>Find all author elements where the first last name is Bob:</p>  <pre>     author[last-name[0] = 'Bob']
    </pre> </dd>
</dl> <h2>Indexing into a collection - '[]' and '$to$'</h2>
<p>XQL makes it easy to find a specific node within a set of nodes. Simply enclose the index ordinal within square brackets. The ordinal is 0 based.</p>
<p>A range of elements can be returned. To do so, specify an expression rather than a single value inside of the subscript operator (square brackets). Such expressions can be a comma separated list of any of the following:</p>

<pre>  n             Returns the nth element
  -n            Returns the element that is n-1 units from the last element. 
                E.g., -1 means the last element. -2 is the next to last element.
  m $to$ n      Returns elements m through n, inclusive
</pre>
<dl> 
<dt>Examples:</dt> 
<dd>Find the first author element:  <pre>     author[0]
    </pre> <p>Find the third author element that has a first-name:</p>  <pre>     author[first-name][2]
    </pre> <p>Note that indices are relative to the parent. In other words, consider the following data:</p>  <pre>     &lt;x&gt;
       &lt;y/&gt;
       &lt;y/&gt;
     &lt;/x&gt;
     &lt;x&gt;
       &lt;y/&gt;
       &lt;y/&gt;
     &lt;/x&gt;
    </pre> <p>The following expression will return the first y from each of the x's:</p>  <pre>     x/y[0]
    </pre> <p>The following will return the first y from the entire set of y's within x's:</p>  <pre>     (x/y)[0]
    </pre> <p>The following will return the first y from the first x:</p>  <pre>     x[0]/y[0]
    </pre> <p>Find the first and fourth author elements:</p>  <pre>     author[0,3]
    </pre> <p>Find the first through fourth author elements:</p>  <pre>     author[0 $to$ 3]
    </pre> <p>Find the first, the third through fifth, and the last author elements:</p>  <pre>     author[0, 2 $to$ 4, -1]
    </pre> <p>Find the last author element:</p>  <pre>     author[-1]
    </pre> </dd>
</dl> <h2>Boolean Expressions</h2>
<p>Boolean expressions can be used within subqueries. For example, one could use Boolean expressions to find all nodes of a particular value, or all nodes with nodes in particular ranges. Boolean expressions are of the form ${op}$, where {op} may be any expression of the form {b|a} - that is, the operator takes lvalue and rvalue arguments and returns a Boolean result.</p>
<p>Note that the XQL Extensions section defines additional Boolean operations.</p> <h3>Boolean AND and OR - '$and$' and '$or$'</h3>
<p>$and$ and $or$ are used to perform Boolean ands and ors.</p>
<p>The Boolean operators, in conjunction with grouping parentheses, can be used to build very sophisticated logical expressions.</p>
<p>Note that spaces are not significant and can be omitted, or included for clarity as shown here.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements that contain at least one degree and one award.  <pre>     author[degree $and$ award]
    </pre> <p>Find all author elements that contain at least one degree or award and at least one publication.</p>  <pre>     author[(degree $or$ award) $and$ publication]
    </pre> </dd>
</dl> <h3>Boolean NOT - '$not$'</h3>
<p>$not$ is a Boolean operator that negates the value of an expression within a subquery.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements that contain at least one degree element and that contain no publication elements.  <pre>     author[degree $and$ $not$ publication]
    </pre> <p>Find all author elements that contain publications elements but do not contain either degree elements or award elements.</p>  <pre>     author[$not$ (degree $or$ award) $and$ publication]
    </pre> </dd>
</dl> <h2>Union and intersection - '$union$', '|' and '$intersect$'</h2>
<p>The $union$ operator (shortcut is '|') returns the combined set of values from the query on the left and the query on the right. Duplicates are filtered out. The resulting list is sorted in document order.</p>
<p>Note: because this is a union, the set returned may include 0 or more elements of each element type in the list. To restrict the returned set to nodes that contain at least one of each of the elements in the list, use a filter, as discussed in Filters.</p>
<p>The $intersect$ operator returns the set of elements in common between two sets.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all first-names and last-names:  <pre>     first-name $union$ last-name
    </pre> <p>Find all books and magazines from a bookstore:</p>  <pre>     bookstore/(book | magazine)
    </pre> <p>Find all books and all authors:</p>  <pre>     book $union$ book/author
    </pre> <p>Find the first-names, last-names, or degrees from authors within either books or magazines:</p>  <pre>     (book $union$ magazine)/author/(first-name $union$ last-name $union$ degree)
    </pre> <p>Find all books with author/first-name equal to 'Bob' and all magazines with price less than 10:</p>  <pre>     book[author/first-name = 'Bob'] $union$ magazine[price $lt$ 10]
    </pre> </dd>
</dl> <h2>Equivalence - '$eq$', '=', '$ne$' and '!='</h2>
<p>The '=' sign is used for equality; '!=' for inequality. Alternatively, $eq$ and <br/> $ne$ can be used for equality and inequality.</p>
<p>Single or double quotes can be used for string delimiters in expressions. This makes it easier to construct and pass XQL from within scripting languages.</p>
<p>For comparing values of elements, the <b>value()</b> method is implied. That is, last-name &lt; 'foo' really means last-name!<b>value()</b> &lt; 'foo'.</p>
<p>Note that filters are always with respect to a context. That is, the expression book[author] means for every book element that is found, see if it has an author subelement. Likewise, book[author = 'Bob'] means for every book element that is found, see if it has a subelement named author whose value is 'Bob'. One can examine the value of the context as well, by using the . (period). For example, book[. = 'Trenton'] means for every book that is found, see if its value is 'Trenton'.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements whose last name is Bob:  <pre>     author[last-name = 'Bob']
     author[last-name $eq$ 'Bob']
    </pre> <p>Find all authors where the from attribute is not equal to 'Harvard':</p>  <pre>     degree[@from != 'Harvard']
     degree[@from $ne$ 'Harvard']
    </pre> <p>Find all authors where the last-name is the same as the /guest/last-name element:</p>  <pre>     author[last-name = /guest/last-name]
    </pre> <p>Find all authors whose text is 'Matthew Bob':</p>  <pre>     author[. = 'Matthew Bob']
     author = 'Matthew Bob'
    </pre> </dd>
</dl> <h3>Comparison - '&lt;', '&lt;=', '&gt;', '&gt;=', '$lt', '$ilt$' etc.</h3>
<p>A set of binary comparison operators is available for comparing numbers and strings and returning Boolean results. $lt$, $le$, $gt$, $ge$ are used for less than, less than or equal, greater than, or greater than or equal. These same operators are also available in a case insensitive form: $ieq$, $ine$, $ilt$, $ile$, $igt$, $ige$.</p>
<p>&lt;, &lt;=, &gt; and &gt;= are allowed short cuts for $lt$, $le$, $gt$ and $ge$.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all author elements whose last name is bob and whose price is &gt; 50  <pre>     author[last-name = 'Bob' $and$ price $gt$ 50]
    </pre> <p>Find all authors where the from attribute is not equal to 'Harvard':</p>  <pre>     degree[@from != 'Harvard']
    </pre> <p>Find all authors whose last name begins with 'M' or greater:</p>  <pre>     author[last-name $ge$ 'M']
    </pre> <p>Find all authors whose last name begins with 'M', 'm' or greater:</p>  <pre>     author[last-name $ige$ 'M']
    </pre> <p>Find the first three books:</p>  <pre>     book[index() $le$ 2]
    </pre> <p>Find all authors who have more than 10 publications:</p>  <pre>     author[publications!count() $gt$ 10]
    </pre> </dd>
</dl> <h3>XQL+ Match operators - '$match$', '$no_match$', '=~' and '!~'</h3>
<p>XQL+ defines additional operators for pattern matching. The $match$ operator (shortcut is '=~') returns TRUE if the lvalue matches the pattern described by the rvalue. The $no_match$ operator (shortcut is '!~') returns FALSE if they match. Both lvalue and rvalue are first cast to strings.</p>
<p>The rvalue string should have the syntax of a Perl rvalue, that is the delimiters should be included and modifiers are allowed. When using delimiters other than slashes '/', the 'm' should be included. The rvalue should be a string, so don't forget the quotes! (Or use the q// or qq// delimiters in XQL+, see XML::XQL man page.)</p>
<p>Note that you can't use the Perl substitution operator s/// here. Try using the XQL+ <b>subst()</b> function instead.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all authors whose name contains bob or Bob:  <pre>    author[first-name =~ '/[Bb]ob/']
    </pre> <p>Find all book titles that don't contain 'Trenton' (case-insensitive):</p>  <pre>    book[title !~ 'm!trenton!i']
    </pre> </dd>
</dl> <h3>Oher XQL+ comparison operators - '$isa', '$can$'</h3>
<p>See the XML::XQL man page for other operators available in XQL+.</p> <h3>Comparisons and vectors</h3>
<p>The lvalue of a comparison can be a vector or a scalar. The rvalue of a comparison must be a scalar or a value that can be cast at runtime to a scalar.</p>
<p>If the lvalue of a comparison is a set, then any (exists) semantics are used for the comparison operators. That is, the result of a comparison is true if any item in the set meets the condition.</p> <h3>Comparisons and literals</h3>
<p>The spec states that the lvalue of an expression cannot be a literal. That is, <i>'1' = a</i> is not allowed. This implementation allows it, but it's not clear how useful that is.</p> <h3>Casting of literals during comparison</h3>
<p>Elements, attributes and other XML node types are casted to strings (Text) by applying the <b>value()</b> method. The <b>value()</b> method calls the <b>text()</b> method by default, but this behavior can be altered by the user, so the <b>value()</b> method may return other XQL data types.</p>
<p>When two values are compared, they are first casted to the same type. See the XML::XQL man page for details on casting.</p>
<p>Note that the XQL spec is not very clear on how values should be casted for comparison. Discussions with the authors of the XQL spec revealed that there was some disagreement and their implementations differed on this point. This implementation is closest to that of Joe Lapp from webMethods, Inc.</p> <h2>Methods - '<b>method()</b>' or 'query!<b>method()</b>'</h2>
<p>XQL makes a distinction between functions and methods. See the XML::XQL man page for details.</p>
<p>XQL provides methods for advanced manipulation of collections. These methods provide specialized collections of nodes (see Collection methods), as well as information about sets and nodes.</p>
<p>Methods are of the form <i>method(arglist)</i></p>
<p>Consider the query book[author]. It will find all books that have authors. Formally, we call the book corresponding to a particular author the reference node for that author. That is, every author element that is examined is an author for one of the book elements. (See the Annotated XQL BNF Appendix for a much more thorough definition of reference node and other terms. See also the XML::XQL man page.) Methods always apply to the reference node.</p>
<p>For example, the <b>text()</b> method returns the text contained within a node, minus any structure. (That is, it is the concatenation of all text nodes contained with an element and its descendants.) The following expression will return all authors named 'Bob':</p>

<pre>     author[text() = 'Bob']
</pre>
<p>The following will return all authors containing a first-name child whose text is 'Bob':</p>

<pre>     author[first-name!text() = 'Bob']
</pre>
<p>The following will return all authors containing a child named Bob:</p>

<pre>     author[*!text() = 'Bob']
</pre>
<p>Method names are case sensitive. See the XML::XQL man page on how to define your own methods and functions.</p> <h3>Information methods</h3>
<p>The following methods provide information about nodes in a collection. These methods return strings or numbers, and may be used in conjunction with comparison operators within subqueries.</p>
<dl> 
<dt>Method: <b>text()</b></dt> 
<dd>The <b>text()</b> method concatenates text of the descendents of a node, normalizing white space along the way. White space will be preserved for a node if the node has the xml:space attribute set to 'preserve', or if the nearest ancestor with the xml:space attribute has the attribute set to 'preserve'. When white space is normalized, it is normalized across the entire string. Spaces are used to separate the text between nodes. When entity references are used in a document, spacing is not inserted around the entity refs when they are expanded. <p>In this implementation, the method may receive an optional parameter to indicate whether the <b>text()</b> of Element nodes should include the <b>text()</b> of its Element descendants. See XML::XQL man page for details.</p> <p>Examples:</p> <p>Find the authors whose last name is 'Bob':</p>  <pre>     author[last-name!text() = 'Bob']
    </pre> <p>Note this is equivalent to:</p>  <pre>     author[last-name = 'Bob']
    </pre> <p>Find the authors with value 'Matthew Bob':</p>  <pre>     author[text() = 'Matthew Bob']
     author[. = 'Matthew Bob']
     author = 'Matthew Bob'
    </pre> </dd> 
<dt>Method: <b>rawText()</b></dt> 
<dd>The <b>rawText()</b> method is similar to the <b>text()</b> method, but it does not normalize whitespace. <p>In this implementation, the method may receive an optional parameter to indicate whether the <b>rawText()</b> of Element nodes should include the <b>rawText()</b> of its Element descendants. See XML::XQL man page for details.</p> </dd> 
<dt>Method: <b>value()</b></dt> 
<dd>Returns a type cast version of the value of a node. If no data type is provided, returns the same as <b>text()</b>.</dd>
</dl> <dl> 
<dt>Shortcuts</dt> 
<dd>For the purposes of comparison, value( )is implied if omitted. In other words, when two items are compared, the comparison is between the value of the two items. Remember that in absence of type information, <b>value()</b> returns <b>text()</b>. <p>The following examples are equivalent:</p>  <pre>     author[last-name!value() = 'Bob' $and$ first-name!value() = 'Joe']
     author[last-name = 'Bob' $and$ first-name = 'Joe']
     price[@intl!value() = 'canada']
     price[@intl = 'canada']
    </pre> </dd>
</dl> 
<dl> 
<dt>Method: <b>nodeType()</b></dt> 
<dd>Returns a number to indicate the type of the node. The values were based on the node type values in the DOM:  <pre>        element         1
        attribute       2
        text            3
        entity          6       (not in XQL spec)
        PI              7
        comment         8
        document        9
        doc. fragment   10      (not in XQL spec)
        notation        11      (not in XQL spec)
    </pre> <p>Note that in XQL, CDATASection nodes and EntityReference nodes also return 3, whereas in the DOM CDATASection returns 4 and EntityReference returns 5. Use the XQL+ method <b>DOM_nodeType()</b> to get DOM node type values. See the XML::DOM man page for node type values of nodes not mentioned here.</p> </dd> 
<dt>Method: nodeTypeString</dt> 
<dd>Returns the name of the node type in lowercase or an empty string. The following node types are currently supported 1 (element), 2 (attribute), 3 (text), 7 (processing_instruction), 8 (comment), 9 (document)</dd> 
<dt>Method: <b>nodeName()</b></dt> 
<dd>Returns the tag name for Element nodes and the attribute name of attributes.</dd>
</dl> <h3>Collection index methods</h3>
<dl> 
<dt>Method: <b>index()</b></dt> 
<dd>Returns the index of the value within the search context (i.e. with the input list of the subquery.) This is not necessarily the same as the index of a node within its parent node. Note that the XQL spec doesn't explain it well.</dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd>Find the first 3 degrees:  <pre>     degree[index() $lt$ 3]
    </pre> <p>Note that it skips over other nodes that may exist between the degree elements.</p> <p>Consider the following data:</p>  <pre>     &lt;x&gt;
       &lt;y/&gt;
       &lt;y/&gt;
     &lt;/x&gt;
     &lt;x&gt;
       &lt;y/&gt;
       &lt;y/&gt;
     &lt;/x&gt;
    </pre> <p>The following expression will return the first y from each x:</p>  <pre>     x/y[index() = 0]
    </pre> <p>This could also be accomplished by (see Indexing into a Collection):</p>  <pre>     x/y[0]
    </pre> </dd>
</dl> 
<dl> 
<dt>Method: <b>end()</b></dt> 
<dd>The <b>end()</b> method returns true for the last element in the search context. Again, the XQL spec does not explain it well.</dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd>Find the last book:  <pre>     book[end()]
    </pre> <p>Find the last author for each book:</p>  <pre>     book/author[end()]
    </pre> <p>Find the last author from the entire set of authors of books:</p>  <pre>     (book/author)[end()]
    </pre> </dd>
</dl>  <h3>Aggregate methods</h3>
<dl> 
<dt>Method: count( [QUERY] )</dt> 
<dd>Returns the number of values inside the search context. In XQL+, when the optional QUERY parameter is supplied, it returns the number of values returned by the QUERY.</dd>
</dl> <h3>Namespace methods</h3>
<p>The following methods can be applied to a node to return namespace information.</p>
<dl> 
<dt>Method: <b>baseName()</b></dt> 
<dd>Returns the local name portion of the node, excluding the prefix. Local names are defined only for element nodes and attribute nodes. The local name of an element node is the local portion of the node's element type name. The local name of an attribute node is the local portion of the node's attribute name. If a local name is not defined for the reference node, the method evaluates to the empty set.</dd> 
<dt>Method: <b>namespace()</b></dt> 
<dd>Returns the URI for the namespace of the node. Namespace URIs are defined only for element nodes and attribute nodes. The namespace URI of an element node is the namespace URI associated with the node's element type name. The namespace URI of an attribute node is the namespace URI associated with the node's attribute name. If a namespace URI is not defined for the reference node, the method evaluates to the empty set.</dd> 
<dt>Method: <b>prefix()</b></dt> 
<dd>Returns the prefix for the node. Namespace prefixes are defined only for element nodes and attribute nodes. The namespace prefix of an element node is the shortname for the namespace of the node's element type name. The namespace prefix of an attribute node is the shortname for the namespace of the node's attribute name. If a namespace prefix is not defined for the reference node, the method evaluates to the empty set. <p>The spec states: A node's namespace prefix may be defined within the query expression, within the document under query, or within both the query expression and the document under query. If it is defined in both places the prefixes may not agree. In this case, the prefix assigned by the query expression takes precedence. In this implementation you cannot define the namespace for a query, so this can never happen.</p> </dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd>Find all unqualified book elements. Note that this does not return my:book elements:  <pre>     book
    </pre> <p>Find all book elements with the prefix 'my'. Note that this query does not return unqualified book elements:</p>  <pre>     my:book
    </pre> <p>Find all book elements with a 'my' prefix that have an author subelement:</p>  <pre>     my:book[author]
    </pre> <p>Find all book elements with a 'my' prefix that have an author subelement with a my prefix:</p>  <pre>     my:book[my:author]
    </pre> <p>Find all elements with a prefix of 'my':</p>  <pre>     my:*
    </pre> <p>Find all book elements from any namespace:</p>  <pre>     *:book
    </pre> <p>Find any element from any namespace:</p>  <pre>     *
    </pre> <p>Find the style attribute with a 'my' prefix within a book element:</p>  <pre>     book/@my:style
    </pre> </dd>
</dl> <p>All attributes of an element can be returned using @*. This is potentially useful for applications that treat attributes as fields in a record.</p>
<dl> 
<dt>Examples:</dt> 
<dd>Find all attributes of the current element context:  <pre>     @*
    </pre> <p>Find style attributes from any namespace:</p>  <pre>     @*:style
    </pre> <p>Find all attributes from the 'my' namespace, including unqualified attributes on elements from the 'my' namespace:</p>  <pre>     @my:*
    </pre> </dd>
</dl>  <h2>Functions</h2>
<p>This section defines the functions of XQL. The spec states that: XQL defines two kinds of functions: collection functions and pure functions. Collection functions use the search context of the Invocation instance, while pure functions ignore the search context, except to evaluate the function's parameters. A collection function evaluates to a subset of the search context, and a pure function evaluates to either a constant value or to a value that depends only on the function's parameters.</p>
<p>Don't worry if you don't get it. Just use them!</p> <h3>Collection functions</h3>
<p>The collection functions provide access to the various types of nodes in a document. Any of these collections can be constrained and indexed. The collections return the set of children of the reference node meeting the particular restriction.</p>
<dl> 
<dt>Function: <b>textNode()</b></dt> 
<dd>The collection of text nodes.</dd> 
<dt>Function: <b>comment()</b></dt> 
<dd>The collection of comment nodes.</dd> 
<dt>Function: <b>pi()</b></dt> 
<dd>The collection of processing instruction nodes.</dd> 
<dt>Function: element( [NAME] )</dt> 
<dd>The collection of all element nodes. If the optional text parameter is provided, it only returns element children matching that particular name.</dd> 
<dt>Function: attribute( [NAME] )</dt> 
<dd>The collection of all attribute nodes. If the optional text parameter is provided, it only returns attributes matching that particular name.</dd> 
<dt>Function: <b>node()</b></dt> 
<dd>The collection of all non-attribute nodes.</dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd>Find the second text node in each p element in the current context:  <pre>     p/textNode()[1]
    </pre> <p>Find the second comment anywhere in the document. See Context for details on setting the context to the document root:</p>  <pre>     //comment()[1]
    </pre> </dd>
</dl>  <h3>Other XQL Functions</h3>
<dl> 
<dt>Function: ancestor(QUERY)</dt> 
<dd>Finds the nearest ancestor matching the provided query. It returns either a single element result or an empty set []. Note that this node is never the reference node itself.</dd>
</dl> <dl> 
<dt>Examples:</dt> 
<dd>Find the nearest book ancestor of the current element:  <pre>     ancestor(book)
    </pre> <p>Find the nearest ancestor author element that is contained in a book element:</p>  <pre>     ancestor(book/author)
    </pre> </dd>
</dl> 
<dl> 
<dt>Function: id(NAME)</dt> 
<dd>Pure function that evaluates to a set. The set contains an element node that has an 'id' attribute whose value is identical to the string that the Text parameter quotes. The element node may appear anywhere within the document under query. If more than one element node meets these criteria, the function evaluates to a set that contains the first node appearing in a document ordering of the nodes.</dd> 
<dt>Function: <b>true()</b> and <b>false()</b></dt> 
<dd>Pure functions that each evaluate to a Boolean. &quot;<b>true()</b>&quot; evaluates to 'true', and &quot;<b>false()</b>&quot; evaluates to 'false'. These functions are useful in expressions that are constructed using entity references or variable substitution, since they may replace an expression found in an instance of Subquery without violating the syntax required by the instance of Subquery. They return an object of type XML::XQL::Boolean.</dd> 
<dt>Function: date(QUERY)</dt> 
<dd>&quot;date&quot; is a pure function that typecasts the value of its parameter to a set of dates. If the parameter matches a single string, the value of the function is a set containing a single date. If the parameter matches a QUERY, the value of the function is a set of dates, where the set contains one date for each member of the set to which the parameter evaluates. <p>XQL does not define the representation of the date value, nor does it define how the function translates parameter values into dates. This implementation uses the Date::Manip module to parse dates, which accepts almost any imaginable format. See XML::XQL to plug in your own Date implementation.</p> <p>Include the XML::XQL::Date package to add the XQL date type and the <b>date()</b> function, like this:</p>  <pre> use XML::XQL::Date;
    </pre> </dd> 
<dt>Perl builtin functions and other XQL+ functions</dt> 
<dd>XQL+ provides XQL function wrappers for most Perl builtin functions. It also provides other cool functions like <b>subst()</b>, <b>map()</b>, and <b>eval()</b> that allow you to modify documents and embed perl code. If this is still not enough, you can add your own function and methods. See XML::XQL man page for details.</dd>
</dl> <h2>Sequence Operators - ';' and ';;'</h2>
<p>The whitepaper 'The Design of XQL' by Jonathan Robie, which can be found at &lt;http://www.texcel.no/whitepapers/xql-design.html&gt; describes the sequence operators ';;' (precedes) and ';' (immediately precedes.) Although these operators are not included in the XQL spec, I thought I'd add them anyway.</p> <h3>Immediately Precedes - ';'</h3>
<dl> 
<dt>Example:</dt> 
<dd>With the following input:  <pre> &lt;TABLE&gt;
  &lt;ROWS&gt;
   &lt;TR&gt;
    &lt;TD&gt;Shady Grove&lt;/TD&gt;
    &lt;TD&gt;Aeolian&lt;/TD&gt;
   &lt;/TR&gt;
   &lt;TR&gt;
    &lt;TD&gt;Over the River, Charlie&lt;/TD&gt;
    &lt;TD&gt;Dorian&lt;/TD&gt;
   &lt;/TR&gt;
  &lt;/ROWS&gt;
 &lt;/TABLE&gt;
    </pre> <p>Find the TD node that contains &quot;Shady Grove&quot; and the TD node that immediately follows it:</p>  <pre>        //(TD=&quot;Shady Grove&quot; ; TD)
    </pre> </dd>
</dl>
<p>Note that in XML::DOM there is actually a text node with whitespace between the two TD nodes, but those are ignored by this operator, unless the text node has 'xml:space' set to 'preserve'. See ??? for details.</p> <h3>Precedes - ';;'</h3>
<dl> 
<dt>Example:</dt> 
<dd>With the following input (from Hamlet):  <pre> &lt;SPEECH&gt;
  &lt;SPEAKER&gt;MARCELLUS&lt;/SPEAKER&gt;
  &lt;LINE&gt;Tis gone!&lt;/LINE&gt;
  &lt;STAGEDIR&gt;Exit Ghost&lt;/STAGEDIR&gt;
  &lt;LINE&gt;We do it wrong, being so majestical,&lt;/LINE&gt;
  &lt;LINE&gt;To offer it the show of violence;&lt;/LINE&gt;
  &lt;LINE&gt;For it is, as the air, invulnerable,&lt;/LINE&gt;
  &lt;LINE&gt;And our vain blows malicious mockery.&lt;/LINE&gt;
 &lt;/SPEECH&gt;
    </pre> <p>Return the STAGEDIR and all the LINEs that follow it:</p>  <pre>        SPEECH//( STAGEDIR ;; LINE )
    </pre> <p>Suppose an actor playing the ghost wants to know when to exit; that is, he wants to know who says what line just before he is supposed to exit. The line immediately precedes the stagedir, but the speaker may occur at any time before the line. In this query, we will use the &quot;precedes&quot; operator (&quot;;;&quot;) to identify a speaker that precedes the line somewhere within a speech. Our ghost can find the required information with the following query, which selects the speaker, the line, and the stagedir:</p>  <pre>        SPEECH//( SPEAKER ;; LINE ; STAGEDIR=&quot;Exit Ghost&quot;)
    </pre> </dd>
</dl> <h2>Operator Precedence</h2>
<p>The following table lists operators in precedence order, highest precedence first, where operators of a given row have the same precedence. The table also lists the associated productions:</p>

<pre>        Production      Operator(s)
        ----------      -----------
        Grouping        ( )
        Filter          [ ]
        Subscript       [ ]
        Bang            !
        Path            / //
        Match           $match$ $no_match$ =~ !~ (XQL+ only)
        Comparison      = != &lt; &lt;= &gt; &gt;= $eq$ $ne$ $lt$ $le$ $gt$
                        $ge$ $ieq$ $ine$ $ilt$ $ile$ $igt$ $ige$
        Intersection    $intersect$
        Union           $union$ |
        Negation        $not$
        Conjunction     $and$
        Disjunction     $or$
        Sequence        ; ;;
</pre> <h2>Sample XML Document - bookstore.xml</h2>
<p>This file is also stored in samples/bookstore.xml that comes with the XML::XQL distribution.</p>

<pre> &lt;?xml version='1.0'?&gt;
 &lt;!-- This file represents a fragment of a book store inventory database --&gt;
 &lt;bookstore specialty='novel'&gt;
   &lt;book style='autobiography'&gt;
     &lt;title&gt;Seven Years in Trenton&lt;/title&gt;
     &lt;author&gt;
       &lt;first-name&gt;Joe&lt;/first-name&gt;
       &lt;last-name&gt;Bob&lt;/last-name&gt;
       &lt;award&gt;Trenton Literary Review Honorable Mention&lt;/award&gt;
     &lt;/author&gt;
     &lt;price&gt;12&lt;/price&gt;
   &lt;/book&gt;
   &lt;book style='textbook'&gt;
     &lt;title&gt;History of Trenton&lt;/title&gt;
     &lt;author&gt;
       &lt;first-name&gt;Mary&lt;/first-name&gt;
       &lt;last-name&gt;Bob&lt;/last-name&gt;
       &lt;publication&gt;
         Selected Short Stories of
         &lt;first-name&gt;Mary&lt;/first-name&gt; &lt;last-name&gt;Bob&lt;/last-name&gt;
       &lt;/publication&gt;
     &lt;/author&gt;
     &lt;price&gt;55&lt;/price&gt;
   &lt;/book&gt;
   &lt;magazine style='glossy' frequency='monthly'&gt;
     &lt;title&gt;Tracking Trenton&lt;/title&gt;
     &lt;price&gt;2.50&lt;/price&gt;
     &lt;subscription price='24' per='year'/&gt;
   &lt;/magazine&gt;
   &lt;book style='novel' id='myfave'&gt;
     &lt;title&gt;Trenton Today, Trenton Tomorrow&lt;/title&gt;
     &lt;author&gt;
       &lt;first-name&gt;Toni&lt;/first-name&gt;
       &lt;last-name&gt;Bob&lt;/last-name&gt;
       &lt;degree from='Trenton U'&gt;B.A.&lt;/degree&gt;
       &lt;degree from='Harvard'&gt;Ph.D.&lt;/degree&gt;
       &lt;award&gt;Pulizer&lt;/award&gt;
       &lt;publication&gt;Still in Trenton&lt;/publication&gt;
       &lt;publication&gt;Trenton Forever&lt;/publication&gt;
     &lt;/author&gt;
     &lt;price intl='canada' exchange='0.7'&gt;6.50&lt;/price&gt;
     &lt;excerpt&gt;
       &lt;p&gt;It was a dark and stormy night.&lt;/p&gt;
       &lt;p&gt;But then all nights in Trenton seem dark and
       stormy to someone who has gone through what
       &lt;emph&gt;I&lt;/emph&gt; have.&lt;/p&gt;
       &lt;definition-list&gt;
         &lt;term&gt;Trenton&lt;/term&gt;
         &lt;definition&gt;misery&lt;/definition&gt;
       &lt;/definition-list&gt;
     &lt;/excerpt&gt;
   &lt;/book&gt;
   &lt;my:book style='leather' price='29.50' xmlns:my='http://www.placeholder-name-here.com/schema/'&gt;
     &lt;my:title&gt;Who's Who in Trenton&lt;/my:title&gt;
     &lt;my:author&gt;Robert Bob&lt;/my:author&gt;
   &lt;/my:book&gt;
 &lt;/bookstore&gt;
</pre> <h2>SEE ALSO</h2>
<p>The Japanese version of this document can be found on-line at &lt;http://member.nifty.ne.jp/hippo2000/perltips/xml/xql/tutorial.htm&gt;</p>
<p>XML::XQL, XML::XQL::Date, XML::XQL::Query and XML::XQL::DOM</p>
