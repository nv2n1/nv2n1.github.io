---
title: "KinoSearch1::QueryParser::QueryParser(3)"
name: "kinosearch1-queryparser-queryparser"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-queryparser-queryparser/"
description: "KinoSearch1::QueryParser::QueryParser – transform a string into a Query object"
---

<p>KinoSearch1::QueryParser::QueryParser – transform a string into a Query object</p> <h2>SYNOPSIS</h2>
<pre><code>    my $query_parser = KinoSearch1::QueryParser::QueryParser-&gt;new(
        analyzer =&gt; $analyzer,
        fields   =&gt; [ 'bodytext' ],
    );
    my $query = $query_parser-&gt;parse( $query_string );
    my $hits  = $searcher-&gt;search( query =&gt; $query );</code></pre><h2>DESCRIPTION</h2>
<p>The QueryParser accepts search strings as input and produces Query objects, suitable for feeding into KinoSearch1::Searcher.</p> <h3>Syntax</h3>
<p>The following constructs are recognized by QueryParser.</p>
<ul> <li>Boolean operators 'AND', 'OR', and 'AND NOT'.</li> <li>Prepented +plus and -minus, indicating that the labeled entity should be either required or forbidden -- be it a single word, a phrase, or a parenthetical group.</li> <li>Logical groups, delimited by parentheses.</li> <li>Phrases, delimited by double quotes.</li> <li>Field-specific terms, in the form of &quot;fieldname:termtext&quot;. (The field specified by fieldname will be used instead of the QueryParser's default fields). <p>A field can also be given to a logical group, in which case it is the same as if the field had been prepended onto every term in the group. For example: &quot;foo:(bar baz)&quot; is the same as &quot;foo:bar foo:baz&quot;.</p> </li>
</ul> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $query_parser = KinoSearch1::QueryParser::QueryParser-&gt;new(
        analyzer       =&gt; $analyzer,       # required
        fields         =&gt; [ 'bodytext' ],  # required
        default_boolop =&gt; 'AND',           # default: 'OR'
    );
</pre>
<p>Constructor. Takes hash-style parameters:</p>
<ul> <li><b>analyzer</b> - An object which subclasses KinoSearch1::Analysis::Analyzer. This <b>must</b> be identical to the Analyzer used at index-time, or the results won't match up.</li> <li><b>fields</b> - the names of the fields which will be searched against. Must be supplied as an arrayref.</li> <li><b>default_field</b> - deprecated. Use &quot;fields&quot; instead.</li> <li><b>default_boolop</b> - two possible values: 'AND' and 'OR'. The default is 'OR', which means: return documents which match any of the query terms. If you want only documents which match all of the query terms, set this to 'AND'.</li>
</ul> <h3>parse</h3>
<pre>    my $query = $query_parser-&gt;parse( $query_string );
</pre>
<p>Turn a query string into a Query object. Depending on the contents of the query string, the returned object could be any one of several subclasses of KinoSearch1::Search::Query.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
