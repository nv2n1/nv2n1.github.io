---
title: "Bio::DB::WebDBSeqI(3)"
name: "bio-db-webdbseqi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-webdbseqi/"
description: "Bio::DB::WebDBSeqI – Object Interface to generalize Web Databases for retrieving sequences"
---

<p>Bio::DB::WebDBSeqI – Object Interface to generalize Web Databases for retrieving sequences</p> <h2>SYNOPSIS</h2>
<pre><code>   # get a WebDBSeqI object somehow
   # assuming it is a nucleotide db
   my $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')</code></pre><h2>DESCRIPTION</h2>
<p>Provides core set of functionality for connecting to a web based database for retrieving sequences.</p>
<p>Users wishing to add another Web Based Sequence Dabatase will need to extend this class (see Bio::DB::SwissProt or Bio::DB::NCBIHelper for examples) and implement the get_request method which returns a HTTP::Request for the specified uids (accessions, ids, etc depending on what query types the database accepts).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web.</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email &lt; jason@bioperl.org &gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object
 Args    : accession number (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre> <h3>get_Seq_by_gi</h3>
<pre> Title   : get_Seq_by_gi
 Usage   : $seq = $db-&gt;get_Seq_by_gi('405830');
 Function: Gets a Bio::Seq object by gi number
 Returns : A Bio::Seq object
 Args    : gi number (as a string)
 Throws  : &quot;gi does not exist&quot; exception
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: returns a HTTP::Request object
 Returns :
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $stream = $db-&gt;get_Stream_by_id( [$uid1, $uid2] );
  Function: Gets a series of Seq objects by unique identifiers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of unique identifiers for
                   the desired sequence entries
</pre> <h3>get_Stream_by_acc</h3>
<pre>  Title   : get_Stream_by_acc
  Usage   : $seq = $db-&gt;get_Stream_by_acc([$acc1, $acc2]);
  Function: Gets a series of Seq objects by accession numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of accession numbers for
                   the desired sequence entries
  Note    : For GenBank, this just calls the same code for get_Stream_by_id()
</pre> <h3>get_Stream_by_gi</h3>
<pre>  Title   : get_Stream_by_gi
  Usage   : $seq = $db-&gt;get_Stream_by_gi([$gi1, $gi2]);
  Function: Gets a series of Seq objects by gi numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of gi numbers for
                   the desired sequence entries
  Note    : For GenBank, this just calls the same code for get_Stream_by_id()
</pre> <h3>get_Stream_by_version</h3>
<pre>  Title   : get_Stream_by_version
  Usage   : $seq = $db-&gt;get_Stream_by_version([$version1, $version2]);
  Function: Gets a series of Seq objects by accession.versions
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of accession.version strings for
                   the desired sequence entries
  Note    : For GenBank, this is implemented in NCBIHelper
</pre> <h3>get_Stream_by_query</h3>
<pre>  Title   : get_Stream_by_query
  Usage   : $stream = $db-&gt;get_Stream_by_query($query);
  Function: Gets a series of Seq objects by way of a query string or oject
  Returns : a Bio::SeqIO stream object
  Args    : $query :   A string that uses the appropriate query language
            for the database or a Bio::DB::QueryI object.  It is suggested
            that you create the Bio::DB::Query object first and interrogate
            it for the entry count before you fetch a potentially large stream.
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : my $format = $self-&gt;default_format
 Function: Returns default sequence format for this module
 Returns : string
 Args    : none
</pre> <h3>request_format</h3>
<pre> Title   : request_format
 Usage   : my ($req_format, $ioformat) = $self-&gt;request_format;
           $self-&gt;request_format(&quot;genbank&quot;);
           $self-&gt;request_format(&quot;fasta&quot;);
 Function: Get/Set sequence format retrieval. The get-form will normally not
           be used outside of this and derived modules.
 Returns : Array of two strings, the first representing the format for
           retrieval, and the second specifying the corresponding SeqIO format.
 Args    : $format = sequence format
</pre> <h3>get_seq_stream</h3>
<pre> Title   : get_seq_stream
 Usage   : my $seqio = $self-&gt;get_seq_stream(%qualifiers)
 Function: builds a url and queries a web db
 Returns : a Bio::SeqIO stream capable of producing sequence
 Args    : %qualifiers = a hash qualifiers that the implementing class
           will process to make a url suitable for web querying
</pre> <h3>url_base_address</h3>
<pre> Title   : url_base_address
 Usage   : my $address = $self-&gt;url_base_address or
           $self-&gt;url_base_address($address)
 Function: Get/Set the base URL for the Web Database
 Returns : Base URL for the Web Database
 Args    : $address - URL for the WebDatabase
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
</pre> <h3>retrieval_type</h3>
<pre> Title   : retrieval_type
 Usage   : $self-&gt;retrieval_type($type);
           my $type = $self-&gt;retrieval_type
 Function: Get/Set a proxy for retrieval_type (pipeline, io_string or tempfile)
 Returns : string representing retrieval type
 Args    : $value - the value to store
</pre>
<p>This setting affects how the data stream from the remote web server is processed and passed to the Bio::SeqIO layer. Three types of retrieval types are currently allowed:</p>

<pre>   pipeline  Perform a fork in an attempt to begin streaming
             while the data is still downloading from the remote
             server.  Disk, memory and speed efficient, but will
             not work on Windows or MacOS 9 platforms.
   io_string Store downloaded database entry(s) in memory.  Can be
             problematic for batch downloads because entire set
             of entries must fit in memory.  Alll entries must be
             downloaded before processing can begin.
   tempfile  Store downloaded database entry(s) in a temporary file.
             All entries must be downloaded before processing can
             begin.
</pre>
<p>The default is pipeline, with automatic fallback to io_string if pipelining is not available.</p> <h3>url_params</h3>
<pre> Title   : url_params
 Usage   : my $params = $self-&gt;url_params or
           $self-&gt;url_params($params)
 Function: Get/Set the URL parameters for the Web Database
 Returns : url parameters for Web Database
 Args    : $params - parameters to be appended to the URL for the WebDatabase
</pre> <h3>ua</h3>
<pre> Title   : ua
 Usage   : my $ua = $self-&gt;ua or
           $self-&gt;ua($ua)
 Function: Get/Set a LWP::UserAgent for use
 Returns : reference to LWP::UserAgent Object
 Args    : $ua - must be a LWP::UserAgent
</pre> <h3>postprocess_data</h3>
<pre> Title   : postprocess_data
 Usage   : $self-&gt;postprocess_data ( 'type' =&gt; 'string',
                                     'location' =&gt; \$datastr);
 Function: process downloaded data before loading into a Bio::SeqIO
 Returns : void
 Args    : hash with two keys - 'type' can be 'string' or 'file'
                              - 'location' either file location or string
                                           reference containing data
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
<p>NOTE: This method keeps track of the last time it was called and only imposes a sleep if it was called more recently than the <b>delay_policy()</b> allows.</p> <h3>mod_perl_api</h3>
<pre> Title   : mod_perl_api
 Usage   : $version = self-&gt;mod_perl_api
 Function: Returns API version of mod_perl being used based on set env. variables
 Returns : mod_perl API version; if mod_perl isn't loaded, returns 0
 Args    : none
</pre>
