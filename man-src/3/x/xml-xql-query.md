---
title: "XML::XQL::Query(3)"
name: "xml-xql-query"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xql-query/"
description: "XML::XQL::Query – Creates an XQL query evaluater from a XQL expression"
---

<p>XML::XQL::Query – Creates an XQL query evaluater from a XQL expression</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::XQL;
 use XML::XQL::DOM;
 $parser = new XML::DOM::Parser;
 $doc = $parser-&gt;parsefile ("file.xml");
 # Return all elements with tagName='title' under the root element 'book'
 $query = new XML::XQL::Query (Expr =&gt; "book/title");
 @result = $query-&gt;solve ($doc);
 # Or (to save some typing)
 @result = XML::XQL::solve ("book/title", $doc);</code></pre><h2>DESCRIPTION</h2>
<p>To perform XQL queries on an XML::DOM document (or, in the future, on other XML storage structures), you first have to create an XML::XQL::Query object and pass it a valid XQL query expression. You can then perform queries on one or more documents by calling the <b>solve()</b> method.</p> <h2>XML::XQL::Query constructor</h2>
<p>Usage, e.g:</p>

<pre> $query = new XML::XQL::Query(
        Expr =&gt; &quot;book/author&quot;,
        Func =&gt; [ myfunc =&gt; \&amp;my_func,          # define 2 functions
                  myfunc2 =&gt; \&amp;my_func2 ],
        FuncArgCount =&gt; [ myfunc2 =&gt; [2, -1] ], # myfunc2 has 2 or more args
        AllowedOutSideSubquery =&gt; [ myfunc =&gt; 1 ],
        ConstFunc =&gt; [ myfunc2 =&gt; 1],
        CompareOper =&gt; [ mycmp =&gt; \&amp;mycmp ],    # define comparison operator
        q =&gt; &quot;str&quot;);                            # use str// as string delim
</pre>
<dl> 
<dt>Expr =&gt; STRING</dt> 
<dd>The query expression to be evaluated.</dd> 
<dt>NodeQuery =&gt; BOOLEAN</dt> 
<dd>If set to 1, the query is a <i>Node Query</i> as opposed to a <i>Full Query</i> (which is the default.) A node query is a query that is only capable of returning Nodes. A full query is capable of returning Node values and non-Node values. Non-Node values include XML Primitives, element type names, namespace URI's, concatenated text nodes, and node type names. The distinction is significant because node queries may appear as XSL match and select patterns, while full queries have use in other applications. The difference between the two forms of queries is trivial and exists only as constraints on the syntax of node queries. Node queries may contain nested full queries.</dd> 
<dt>Func =&gt; [ FUNCNAME =&gt; FUNCREF, ...]</dt> 
<dd>Defines one or more functions. FUNCNAME is the name as used in the query expression. FUNCREF can be either a function reference like \&amp;my_func or an anonymous sub. See also: defineFunction</dd> 
<dt>Method =&gt; [ FUNCNAME =&gt; FUNCREF, ...]</dt> 
<dd>Defines one or more methods. FUNCNAME is the name as used in the query expression. FUNCREF can be either a function reference like \&amp;my_func or an anonymous sub. See also: defineMethod</dd> 
<dt>FuncArgCount =&gt; [ FUNCNAME =&gt; ARGCOUNT, ...]</dt> 
<dd>Defines the number of arguments for one or more functions or methods. FUNCNAME is the name as used in the query expression. See also: defineFunction and defineMethod</dd> 
<dt>AllowedOutsideSubquery =&gt; [ FUNCNAME =&gt; BOOLEAN, ...]</dt> 
<dd>Defines whether the specified function or method is allowed outside subqueries. FUNCNAME is the name as used in the query expression. See also: defineFunction and defineMethod</dd> 
<dt>ConstFunc =&gt; [ FUNCNAME =&gt; BOOLEAN, ...]</dt> 
<dd>Defines whether the function (not method!) is a &quot;constant&quot; function. FUNCNAME is the name as used in the query expression. See &quot;Constant Function Invocations&quot; for a definition of &quot;constant&quot; See also: defineFunction and defineMethod</dd> 
<dt>CompareOper =&gt; [ OPERNAME =&gt; FUNCREF, ...]</dt> 
<dd>Defines the comparison operator with the specified OPERNAME, e.g. if OPERNAME is &quot;contains&quot;, you can use &quot;$contains$&quot; in the query. See also: defineComparisonOperators</dd> 
<dt>q =&gt; TOKEN</dt> 
<dd>Defines the q// token. See also: defineTokenQ</dd> 
<dt>qq =&gt; TOKEN</dt> 
<dd>Defines the qq// token. See also: defineTokenQQ</dd> 
<dt>Error =&gt; FUNCREF</dt> 
<dd>Defines the function that is called when errors occur during parsing the query expression. The default function prints an error message to STDERR.</dd> 
<dt>Debug =&gt; FLAGS</dt> 
<dd>Sets the debug level for the Yapp parser that parses the query expression. Default value is 0 (don't print anything). The maximum value is 0x17, which prints a lot of stuff. See the Parse::Yapp manpage for the meaning of the individual bits.</dd> 
<dt>Reserved hash keys</dt> 
<dd>Users may add their own (key, value) pairs to the Query constructor. Beware that the key 'Tree' is used internally.</dd>
</dl> <h2>XML::XQL::Query methods</h2>
<dl> 
<dt>solve (INPUT_LIST...)</dt> 
<dd>Note that solve takes a list of nodes which are assumed to be in document order and must belong to the same document. E.g:  <pre> $query = new XML::XQL::Query (Expr =&gt; &quot;doc//book&quot;);
 @result = $query-&gt;solve ($doc);
 @result2 = $query-&gt;solve ($node1, $node2, $node3);
    </pre> </dd>
</dl>
<p>The following functions are also available at the query level, i.e. when called on a Query object they only affect this Query and no others:</p>

<pre> defineFunction, defineMethod, defineComparisonOperators, 
 defineTokenQ, defineTokenQQ
</pre>
<p>See Global functions for details. Another way to define these features for a particular Query is by passing the appropriate values to the XML::XQL::Query constructor.</p> <h2>SEE ALSO</h2>
<p>XML::XQL for general information about the XML::XQL module</p>
<p>XML::XQL::Tutorial which describes the XQL syntax</p>
