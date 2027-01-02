---
title: "Net::Jabber::Dialback::Verify(3)"
name: "net-jabber-dialback-verify"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-dialback-verify/"
description: "Net::Jabber::Dialback::Verify – Jabber Dialback Verify Module"
---

<p>Net::Jabber::Dialback::Verify – Jabber Dialback Verify Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Dialback::Verify is a companion to the Net::Jabber::Dialback
  module.  It provides the user a simple interface to set and retrieve all
  parts of a Jabber Dialback Verify.</code></pre><h2>DESCRIPTION</h2>
<pre>  To initialize the Verify with a Jabber &lt;db:*/&gt; you must pass it
  the XML::Stream hash.  For example:
    my $dialback = new Net::Jabber::Dialback::Verify(%hash);
  There has been a change from the old way of handling the callbacks.
  You no longer have to do the above yourself, a NJ::Dialback::Verify
  object is passed to the callback function for the message.  Also,
  the first argument to the callback functions is the session ID from
  XML::Streams.  There are some cases where you might want this
  information, like if you created a Client that connects to two servers
  at once, or for writing a mini server.
    use Net::Jabber qw(Server);
    sub dialbackVerify {
      my ($sid,$Verify) = @_;
      .
      .
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new dialback to send to the server:
    use Net::Jabber qw(Server);
    $Verify = new Net::Jabber::Dialback::Verify();
  Now you can call the creation functions below to populate the tag before
  sending it.
  For more information about the array format being passed to the CallBack
  please read the Net::Jabber::Client documentation.
</pre> <h3>Retrieval functions</h3>
<pre>    $to         = $Verify-&gt;GetTo();
    $from       = $Verify-&gt;GetFrom();
    $type       = $Verify-&gt;GetType();
    $id         = $Verify-&gt;GetID();
    $data       = $Verify-&gt;GetData();
    $str        = $Verify-&gt;GetXML();
    @dialback   = $Verify-&gt;GetTree();
</pre> <h3>Creation functions</h3>
<pre>    $Verify-&gt;SetVerify(from=&gt;&quot;jabber.org&quot;,
                       to=&gt;&quot;jabber.com&quot;,
                       id=&gt;id,
                       data=&gt;key);
    $Verify-&gt;SetTo(&quot;jabber.org&quot;);
    $Verify-&gt;SetFrom(&quot;jabber.com&quot;);
    $Verify-&gt;SetType(&quot;valid&quot;);
    $Verify-&gt;SetID(id);
    $Verify-&gt;SetData(key);
</pre> <h3>Test functions</h3>
<pre>    $test = $Verify-&gt;DefinedTo();
    $test = $Verify-&gt;DefinedFrom();
    $test = $Verify-&gt;DefinedType();
    $test = $Verify-&gt;DefinedID();
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<pre>  GetTo() -  returns a string with server that the &lt;db:verify/&gt; is being
             sent to.
  GetFrom() -  returns a string with server that the &lt;db:verify/&gt; is being
               sent from.
  GetType() - returns a string with the type &lt;db:verify/&gt; this is.
  GetID() - returns a string with the id &lt;db:verify/&gt; this is.
  GetData() - returns a string with the cdata of the &lt;db:verify/&gt;.
  GetXML() - returns the XML string that represents the &lt;db:verify/&gt;.
             This is used by the Send() function in Server.pm to send
             this object as a Jabber Dialback Verify.
  GetTree() - returns an array that contains the &lt;db:verify/&gt; tag
              in XML::Parser::Tree format.
</pre> <h3>Creation functions</h3>
<pre>  SetVerify(to=&gt;string,   - set multiple fields in the &lt;db:verify/&gt;
            from=&gt;string,   at one time.  This is a cumulative
            type=&gt;string,   and over writing action.  If you set
            id=&gt;string,     the &quot;from&quot; attribute twice, the second
            data=&gt;string)   setting is what is used.  If you set
                            the type, and then set the data
                            then both will be in the &lt;db:verify/&gt;
                            tag.  For valid settings read the
                            specific Set functions below.
  SetTo(string) - sets the to attribute.
  SetFrom(string) - sets the from attribute.
  SetType(string) - sets the type attribute.  Valid settings are:
                    valid
                    invalid
  SetID(string) - sets the id attribute.
  SetData(string) - sets the cdata of the &lt;db:verify/&gt;.
</pre> <h3>Test functions</h3>
<pre>  DefinedTo() - returns 1 if the to attribute is defined in the 
                &lt;db:verify/&gt;, 0 otherwise.
  DefinedFrom() - returns 1 if the from attribute is defined in the 
                  &lt;db:verify/&gt;, 0 otherwise.
  DefinedType() - returns 1 if the type attribute is defined in the 
                  &lt;db:verify/&gt;, 0 otherwise.
  DefinedID() - returns 1 if the id attribute is defined in the 
                  &lt;db:verify/&gt;, 0 otherwise.
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2001 for http://jabber.org..</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
