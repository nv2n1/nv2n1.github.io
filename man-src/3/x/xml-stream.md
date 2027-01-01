---
title: "XML::Stream(3)"
name: "xml-stream"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-stream/"
description: "XML::Stream – Creates an XML Stream connection and parses return data"
---

<p>XML::Stream – Creates an XML Stream connection and parses return data</p> <h2>SYNOPSIS</h2>
<pre><code>XML::Stream is an attempt at solidifying the use of XML via streaming.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the user with methods to connect to a remote server, send a stream of XML to the server, and receive/parse an XML stream from the server. It is primarily based work for the Etherx XML router developed by the Jabber Development Team. For more information about this project visit http://xmpp.org/protocols/streams/.</p>
<p>XML::Stream gives the user the ability to define a central callback that will be used to handle the tags received from the server. These tags are passed in the format defined at instantiation time. the closing tag of an object is seen, the tree is finished and passed to the call back function. What the user does with it from there is up to them.</p>
<p>For a detailed description of how this module works, and about the data structure that it returns, please view the source of Stream.pm and look at the detailed description at the end of the file.</p>
<p>NOTE: The parser that XML::Stream::Parser provides, as are most Perl parsers, is synchronous. If you are in the middle of parsing a packet and call a user defined callback, the Parser is blocked until your callback finishes. This means you cannot be operating on a packet, send out another packet and wait for a response to that packet. It will never get to you. Threading might solve this, but as we all know threading in Perl is not quite up to par yet. This issue will be revisted in the future.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  new(
      debug      =&gt; string,
      debugfh    =&gt; FileHandle,
      debuglevel =&gt; 0|1|N,
      debugtime  =&gt; 0|1,
      style      =&gt; string)
</pre>
<p>Creates the XML::Stream object. <b>debug</b> should be set to the path for the debug log to be written. If set to &quot;stdout&quot; then the debug will go there. Also, you can specify a filehandle that already exists by using <b>debugfh</b>.</p>
<p><b>debuglevel</b> determines the amount of debug to generate. 0 is the least, 1 is a little more, N is the limit you want.</p>
<p><b>debugtime</b> determines wether a timestamp should be preappended to the entry. <b>style</b> defines the way the data structure is returned. The two available styles are:</p>

<pre>  tree - L&lt;XML::Parser&gt; Tree format
  node - L&lt;XML::Stream::Node&gt; format
</pre>
<p>For more information see the respective man pages.</p> <h3>Listen</h3>
<p>Starts the stream by listening on a port for someone to connect, and send the opening stream tag, and then sending a response based on if the received header was correct for this stream. Server name, port, and namespace are required otherwise we don't know where to listen and what namespace to accept.</p> <h3>ConnectionAccept</h3>
<p>Accept an incoming connection.</p> <h3>Respond</h3>
<p>If this is a listening socket then we need to respond to the opening &lt;stream:stream/&gt;.</p> <h3>Connect</h3>
<p>Starts the stream by connecting to the server, sending the opening stream tag, and then waiting for a response and verifying that it is correct for this stream. Server name, port, and namespace are required otherwise we don't know where to send the stream to...</p>

<pre>  Connect(hostname=&gt;string,       
          port=&gt;integer, 
          to=&gt;string,             
          from=&gt;string,           
          myhostname=&gt;string,     
          namespace=&gt;string,      
          namespaces=&gt;array,      
          connectiontype=&gt;string, 
          ssl=&gt;0|1,
          ssl_verify =&gt;0x00|0x01|0x02|0x04,
          ssl_ca_path=&gt;string,
          srv=&gt;string)
</pre>
<p>Opens a tcp connection to the specified server and sends the proper opening XML Stream tag. &quot;hostname&quot;, &quot;port&quot;, and &quot;namespace&quot; are required. namespaces allows you to use XML::Stream::Namespace objects.</p>
<p>&quot;to&quot; is needed if you want the stream to attribute to be something other than the hostname you are connecting to.</p>
<p>&quot;from&quot; is needed if you want the stream from attribute to be something other than the hostname you are connecting from.</p>
<p>&quot;myhostname&quot; should not be needed but if the module cannot determine your hostname properly (check the debug log), set this to the correct value, or if you want the other side of the stream to think that you are someone else. The type determines the kind of connection that is made:</p>

<pre>  &quot;tcpip&quot;    - TCP/IP (default)
  &quot;stdinout&quot; - STDIN/STDOUT
  &quot;http&quot;     - HTTP
</pre>
<p>HTTP recognizes proxies if the ENV variables http_proxy or https_proxy are set.</p>
<p>&quot;ssl&quot; specifies whether an SSL socket should be used for encrypted co- mmunications.</p>
<p>&quot;ssl_verify&quot; determines whether peer certificate verification takes place. See the documentation for the SSL_verify_mode parameter to IO::Socket::SSL-<b>new()</b>|IO::Socket::SSL&gt;. The default value is 0x01 causing the server certificate to be verified, and requiring that ssl_ca_path be set.</p>
<p>&quot;ssl_ca_path&quot; should be set to the path to either a directory containing hashed CA certificates, or a single file containing acceptable CA certifictes concatenated together. This parameter is required if ssl_verify is set to anything other than 0x00 (no verification).</p>
<p>If srv is specified AND Net::DNS is installed and can be loaded, then an SRV query is sent to srv.hostname and the results processed to replace the hostname and port. If the lookup fails, or Net::DNS cannot be loaded, then hostname and port are left alone as the defaults.</p>
<p>This function returns the same hash from <b>GetRoot()</b> below. Make sure you get the SID (Session ID) since you have to use it to call most other functions in here.</p> <h3>OpenStream</h3>
<p>Send the opening stream and save the root element info.</p> <h3>OpenFile</h3>
<p>Starts the stream by opening a file and setting it up so that Process reads from the filehandle to get the incoming stream.</p>

<pre> OpenFile(string)
</pre>
<p>Opens a filehandle to the argument specified, and pretends that it is a stream. It will ignore the outer tag, and not check if it was a &lt;stream:stream/&gt;. This is useful for writing a program that has to parse any XML file that is basically made up of small packets (like RDF).</p> <h3>Disconnect</h3>
<p>Sends the closing XML tag and shuts down the socket.</p>

<pre>  Disconnect(sid)
</pre>
<p>Sends the proper closing XML tag and closes the specified socket down.</p> <h3>InitConnection</h3>
<p>Initialize the connection data structure</p> <h3>ParseStream</h3>
<p>Takes the incoming stream and makes sure that only full XML tags gets passed to the parser. If a full tag has not read yet, then the Stream saves the incomplete part and sends the rest to the parser.</p> <h3>Process</h3>
<p>Checks for data on the socket and returns a status code depending on if there was data or not. If a timeout is not defined in the call then the timeout defined in <b>Connect()</b> is used. If a timeout of 0 is used then the call blocks until it gets some data, otherwise it returns after the timeout period.</p>

<pre>  Process(integer)
</pre>
<p>Waits for data to be available on the socket. If a timeout is specified then the Process function waits that period of time before returning nothing. If a timeout period is not specified then the function blocks until data is received. The function returns a hash with session ids as the key, and status values or data as the hash values.</p> <h3>Read</h3>
<p>Takes the data from the server and returns a string</p> <h3>Send</h3>
<p>Takes the data string and sends it to the server</p>

<pre>  Send(sid, string);
</pre>
<p>Sends the string over the specified connection as is. This does no checking if valid XML was sent or not. Best behavior when sending information.</p> <h3>ProcessStreamFeatures</h3>
<p>Process the &lt;stream:featutres/&gt; block.</p> <h3>GetStreamFeature</h3>
<p>Return the value of the stream feature (if any).</p> <h3>ReceivedStreamFeatures</h3>
<p>Have we received the stream:features yet?</p> <h3>ProcessTLSPacket</h3>
<p>Process a TLS based packet.</p> <h3>StartTLS</h3>
<p>Client function to have the socket start TLS.</p> <h3>TLSStartTLS</h3>
<p>Send a &lt;starttls/&gt; in the TLS namespace.</p> <h3>TLSClientProceed</h3>
<p>Handle a &lt;proceed/&gt; packet.</p> <h3>TLSClientSecure</h3>
<p>Return 1 if the socket is secure, 0 otherwise.</p> <h3>TLSClientDone</h3>
<p>Return 1 if the TLS process is done</p> <h3>TLSClientError</h3>
<p>return the TLS error if any</p> <h3>TLSClientFailure</h3>
<p>Handle a &lt;failure/&gt;</p> <h3>TLSFailure</h3>
<p>Send a &lt;failure/&gt; in the TLS namespace</p> <h3>ProcessSASLPacket</h3>
<p>Process a SASL based packet.</p> <h3>SASLAnswerChallenge</h3>
<p>When we get a &lt;challenge/&gt; we need to do the grunt work to return a &lt;response/&gt;.</p> <h3>SASLAuth</h3>
<p>Send an &lt;auth/&gt; in the SASL namespace</p> <h3>SASLChallenge</h3>
<p>Send a &lt;challenge/&gt; in the SASL namespace</p> <h3>SASLClient</h3>
<p>This is a helper function to perform all of the required steps for doing SASL with the server.</p> <h3>SASLClientAuthed</h3>
<p>Return 1 if we authed via SASL, 0 otherwise</p> <h3>SASLClientDone</h3>
<p>Return 1 if the SASL process is finished</p> <h3>SASLClientError</h3>
<p>Return the error if any</p> <h3>SASLClientFailure</h3>
<p>Handle a received &lt;failure/&gt;</p> <h3>SASLClientSuccess</h3>
<p>handle a received &lt;success/&gt;</p> <h3>SASLFailure</h3>
<p>Send a &lt;failure/&gt; tag in the SASL namespace</p> <h3>SASLResponse</h3>
<p>Send a &lt;response/&gt; tag in the SASL namespace</p> <h3>GetErrorCode</h3>
<p>if you are returned an undef, you can call this function and hopefully learn more information about the problem.</p>

<pre>  GetErrorCode(sid)
</pre>
<p>returns a string for the specified session that will hopefully contain some useful information about why Process or Connect returned an undef to you.</p> <h3>StreamError</h3>
<p>Given a type and text, generate a &lt;stream:error/&gt; packet to send back to the other side.</p> <h3>SetXMLData</h3>
<p>Takes a host of arguments and sets a portion of the specified data strucure with that data. The function works in two modes &quot;single&quot; or &quot;multiple&quot;. &quot;single&quot; denotes that the function should locate the current tag that matches this data and overwrite it's contents with data passed in. &quot;multiple&quot; denotes that a new tag should be created even if others exist.</p>
<p>type - single or multiple XMLTree - pointer to XML::Stream data object (tree or node) tag - name of tag to create/modify (if blank assumes <br/> working with top level tag) data - CDATA to set for tag attribs - attributes to ADD to tag</p> <h3>GetXMLData</h3>
<p>Takes a host of arguments and returns various data structures that match them.</p>
<p>type &quot;existence&quot; - returns 1 or 0 if the tag exists in the top level.</p>
<p>&quot;value&quot; - returns either the CDATA of the tag, or the value of the attribute depending on which is sought. This ignores any mark ups to the data and just returns the raw CDATA.</p>
<p>&quot;value array&quot; returns an array of strings representing all of the CDATA in the specified tag. This ignores any mark ups to the data and just returns the raw CDATA.</p>
<p>&quot;tree&quot; - returns a data structure that represents the XML with the specified tag as the root tag. Depends on the format that you are working with.</p>
<p>&quot;tree array&quot; returns an array of data structures each with the specified tag as the root tag.</p>
<p>&quot;child array&quot; - returns a list of all children nodes <br/> not including CDATA nodes.</p>
<p>&quot;attribs&quot; - returns a hash with the attributes, and <br/> their values, for the things that match <br/> the parameters</p>
<p>&quot;count&quot; - returns the number of things that match <br/> the arguments</p>
<p>&quot;tag&quot; - returns the root tag of this tree</p>
<p>XMLTree - pointer to XML::Stream data structure</p>
<p>&quot;tag&quot; - tag to pull data from. If blank then the top level <br/> tag is accessed. &quot;attrib&quot; - attribute value to retrieve. Ignored for types <br/> &quot;value array&quot;, &quot;tree&quot;, &quot;tree array&quot;. If paired <br/> with value can be used to filter tags based on <br/> attributes and values. &quot;value&quot; - only valid if an attribute is supplied. Used to <br/> filter for tags that only contain this attribute. <br/> Useful to search through multiple tags that all <br/> reference different name spaces.</p> <h3>XPath</h3>
<p>Run an xpath query on a node and return back the result.</p>
<p>XPath(node,path) returns an array of results that match the xpath. node can be any of the three types (Tree, Node).</p> <h3>XPathCheck</h3>
<p>Run an xpath query on a node and return 1 or 0 if the path is valid.</p> <h3>XML2Config</h3>
<p>Takes an XML data tree and turns it into a hash of hashes. This only works for certain kinds of XML trees like this:</p>

<pre>                &lt;foo&gt;
                  &lt;bar&gt;1&lt;/bar&gt;
                  &lt;x&gt;
                    &lt;y&gt;foo&lt;/y&gt;
                  &lt;/x&gt;
                  &lt;z&gt;5&lt;/z&gt;
                  &lt;z&gt;6&lt;/z&gt;
                &lt;/foo&gt;
</pre>
<p>The resulting hash would be:</p>

<pre>                $hash{bar} = 1;
                $hash{x}-&gt;{y} = &quot;foo&quot;;
                $hash{z}-&gt;[0] = 5;
                $hash{z}-&gt;[1] = 6;
</pre>
<p>Good for config files.</p> <h3>Config2XML</h3>
<p>Takes a hash and produces an XML string from it. If the hash looks like this:</p>

<pre>                $hash{bar} = 1;
                $hash{x}-&gt;{y} = &quot;foo&quot;;
                $hash{z}-&gt;[0] = 5;
                $hash{z}-&gt;[1] = 6;
</pre>
<p>The resulting xml would be:</p>

<pre>                &lt;foo&gt;
                  &lt;bar&gt;1&lt;/bar&gt;
                  &lt;x&gt;
                    &lt;y&gt;foo&lt;/y&gt;
                  &lt;/x&gt;
                  &lt;z&gt;5&lt;/z&gt;
                  &lt;z&gt;6&lt;/z&gt;
                &lt;/foo&gt;
</pre>
<p>Good for config files.</p> <h3>EscapeXML</h3>
<p>Simple function to make sure that no bad characters make it into in the XML string that might cause the string to be misinterpreted.</p> <h3>UnescapeXML</h3>
<p>Simple function to take an escaped string and return it to normal.</p> <h3>BuildXML</h3>
<p>Takes one of the data formats that XML::Stream supports and call the proper BuildXML_xxx function on it.</p> <h3>ConstXMLNS</h3>
<p>Return the namespace from the constant string.</p> <h3>GetRoot</h3>
<p>Returns the hash of attributes for the root &lt;stream:stream/&gt; tag so that any attributes returned can be accessed. from and any xmlns:foobar might be important.</p>

<pre>  GetRoot(sid)
</pre>
<p>Returns the attributes that the stream:stream tag sent by the other end listed in a hash for the specified session.</p> <h3>GetSock</h3>
<p>returns the Socket so that an outside function can access it if desired.</p>

<pre>  GetSock(sid)
</pre>
<p>Returns a pointer to the IO::Socket object for the specified session.</p> <h3>NewSID</h3>
<p>Returns a session ID to send to an incoming stream in the return header. By default it just increments a counter and returns that, or you can define a function and set it using the SetCallBacks function.</p> <h3>SetCallBacks</h3>
<p>Takes a hash with top level tags to look for as the keys and pointers to functions as the values.</p>

<pre>  SetCallBacks(node=&gt;function, update=&gt;function);
</pre>
<p>Sets the callback that should be called in various situations.</p>
<p>&quot;node&quot; is used to handle the data structures that are built for each top level tag. &quot;update&quot; is used for when Process is blocking waiting for data, but you want your original code to be updated.</p> <h2>VARIABLES</h2>
<pre>  $NONBLOCKING
</pre>
<p>Tells the Parser to enter into a nonblocking state. This might cause some funky behavior since you can get nested callbacks while things are waiting. 1=on, 0=off(default).</p> <h2>EXAMPLES</h2>
<p>simple example</p>

<pre>  use XML::Stream qw( Tree );
  $stream = XML::Stream-&gt;new;
  my $status = $stream-&gt;Connect(hostname =&gt; &quot;jabber.org&quot;,
                                port =&gt; 5222,
                                namespace =&gt; &quot;jabber:client&quot;);
  if (!defined($status)) {
    print &quot;ERROR: Could not connect to server\n&quot;;
    print &quot;       (&quot;,$stream-&gt;GetErrorCode(),&quot;)\n&quot;;
    exit(0);
  }
  while($node = $stream-&gt;Process()) {
    # do something with $node
  }
  $stream-&gt;Disconnect();
</pre>
<p>Example using a handler</p>

<pre>  use XML::Stream qw( Tree );
  $stream = XML::Stream-&gt;new;
  $stream-&gt;SetCallBacks(node=&gt;\&amp;noder);
  $stream-&gt;Connect(hostname =&gt; &quot;jabber.org&quot;,
                   port =&gt; 5222,
                   namespace =&gt; &quot;jabber:client&quot;,
                   timeout =&gt; undef) || die $!;
  # Blocks here forever, noder is called for incoming
  # packets when they arrive.
  while(defined($stream-&gt;Process())) { }
  print &quot;ERROR: Stream died (&quot;,$stream-&gt;GetErrorCode(),&quot;)\n&quot;;
  sub noder
  {
    my $sid = shift;
    my $node = shift;
    # do something with $node
  }
</pre> <h2>AUTHOR</h2>
<p>Tweaked, tuned, and brightness changes by Ryan Eatmon, reatmon@ti.com in May of 2000. Colorized, and Dolby Surround sound added by Thomas Charron, tcharron@jabber.org By Jeremie in October of 1999 for http://etherx.jabber.org/streams/</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2004 Jabber Software Foundation http://jabber.org/</p>
<p>This module licensed under the LGPL, version 2.1.</p>
