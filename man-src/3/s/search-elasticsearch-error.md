---
title: "Search::Elasticsearch::Error(3)"
name: "search-elasticsearch-error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-error/"
description: "Search::Elasticsearch::Error – Errors thrown by Search::Elasticsearch"
---

<p>Search::Elasticsearch::Error – Errors thrown by Search::Elasticsearch</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>Errors thrown by Search::Elasticsearch are error objects, which can include a stack trace and information to help debug problems. An error object consists of the following:</p>

<pre>    {
        type  =&gt; $type,              # eg Missing
        text  =&gt; 'Error message',
        vars  =&gt; {...},              # vars which may help to explain the error
        stack =&gt; [...],              # a stack trace
    }
</pre>
<p>The $Search::Elasticsearch::Error::DEBUG variable can be set to 1 or 2 to increase the verbosity of errors.</p>
<p>Error objects stringify to a human readable error message when used in text context (for example: &quot;print 'Oh no! '.$error&quot;). They also support the &quot;TO_JSON&quot; method to support conversion to JSON when &quot;convert_blessed&quot; in JSON is enabled.</p> <h2>ERROR CLASSES</h2>
<p>The following error classes are defined:</p>
<ul> <li>&quot;Search::Elasticsearch::Error::Param&quot; <p>A bad parameter has been passed to a method.</p> </li> <li>&quot;Search::Elasticsearch::Error::Request&quot; <p>There was some generic error performing your request in Elasticsearch. This error is triggered by HTTP status codes 400 and 500. This class has the following sub-classes:</p> </li>
</ul> <ul> <li>&quot;Search::Elasticsearch::Error::Unauthorized&quot; <p>Invalid (or no) username/password provided as &quot;userinfo&quot; for a password protected service. These errors are triggered by the 401 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::Missing&quot; <p>A resource that you requested was not found. These errors are triggered by the 404 HTTP status code.</p> </li> <li>&quot;Elastisearch::Error::Conflict&quot; <p>Your request could not be performed because of some conflict. For instance, if you try to delete a document with a particular version number, and the document has already changed, it will throw a &quot;Conflict&quot; error. If it can, it will include the &quot;current_version&quot; in the error vars. This error is triggered by the 409 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::ContentLength&quot; <p>The request body was longer than the max_content_length.</p> </li> <li>&quot;Search::Elasticsearch::Error::RequestTimeout&quot; <p>The request took longer than the specified &quot;timeout&quot;. Currently only applies to the cluster_health request.</p> </li>
</ul> 
<ul> <li>&quot;Search::Elasticsearch::Error::Timeout&quot; <p>The request timed out.</p> </li> <li>&quot;Search::Elasticsearch::Error::Cxn&quot; <p>There was an error connecting to a node in the cluster. This error indicates node failure and will be retried on another node. This error has the following sub-classes:</p> </li>
</ul> <ul> <li>&quot;Search::Elasticsearch::Error::Unavailable&quot; <p>The current node is unable to handle your request at the moment. Your request will be retried on another node. This error is triggered by the 503 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::BadGateway&quot; <p>A proxy between the client and Elasticsearch is unable to connect to Elasticsearch. This error is triggered by the 502 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::GatewayTimeout&quot; <p>A proxy between the client and Elasticsearch is unable to connect to Elasticsearch within its own timeout. This error is triggered by the 504 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::SSL&quot; <p>There was a problem validating the SSL certificate. Not all backends support this error type.</p> </li>
</ul> 
<ul> <li>&quot;Search::Elasticsearch::Error::Forbidden&quot; <p>Either the cluster was unable to process the request because it is currently blocking, eg there are not enough master nodes to form a cluster, or because the authenticated user is trying to perform an unauthorized action. This error is triggered by the 403 HTTP status code.</p> </li> <li>&quot;Search::Elasticsearch::Error::Illegal&quot; <p>You have attempted to perform an illegal operation. For instance, you attempted to use a Scroll helper in a different process after forking.</p> </li> <li>&quot;Search::Elasticsearch::Error::Serializer&quot; <p>There was an error serializing a variable or deserializing a string.</p> </li> <li>&quot;Elasticsarch::Error::Internal&quot; <p>An internal error occurred - please report this as a bug in this module.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
