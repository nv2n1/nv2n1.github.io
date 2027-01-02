---
title: "RDF::Query::Util(3)"
name: "rdf-query-util"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-util/"
description: "RDF::Query::Util – Miscellaneous utility functions to support work with RDF::Query."
---

<p>RDF::Query::Util – Miscellaneous utility functions to support work with RDF::Query.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Util version 2.919.</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Query::Util;
 my $query = &amp;RDF::Query::Util::cli_make_query;
 my $model = &amp;RDF::Query::Util::cli_make_model;
 $query-&gt;execute( $model );
 ...</code></pre><h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;cli_make_query_and_model&quot;</dt> 
<dd>Returns a query object, model, and args HASHref based on the arguments in @ARGV. These arguments are parsed using &quot;cli_make_query&quot; and &quot;make_model&quot;.</dd> 
<dt>&quot;cli_make_query&quot;</dt> 
<dd>Returns a RDF::Query object based on the arguments in @ARGV. These arguments are parsed using &amp;cli_parse_args. If the -e flag is not present, the query will be loaded from a file named by the argument in @ARGV immediately following the final argument parsed by &amp;cli_parse_args.</dd> 
<dt>&quot;cli_make_model&quot;</dt> 
<dd>Calls &quot;make_model&quot; with arguments from @ARGV, returning the constructed model object. <p>&quot;cli_make_model&quot; will usually be called after cli_make_query, allowing a typical CLI invocation to look like `prog.pl [flags] [query file] [data files]`.</p> </dd> 
<dt>&quot;make_model ( @files )&quot;</dt> 
<dd>Returns a model object suitable for use in a call to &quot;$query-&gt;execute&quot;, loaded with RDF from files and/or URLs listed in @files. This model may be any of the supported models, but as currently implemented will be a RDF::Trine::Model object.</dd> 
<dt>&quot;cli_parse_args&quot;</dt> 
<dd>Parses CLI arguments from @ARGV and returns a HASH with the recognized key/values. The allowable arguments are listed below.</dd>
</dl> <h2>COMMAND LINE ARGUMENTS</h2>
<dl> 
<dt>-e <i>str</i></dt> 
<dd>Specifies the query string <i>str</i>.</dd> 
<dt>-l <i>lang</i></dt> 
<dd>Specifies the query language <i>lang</i> used. This should be one of: <b>sparql</b>, <b>sparql11</b>, or <b>rdql</b>.</dd> 
<dt>-O</dt> 
<dd>Turns on optimization.</dd> 
<dt>-o</dt> 
<dd>Turns off optimization.</dd> 
<dt>-c <i>class</i></dt> 
<dd>Specifies the perl <i>class</i> used to construct the query object. Defaults to &quot;RDF::Query&quot;.</dd> 
<dt>-f</dt> 
<dd>Implies -c <b>RDF::Query::Federate</b>.</dd> 
<dt>-F <i>loc</i></dt> 
<dd>Specifies the URL or path to a file <i>loc</i> which contains an RDF service description. The described service is used as an underlying triplestore for query answering. Implies -f.</dd> 
<dt>-E <i>url</i></dt> 
<dd>Specifies the URL of a remove SPARQL endpoint to be used as a data source. The endpoint is used as an underlying triplestore for query answering. Implies -f.</dd> 
<dt>-s <i>database-type</i></dt> 
<dd>Specifies the database type to use for the underlying data model.</dd> 
<dt>-u <i>user</i></dt> 
 
<dt>-p <i>password</i></dt> 
 
<dt>-m <i>model</i></dt> 

</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
