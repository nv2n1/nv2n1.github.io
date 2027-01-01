---
title: "Bio::Root::HTTPget(3)"
name: "bio-root-httpget"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-root-httpget/"
description: "Bio::Root::HTTPget – module for fallback HTTP get operations when LWP:: is unavailable"
---

<p>Bio::Root::HTTPget – module for fallback HTTP get operations when LWP:: is unavailable</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Root::HTTPget;
 my $web = Bio::Root::HTTPget-&gt;new();
 my $response = $web-&gt;get('http://localhost');
 $response    = $web-&gt;get('http://localhost/images');
 $response    = eval { $web-&gt;get('http://fred:secret@localhost/ladies_only/')
                     } or warn $@;
 $response    = eval { $web-&gt;get('http://jeff:secret@localhost/ladies_only/')
                     } or warn $@;
 $response    = $web-&gt;get('http://localhost/images/navauthors.gif');
 $response    = $web-&gt;get(-url=&gt;'http://www.google.com',
                                    -proxy=&gt;'http://www.modperl.com');</code></pre><h2>DESCRIPTION</h2>
<p>This is basically an last-chance module for doing network HTTP get requests in situations where more advanced external CPAN modules such as LWP:: are not installed.</p>
<p>The particular reason this module was developed was so that the Open Bio Database Access code can fallback to fetching the default registry files from http://open-bio.org/registry/ without having to depend on external dependencies like Bundle::LWP for network HTTP access.</p>
<p>The core of this module was written by Lincoln Stein. It can handle proxies and HTTP-based proxy authentication.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p># Please direct questions and support issues to <i>bioperl-l@bioperl.org</i></p>

<pre> Cared for by Chris Dagdigian &lt;dag@sonsorol.org&gt;
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get</h3>
<pre> Title   : get
 Usage   : my $resp = get(-url =&gt; $url);
 Function: 
 Returns : string
 Args    : -url     =&gt; URL to HTTPGet
           -proxy   =&gt; proxy to use
           -user    =&gt; username for proxy or authentication
           -pass    =&gt; password for proxy or authentication
           -timeout =&gt; timeout
</pre> <h3>getFH</h3>
<pre> Title   : getFH
 Usage   : 
 Function:
 Example :
 Returns : string
 Args    :
</pre> <h3>_http_parse_url</h3>
<pre> Title   :
 Usage   : 
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_http_connect</h3>
<pre> Title   :
 Usage   : 
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_encode_base64</h3>
<pre> Title   :
 Usage   : 
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>proxy</h3>
<pre> Title   : proxy
 Usage   : $httpproxy = $db-&gt;proxy('http')  or 
           $db-&gt;proxy(['http','ftp'], 'http://myproxy' )
 Function: Get/Set a proxy for use of proxy. Defaults to environment variable
           http_proxy if present.
 Returns : a string indicating the proxy
 Args    : $protocol : string for the protocol to set/get
           $proxyurl : url of the proxy to use for the specified protocol
           $username : username (if proxy requires authentication)
           $password : password (if proxy requires authentication)
</pre> <h3>clear_proxy</h3>
<pre> Title   : clear_proxy
 Usage   : my $old_prozy = $db-&gt;clear_proxy('http')
 Function: Unsets (clears) the proxy for the protocol indicated 
 Returns : a string indicating the old proxy value
 Args    : $protocol : string for the protocol to clear
</pre> <h3>authentication</h3>
<pre> Title   : authentication
 Usage   : $db-&gt;authentication($user,$pass)
 Function: Get/Set authentication credentials
 Returns : Array of user/pass 
 Args    : Array or user/pass
</pre>
