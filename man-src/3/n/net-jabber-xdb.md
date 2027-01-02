---
title: "Net::Jabber::XDB(3)"
name: "net-jabber-xdb"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-xdb/"
description: "Net::Jabber::XDB – Jabber XDB Library"
---

<p>Net::Jabber::XDB – Jabber XDB Library</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::XDB is a companion to the Net::Jabber module. It
  provides the user a simple interface to set and retrieve all
  parts of a Jabber XDB.</code></pre><h2>DESCRIPTION</h2>
<pre>  Net::Jabber::XDB differs from the other Net::Jabber::* modules in that
  the XMLNS of the data is split out into more submodules under
  XDB.  For specifics on each module please view the documentation
  for each Net::Jabber::Data::* module.  To see the list of available
  namspaces and modules see Net::Jabber::Data.
  To initialize the XDB with a Jabber &lt;xdb/&gt; you must pass it the 
  XML::Parser Tree array.  For example:
    my $xdb = new Net::Jabber::XDB(@tree);
  There has been a change from the old way of handling the callbacks.
  You no longer have to do the above, a Net::Jabber::XDB object is passed
  to the callback function for the xdb:
    use Net::Jabber qw(Component);
    sub xdb {
      my ($XDB) = @_;
      .
      .
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new xdb to send to the server:
    use Net::Jabber;
    $XDB = new Net::Jabber::XDB();
    $XDBType = $XDB-&gt;NewData( type );
    $XDBType-&gt;SetXXXXX(&quot;yyyyy&quot;);
  Now you can call the creation functions for the XDB, and for the &lt;data/&gt;
  on the new Data object itself.  See below for the &lt;xdb/&gt; functions, and
  in each data module for those functions.
  For more information about the array format being passed to the CallBack
  please read the Net::Jabber::Client documentation.
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<pre>  GetTo()      - returns either a string with the Jabber Identifier,
  GetTo(&quot;jid&quot;)   or a Net::Jabber::JID object for the person who is
                 going to receive the &lt;xdb/&gt;.  To get the JID
                 object set the string to &quot;jid&quot;, otherwise leave
                 blank for the text string.
                 $to    = $XDB-&gt;GetTo();
                 $toJID = $XDB-&gt;GetTo(&quot;jid&quot;);
  GetFrom()      -  returns either a string with the Jabber Identifier,
  GetFrom(&quot;jid&quot;)    or a Net::Jabber::JID object for the person who
                    sent the &lt;xdb/&gt;.  To get the JID object set
                    the string to &quot;jid&quot;, otherwise leave blank for the
                    text string.
                    $from    = $XDB-&gt;GetFrom();
                    $fromJID = $XDB-&gt;GetFrom(&quot;jid&quot;);
  GetType() - returns a string with the type &lt;xdb/&gt; this is.
              $type = $XDB-&gt;GetType();
  GetID() - returns an integer with the id of the &lt;xdb/&gt;.
            $id = $XDB-&gt;GetID();
  GetAction() - returns a string with the action &lt;xdb/&gt; this is.
              $action = $XDB-&gt;GetAction();
  GetMatch() - returns a string with the match &lt;xdb/&gt; this is.
              $match = $XDB-&gt;GetMatch();
  GetError() - returns a string with the text description of the error.
               $error = $XDB-&gt;GetError();
  GetErrorCode() - returns a string with the code of error.
                   $errorCode = $XDB-&gt;GetErrorCode();
  GetData() - returns a Net::Jabber::Data object that contains the data
              in the &lt;data/&gt; of the &lt;xdb/&gt;.
              $dataTag = $XDB-&gt;GetData();
  GetDataXMLNS() - returns a string with the namespace of the data
                   for this &lt;xdb/&gt;, if one exists.
                   $xmlns = $XDB-&gt;GetDataXMLNS();
</pre> <h3>Creation functions</h3>
<pre>  SetXDB(to=&gt;string|JID,    - set multiple fields in the &lt;xdb/&gt; at one
        from=&gt;string|JID,     time.  This is a cumulative and over
        id=&gt;string,           writing action.  If you set the &quot;to&quot;
        type=&gt;string,         attribute twice, the second setting is
        action=&gt;string,       what is used.  If you set the status, and
        match=&gt;string)        then set the priority then both will be in
        errorcode=&gt;string,    the &lt;xdb/&gt; tag.  For valid settings read the
        error=&gt;string)        specific Set functions below.
                              $XDB-&gt;SetXDB(type=&gt;&quot;get&quot;,
                                           to=&gt;&quot;bob\@jabber.org&quot;,
                                           data=&gt;&quot;info&quot;);
                              $XDB-&gt;SetXDB(to=&gt;&quot;bob\@jabber.org&quot;,
                                           errorcode=&gt;403,
                                           error=&gt;&quot;Permission Denied&quot;);
  SetTo(string) - sets the to attribute.  You can either pass a string
  SetTo(JID)      or a JID object.  They must be a valid Jabber
                  Identifiers or the server will return an error message.
                  (ie.  jabber:bob@jabber.org, etc...)
                 $XDB-&gt;SetTo(&quot;bob\@jabber.org&quot;);
  SetFrom(string) - sets the from attribute.  You can either pass a string
  SetFrom(JID)      or a JID object.  They must be a valid Jabber
                    Identifiers or the server will return an error message.
                    (ie.  jabber:bob@jabber.org, etc...)
                    $XDB-&gt;SetFrom(&quot;me\@jabber.org&quot;);
  SetType(string) - sets the type attribute.  Valid settings are:
                    get      request information
                    set      set information
                    result   results of a get
                    error    there was an error
                    $XDB-&gt;SetType(&quot;set&quot;);
  SetAction(string) - sets the error code of the &lt;xdb/&gt;.
                      $XDB-&gt;SetAction(&quot;foo&quot;);
  SetMatch(string) - sets the error code of the &lt;xdb/&gt;.
                     $XDB-&gt;SetMatch(&quot;foo&quot;);
  SetErrorCode(string) - sets the error code of the &lt;xdb/&gt;.
                         $XDB-&gt;SetErrorCode(403);
  SetError(string) - sets the error string of the &lt;xdb/&gt;.
                     $XDB-&gt;SetError(&quot;Permission Denied&quot;);
  NewData(string) - creates a new Net::Jabber::Data object with the
                     namespace in the string.  In order for this function
                     to work with a custom namespace, you must define and
                     register that namespace with the XDB module.  For more
                     information please read the documentation for
                     Net::Jabber::Data.
                     $dataObj = $XDB-&gt;NewData(&quot;jabber:xdb:auth&quot;);
                     $dataObj = $XDB-&gt;NewData(&quot;jabber:xdb:roster&quot;);
  Reply(hash) - creates a new XDB object and populates the to/from
                fields.  If you specify a hash the same as with SetXDB
                then those values will override the Reply values.
                $xdbReply = $XDB-&gt;Reply();
                $xdbReply = $XDB-&gt;Reply(type=&gt;&quot;result&quot;);
</pre> <h3>Test functions</h3>
<pre>  DefinedTo() - returns 1 if the to attribute is defined in the &lt;xdb/&gt;,
                0 otherwise.
                $test = $XDB-&gt;DefinedTo();
  DefinedFrom() - returns 1 if the from attribute is defined in the &lt;xdb/&gt;,
                  0 otherwise.
                  $test = $XDB-&gt;DefinedFrom();
  DefinedID() - returns 1 if the id attribute is defined in the &lt;xdb/&gt;,
                0 otherwise.
                $test = $XDB-&gt;DefinedID();
  DefinedType() - returns 1 if the type attribute is defined in the &lt;xdb/&gt;,
                  0 otherwise.
                  $test = $XDB-&gt;DefinedType();
  DefinedAction() - returns 1 if the action attribute is defined in the &lt;xdb/&gt;,
                   0 otherwise.
                   $test = $XDB-&gt;DefinedAction();
  DefinedMatch() - returns 1 if the match attribute is defined in the &lt;xdb/&gt;,
                   0 otherwise.
                   $test = $XDB-&gt;DefinedMatch();
  DefinedError() - returns 1 if &lt;error/&gt; is defined in the &lt;xdb/&gt;,
                   0 otherwise.
                   $test = $XDB-&gt;DefinedError();
  DefinedErrorCode() - returns 1 if the code attribute is defined in
                       &lt;error/&gt;, 0 otherwise.
                       $test = $XDB-&gt;DefinedErrorCode();
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2001 for http://jabber.org..</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
