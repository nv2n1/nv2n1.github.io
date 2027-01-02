---
title: "Net::Jabber::Dialback::Result(3)"
name: "net-jabber-dialback-result"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-dialback-result/"
description: "Net::Jabber::Dialback::Result – Jabber Dialback Result Module"
---

<p>Net::Jabber::Dialback::Result – Jabber Dialback Result Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Dialback::Result is a companion to the Net::Jabber::Dialback
  module.  It provides the user a simple interface to set and retrieve all
  parts of a Jabber Dialback Result.</code></pre><h2>DESCRIPTION</h2>
<pre>  To initialize the Result with a Jabber &lt;db:*/&gt; you must pass it
  the XML::Stream hash.  For example:
    my $dialback = new Net::Jabber::Dialback::Result(%hash);
  There has been a change from the old way of handling the callbacks.
  You no longer have to do the above yourself, a NJ::Dialback::Result
  object is passed to the callback function for the message.  Also,
  the first argument to the callback functions is the session ID from
  XML::Streams.  There are some cases where you might want this
  information, like if you created a Client that connects to two servers
  at once, or for writing a mini server.
    use Net::Jabber qw(Server);
    sub dialbackResult {
      my ($sid,$Result) = @_;
      .
      .
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new dialback to send to the server:
    use Net::Jabber qw(Server);
    $Result = new Net::Jabber::Dialback::Result();
  Now you can call the creation functions below to populate the tag before
  sending it.
  For more information about the array format being passed to the CallBack
  please read the Net::Jabber::Client documentation.
</pre> <h3>Retrieval functions</h3>
<pre>    $to         = $Result-&gt;GetTo();
    $from       = $Result-&gt;GetFrom();
    $type       = $Result-&gt;GetType();
    $data       = $Result-&gt;GetData();
    $str        = $Result-&gt;GetXML();
    @dialback   = $Result-&gt;GetTree();
</pre> <h3>Creation functions</h3>
<pre>    $Result-&gt;SetResult(from=&gt;&quot;jabber.org&quot;,
                       to=&gt;&quot;jabber.com&quot;,
                       data=&gt;key);
    $Result-&gt;SetTo(&quot;jabber.org&quot;);
    $Result-&gt;SetFrom(&quot;jabber.com&quot;);
    $Result-&gt;SetType(&quot;valid&quot;);
    $Result-&gt;SetData(key);
</pre> <h3>Test functions</h3>
<pre>    $test = $Result-&gt;DefinedTo();
    $test = $Result-&gt;DefinedFrom();
    $test = $Result-&gt;DefinedType();
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<pre>  GetTo() -  returns a string with server that the &lt;db:result/&gt; is being
             sent to.
  GetFrom() -  returns a string with server that the &lt;db:result/&gt; is being
               sent from.
  GetType() - returns a string with the type &lt;db:result/&gt; this is.
  GetData() - returns a string with the cdata of the &lt;db:result/&gt;.
  GetXML() - returns the XML string that represents the &lt;db:result/&gt;.
             This is used by the Send() function in Server.pm to send
             this object as a Jabber Dialback Result.
  GetTree() - returns an array that contains the &lt;db:result/&gt; tag
              in XML::Parser::Tree format.
</pre> <h3>Creation functions</h3>
<pre>  SetResult(to=&gt;string,   - set multiple fields in the &lt;db:result/&gt;
            from=&gt;string,   at one time.  This is a cumulative
            type=&gt;string,   and over writing action.  If you set
            data=&gt;string)   the &quot;from&quot; attribute twice, the second
                            setting is what is used.  If you set
                            the type, and then set the data
                            then both will be in the &lt;db:result/&gt;
                            tag.  For valid settings read the
                            specific Set functions below.
  SetTo(string) - sets the to attribute.
  SetFrom(string) - sets the from attribute.
  SetType(string) - sets the type attribute.  Valid settings are:
                    valid
                    invalid
  SetData(string) - sets the cdata of the &lt;db:result/&gt;.
</pre> <h3>Test functions</h3>
<pre>  DefinedTo() - returns 1 if the to attribute is defined in the 
                &lt;db:result/&gt;, 0 otherwise.
  DefinedFrom() - returns 1 if the from attribute is defined in the 
                  &lt;db:result/&gt;, 0 otherwise.
  DefinedType() - returns 1 if the type attribute is defined in the 
                  &lt;db:result/&gt;, 0 otherwise.
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2001 for http://jabber.org..</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
