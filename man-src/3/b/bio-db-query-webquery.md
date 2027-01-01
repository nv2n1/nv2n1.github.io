---
title: "Bio::DB::Query::WebQuery(3)"
name: "bio-db-query-webquery"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-query-webquery/"
description: "Bio::DB::Query::WebQuery – Helper class for web-based sequence queryies"
---

<p>Bio::DB::Query::WebQuery – Helper class for web-based sequence queryies</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do not use this class directly.  See Bio::DB::QueryI and one of
  # the implementor classes (such as Bio::DB::GenBankQuery) for
  # information.</code></pre><p>See Bio::DB::QueryI, Bio::DB::GenBankQuery</p><h2>DESCRIPTION</h2>
<p>Do not use this class directly. See Bio::DB::QueryI and one of the implementor classes (such as Bio::DB::Query::GenBank) for information.</p>
<p>Those writing subclasses must define <b>_get_params()</b> and <b>_parse_response()</b>, and possibly override <b>_request_method()</b>.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $db = Bio::DB::WebQuery-&gt;new(@args)
 Function: create new query object
 Returns : new query object
 Args    : -db       database (e.g. 'protein')
           -ids      array ref of ids (overrides query)
           -verbose  turn on verbose debugging
</pre>
<p>This method creates a new query object. Typically you will specify a -db and a -query argument. The value of -query is a database-specific string.</p>
<p>If you provide an array reference of IDs in -ids, the query will be ignored and the list of IDs will be used when the query is passed to the database.</p> <h3>ua</h3>
<pre> Title   : ua
 Usage   : my $ua = $self-&gt;ua or
           $self-&gt;ua($ua)
 Function: Get/Set a LWP::UserAgent for use
 Returns : reference to LWP::UserAgent Object
 Args    : $ua - must be a LWP::UserAgent
</pre> <h3>proxy</h3>
<pre> Title   : proxy
 Usage   : $httpproxy = $db-&gt;proxy('http')  or
           $db-&gt;proxy(['http','ftp'], 'http://myproxy' )
 Function: Get/Set a proxy for use of proxy
 Returns : a string indicating the proxy
 Args    : $protocol : an array ref of the protocol(s) to set/get
           $proxyurl : url of the proxy to use for the specified protocol
           $username : username (if proxy requires authentication)
           $password : password (if proxy requires authentication)
</pre> <h3>authentication</h3>
<pre> Title   : authentication
 Usage   : $db-&gt;authentication($user,$pass)
 Function: Get/Set authentication credentials
 Returns : Array of user/pass
 Args    : Array or user/pass
</pre> <h3>ids</h3>
<pre> Title   : ids
 Usage   : @ids = $db-&gt;ids([@ids])
 Function: get/set matching ids
 Returns : array of sequence ids
 Args    : (optional) array ref with new set of ids
</pre> <h3>query</h3>
<pre> Title   : query
 Usage   : $query = $db-&gt;query([$query])
 Function: get/set query string
 Returns : string
 Args    : (optional) new query string
</pre> <h3>delay</h3>
<pre> Title   : delay
 Usage   : $secs = $self-&gt;delay([$secs])
 Function: get/set number of seconds to delay between fetches
 Returns : number of seconds to delay
 Args    : new value
</pre>
<p>NOTE: the default is to use the value specified by <b>delay_policy()</b>. This can be overridden by calling this method, or by passing the -delay argument to <b>new()</b>.</p> <h3>delay_policy</h3>
<pre> Title   : delay_policy
 Usage   : $secs = $self-&gt;delay_policy
 Function: return number of seconds to delay between calls to remote db
 Returns : number of seconds to delay
 Args    : none
</pre>
<p>NOTE: The default delay policy is 0s. Override in subclasses to implement delays. The timer has only second resolution, so the delay will actually be +/- 1s.</p> <h3>_sleep</h3>
<pre> Title   : _sleep
 Usage   : $self-&gt;_sleep
 Function: sleep for a number of seconds indicated by the delay policy
 Returns : none
 Args    : none
</pre>
<p>NOTE: This method keeps track of the last time it was called and only imposes a sleep if it was called more recently than the <b>delay_policy()</b> allows.</p> <h3>_fetch_ids</h3>
<pre> Title   : _fetch_ids
 Usage   : @ids = $db-&gt;_fetch_ids
 Function: run query, get ids
 Returns : array of sequence ids
 Args    : none
</pre> <h3>_run_query</h3>
<pre> Title   : _run_query
 Usage   : $success = $db-&gt;_run_query
 Function: run query, parse results
 Returns : true if successful
 Args    : none
</pre> <h3>_truncated</h3>
<pre> Title   : _truncated
 Usage   : $flag = $db-&gt;_truncated([$newflag])
 Function: get/set truncation flag
 Returns : boolean
 Args    : new flag
</pre>
<p>Some databases will truncate output unless explicitly asked not to. This flag allows a &quot;two probe&quot; attempt.</p> <h3>_get_request</h3>
<pre> Title   : _get_request
 Usage   : $http_request = $db-&gt;_get_request(@params)
 Function: create an HTTP::Request with indicated parameters
 Returns : HTTP::Request object
 Args    : CGI parameter list
</pre> <h3>_parse_response</h3>
<pre> Title   : _parse_response
 Usage   : $db-&gt;_parse_response($content)
 Function: parse out response
 Returns : empty
 Args    : none
 Throws  : 'unparseable output exception'
</pre>
<p>NOTE: This method must be implemented by subclass.</p> <h3>_request_parameters</h3>
<pre> Title   : _request_parameters
 Usage   : ($method,$base,@params = $db-&gt;_request_parameters
 Function: return information needed to construct the request
 Returns : list of method, url base and key=&gt;value pairs
 Args    : none
</pre>
<p>NOTE: This method must be implemented by subclass.</p> <h3>_generate_id_string</h3>
<pre> Title   : _generate_id_string
 Usage   : $string = $db-&gt;_generate_id_string
 Function: joins IDs together in string (implementation-dependent)
 Returns : string of concatenated IDs
 Args    : array ref of ids (normally passed into the constructor)
</pre>
<p>NOTE: This method must be implemented by subclass.</p>
