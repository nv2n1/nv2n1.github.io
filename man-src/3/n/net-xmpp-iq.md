---
title: "Net::XMPP::IQ(3)"
name: "net-xmpp-iq"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-iq/"
description: "Net::XMPP::IQ – XMPP Info/Query Module"
---

<p>Net::XMPP::IQ – XMPP Info/Query Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::XMPP::IQ is a companion to the Net::XMPP module. It
  provides the user a simple interface to set and retrieve all
  parts of an XMPP IQ.</code></pre><h2>DESCRIPTION</h2>
<pre>  Net::XMPP::IQ differs from the other Net::XMPP::* modules in that
  the XMLNS of the query is split out into a submodule under
  IQ.  For specifics on each module please view the documentation
  for the Net::XMPP::Namespaces module.
  A Net::XMPP::IQ object is passed to the callback function for the
  message.  Also, the first argument to the callback functions is the
  session ID from XML::Stream.  There are some cases where you might
  want this information, like if you created a Client that connects to
  two servers at once, or for writing a mini server.
    use Net::XMPP;
    sub iq {
      my ($sid,$IQ) = @_;
      .
      .
      my $reply = $IQ-&gt;Reply();
      my $replyQuery-&gt;GetQuery();
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new iq to send to the server:
    use Net::XMPP;
    $IQ = Net::XMPP::IQ-&gt;new();
    $IQType = $IQ-&gt;NewChild( type );
    $IQType-&gt;SetXXXXX(&quot;yyyyy&quot;);
  Now you can call the creation functions for the IQ, and for the
  &lt;query/&gt; on the new query object itself.  See below for the &lt;iq/&gt;
  functions, and in each query module for those functions.
</pre> <h2>METHODS</h2> <h3>General functions</h3>
<pre>  Reply(%args) - Creates a return &lt;iq/&gt; with the to and from
                 filled in correctly, and a query object already
                 added in.  The %args that you pass are passed
                 to SetIQ() and will overwrite the IQ settings
                 that Reply sets.
</pre> <h3>Retrieval functions</h3>
<pre>  GetTo()      - returns either a string with the JID, or a
  GetTo(&quot;jid&quot;)   Net::XMPP::JID object for the person who is
                 going to receive the &lt;iq/&gt;.  To get the JID
                 object set the string to &quot;jid&quot;, otherwise leave
                 blank for the text string.
                 $to    = $IQ-&gt;GetTo();
                 $toJID = $IQ-&gt;GetTo(&quot;jid&quot;);
  GetFrom()      -  returns either a string with the JID, or a
  GetFrom(&quot;jid&quot;)    Net::XMPP::JID object for the person who
                    sent the &lt;iq/&gt;.  To get the JID object set
                    the string to &quot;jid&quot;, otherwise leave blank for the
                    text string.
                    $from    = $IQ-&gt;GetFrom();
                    $fromJID = $IQ-&gt;GetFrom(&quot;jid&quot;);
  GetType() - returns a string with the type &lt;iq/&gt; this is.
              $type = $IQ-&gt;GetType();
  GetID() - returns an integer with the id of the &lt;iq/&gt;.
            $id = $IQ-&gt;GetID();
  GetError() - returns a string with the text description of the error.
               $error = $IQ-&gt;GetError();
  GetErrorCode() - returns a string with the code of error.
                   $errorCode = $IQ-&gt;GetErrorCode();
  GetQuery() - returns a Net::XMPP::Stanza object that contains the data
               in the query of the &lt;iq/&gt;.  Basically, it returns the
               first child in the &lt;iq/&gt;.
               $query = $IQ-&gt;GetQuery();
  GetQueryXMLNS() - returns a string with the namespace of the query
                    for this &lt;iq/&gt;, if one exists.
                    $xmlns = $IQ-&gt;GetQueryXMLNS();
</pre> <h3>Creation functions</h3>
<pre>  SetIQ(to=&gt;string|JID,    - set multiple fields in the &lt;iq/&gt; at one
        from=&gt;string|JID,    time.  This is a cumulative and over
        id=&gt;string,          writing action.  If you set the &quot;to&quot;
        type=&gt;string,        attribute twice, the second setting is
        errorcode=&gt;string,   what is used.  If you set the status, and
        error=&gt;string)       then set the priority then both will be in
                             the &lt;iq/&gt; tag.  For valid settings read the
                             specific Set functions below.
                             $IQ-&gt;SetIQ(type=&gt;&quot;get&quot;,
                                        to=&gt;&quot;bob\@jabber.org&quot;);
                             $IQ-&gt;SetIQ(to=&gt;&quot;bob\@jabber.org&quot;,
                                        errorcode=&gt;403,
                                        error=&gt;&quot;Permission Denied&quot;);
  SetTo(string) - sets the to attribute.  You can either pass a string
  SetTo(JID)      or a JID object.  They must be a valid Jabber
                  Identifiers or the server will return an error message.
                  (ie.  bob@jabber.org, etc...)
                  $IQ-&gt;SetTo(&quot;bob\@jabber.org&quot;);
  SetFrom(string) - sets the from attribute.  You can either pass a
  SetFrom(JID)      string or a JID object.  They must be a valid JIDs
                    or the server will return an error message.
                    (ie.  bob@jabber.org, etc...)
                    $IQ-&gt;SetFrom(&quot;me\@jabber.org&quot;);
  SetType(string) - sets the type attribute.  Valid settings are:
                    get      request information
                    set      set information
                    result   results of a get
                    error    there was an error
                    $IQ-&gt;SetType(&quot;set&quot;);
  SetErrorCode(string) - sets the error code of the &lt;iq/&gt;.
                         $IQ-&gt;SetErrorCode(403);
  SetError(string) - sets the error string of the &lt;iq/&gt;.
                     $IQ-&gt;SetError(&quot;Permission Denied&quot;);
  NewChild(string) - creates a new Net::XMPP::Stanza object with the
                     namespace in the string.  In order for this
                     function to work with a custom namespace, you
                     must define and register that namespace with the
                     IQ module.  For more information please read the
                     documentation for Net::XMPP::Stanza.
                     $queryObj = $IQ-&gt;NewChild(&quot;jabber:iq:auth&quot;);
                     $queryObj = $IQ-&gt;NewChild(&quot;jabber:iq:roster&quot;);
  Reply(hash) - creates a new IQ object and populates the to/from
                fields.  If you specify a hash the same as with SetIQ
                then those values will override the Reply values.
                $iqReply = $IQ-&gt;Reply();
                $iqReply = $IQ-&gt;Reply(type=&gt;&quot;result&quot;);
</pre> <h3>Removal functions</h3>
<pre>  RemoveTo() - removes the to attribute from the &lt;iq/&gt;.
               $IQ-&gt;RemoveTo();
  RemoveFrom() - removes the from attribute from the &lt;iq/&gt;.
                 $IQ-&gt;RemoveFrom();
  RemoveID() - removes the id attribute from the &lt;iq/&gt;.
               $IQ-&gt;RemoveID();
  RemoveType() - removes the type attribute from the &lt;iq/&gt;.
                 $IQ-&gt;RemoveType();
  RemoveError() - removes the &lt;error/&gt; element from the &lt;iq/&gt;.
                  $IQ-&gt;RemoveError();
  RemoveErrorCode() - removes the code attribute from the &lt;error/&gt;
                      element in the &lt;iq/&gt;.
                      $IQ-&gt;RemoveErrorCode();
</pre> <h3>Test functions</h3>
<pre>  DefinedTo() - returns 1 if the to attribute is defined in the &lt;iq/&gt;,
                0 otherwise.
                $test = $IQ-&gt;DefinedTo();
  DefinedFrom() - returns 1 if the from attribute is defined in the
                  &lt;iq/&gt;, 0 otherwise.
                  $test = $IQ-&gt;DefinedFrom();
  DefinedID() - returns 1 if the id attribute is defined in the &lt;iq/&gt;,
                0 otherwise.
                $test = $IQ-&gt;DefinedID();
  DefinedType() - returns 1 if the type attribute is defined in the
                  &lt;iq/&gt;, 0 otherwise.
                  $test = $IQ-&gt;DefinedType();
  DefinedError() - returns 1 if &lt;error/&gt; is defined in the &lt;iq/&gt;,
                   0 otherwise.
                   $test = $IQ-&gt;DefinedError();
  DefinedErrorCode() - returns 1 if the code attribute is defined in
                       &lt;error/&gt;, 0 otherwise.
                       $test = $IQ-&gt;DefinedErrorCode();
  DefinedQuery() - returns 1 if there is at least one namespaced
                   child in the object.
</pre> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
