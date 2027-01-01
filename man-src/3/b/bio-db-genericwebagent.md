---
title: "Bio::DB::GenericWebAgent(3)"
name: "bio-db-genericwebagent"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-genericwebagent/"
description: "Bio::DB::GenericWebAgent – helper base class for parameter-based remote server access and response retrieval."
---

<p>Bio::DB::GenericWebAgent – helper base class for parameter-based remote server access and response retrieval.</p> <h2>SYNOPSIS</h2>
<pre><code>  # DO NOT USE DIRECTLY
  See Bio::DB::EUtilities for an example implementation</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Please do <b>NOT</b> spam the web servers with multiple requests.</p>
<p>Bio::DB::GenericWebAgent is a generic wrapper around a web agent (LWP::UserAgent), an object which can retain, format, and build parameters for the user agent (Bio::ParameterBaseI), and a BioPerl class parser that processes response content received by the user agent. The Bio::ParameterBaseI object should be state-aware, e.g. know when changes occur to parameters, so that identical requests are not repeatedly sent to the server (this base class takes this into consideration).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@lists.open-bio.org               - General discussion
  http://bioperl.org/Support.html  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web.</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : Bio::DB::GenericWebAgent-&gt;new(@args);
 Function: Create new Bio::DB::GenericWebAgent instance.
 Returns :
 Args    : None specific to this base class.  Inheriting classes will
           likely set specific parameters in their constructor;
           Bio::DB::GenericWebAgent is primarily a test bed.
</pre> <h2>GenericWebAgent methods</h2> <h3>parameter_base</h3>
<pre> Title   : parameter_base
 Usage   : $dbi-&gt;parameter_base($pobj);
 Function: Get/Set Bio::ParameterBaseI.
 Returns : Bio::ParameterBaseI object
 Args    : Bio::ParameterBaseI object
</pre> <h3>ua</h3>
<pre> Title   : ua
 Usage   : $dbi-&gt;ua;
 Function: Get/Set LWP::UserAgent.
 Returns : LWP::UserAgent
 Args    : LWP::UserAgent
</pre> <h3>get_Response</h3>
<pre> Title   : get_Response
 Usage   : $agent-&gt;get_Response;
 Function: Get the HTTP::Response object by passing it an HTTP::Request (generated from
           Bio::ParameterBaseI implementation).
 Returns : HTTP::Response object or data if callback is used
 Args    : (optional)
           -cache_response - flag to cache HTTP::Response object;
                             Default is 1 (TRUE, caching ON)
           These are passed on to LWP::UserAgent::request() if stipulated
           -cb     - use a LWP::UserAgent-compliant callback
           -file   - dumps the response to a file (handy for large responses)
                     Note: can't use file and callback at the same time
           -read_size_hint - bytes of content to read in at a time to pass to callback
 Note    : Caching and parameter checking are set
</pre> <h3>get_Parser</h3>
<pre> Title   : get_Parser
 Usage   : $agent-&gt;get_Parser;
 Function: Return HTTP::Response content (file, fh, object) attached to defined parser
 Returns : None
 Args    : None
 Note    : Abstract method; defined by implementation
</pre> <h3>delay</h3>
<pre> Title   : delay
 Usage   : $secs = $self-&gt;delay($secs)
 Function: get/set number of seconds to delay between fetches
 Returns : number of seconds to delay
 Args    : new value
</pre>
<p>NOTE: the default is to use the value specified by <b>delay_policy()</b>. This can be overridden by calling this method.</p> <h3>delay_policy</h3>
<pre> Title   : delay_policy
 Usage   : $secs = $self-&gt;delay_policy
 Function: return number of seconds to delay between calls to remote db
 Returns : number of seconds to delay
 Args    : none
</pre>
<p>NOTE: The default delay policy is 3s. Override in subclasses to implement delays. The timer has only second resolution, so the delay will actually be +/- 1s.</p> <h3>_sleep</h3>
<pre> Title   : _sleep
 Usage   : $self-&gt;_sleep
 Function: sleep for a number of seconds indicated by the delay policy
 Returns : none
 Args    : none
</pre>
<p>NOTE: This method keeps track of the last time it was called and only imposes a sleep if it was called more recently than the <b>delay_policy()</b> allows.</p> <h2>LWP::UserAgent related methods</h2> <h3>proxy</h3>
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
</pre>
