---
title: "Net::XMPP::Message(3)"
name: "net-xmpp-message"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-message/"
description: "Net::XMPP::Message – XMPP Message Module"
---

<p>Net::XMPP::Message – XMPP Message Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::XMPP::Message is a companion to the Net::XMPP module.
  It provides the user a simple interface to set and retrieve all
  parts of an XMPP Message.</code></pre><h2>DESCRIPTION</h2>
<pre>  A Net::XMPP::Message object is passed to the callback function for
  the message.  Also, the first argument to the callback functions is
  the session ID from XML::Stream.  There are some cases where you
  might want thisinformation, like if you created a Client that
  connects to two servers at once, or for writing a mini server.
    use Net::XMPP;
    sub message {
      my ($sid,$Mess) = @_;
      .
      .
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new message to send to the server:
    use Net::XMPP;
    $Mess = Net::XMPP::Message-&gt;new();
  Now you can call the creation functions below to populate the tag
  before sending it.
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<pre>  GetTo()      - returns the value in the to='' attribute for the
  GetTo(&quot;jid&quot;)   &lt;message/&gt;.  If you specify &quot;jid&quot; as an argument
                 then a Net::XMPP::JID object is returned and
                 you can easily parse the parts of the JID.
                 $to    = $Mess-&gt;GetTo();
                 $toJID = $Mess-&gt;GetTo(&quot;jid&quot;);
  GetFrom()      - returns the value in the from='' attribute for the
  GetFrom(&quot;jid&quot;)   &lt;message/&gt;.  If you specify &quot;jid&quot; as an argument
                   then a Net::XMPP::JID object is returned and
                   you can easily parse the parts of the JID.
                   $from    = $Mess-&gt;GetFrom();
                   $fromJID = $Mess-&gt;GetFrom(&quot;jid&quot;);
  GetType() - returns the type='' attribute of the &lt;message/&gt;.  Each
              message is one of four types:
                normal        regular message (default if type is blank)
                chat          one on one chat
                groupchat     multi-person chat
                headline      headline
                error         error message
              $type = $Mess-&gt;GetType();
  GetSubject() - returns the data in the &lt;subject/&gt; tag.
                 $subject = $Mess-&gt;GetSubject();
  GetBody() - returns the data in the &lt;body/&gt; tag.
              $body = $Mess-&gt;GetBody();
  GetThread() - returns the data in the &lt;thread/&gt; tag.
                $thread = $Mess-&gt;GetThread();
  GetError() - returns a string with the data of the &lt;error/&gt; tag.
               $error = $Mess-&gt;GetError();
  GetErrorCode() - returns a string with the code='' attribute of the
                   &lt;error/&gt; tag.
                   $errCode = $Mess-&gt;GetErrorCode();
  GetTimeStamp() - returns a string that represents the time this
                   message object was created (and probably received)
                   for sending to the client.  If there is a
                   jabber:x:delay tag then that time is used to show
                   when the message was sent.
                   $date = $Mess-&gt;GetTimeStamp();
</pre> <h3>Creation functions</h3>
<pre>  SetMessage(to=&gt;string|JID,    - set multiple fields in the &lt;message/&gt;
             from=&gt;string|JID,    at one time.  This is a cumulative
             type=&gt;string,        and over writing action.  If you set
             subject=&gt;string,     the &quot;to&quot; attribute twice, the second
             body=&gt;string,        setting is what is used.  If you set
             thread=&gt;string,      the subject, and then set the body
             errorcode=&gt;string,   then both will be in the &lt;message/&gt;
             error=&gt;string)       tag.  For valid settings read the
                                  specific Set functions below.
                            $Mess-&gt;SetMessage(TO=&gt;&quot;bob\@jabber.org&quot;,
                                              Subject=&gt;&quot;Lunch&quot;,
                                              BoDy=&gt;&quot;Let's do lunch!&quot;);
                            $Mess-&gt;SetMessage(to=&gt;&quot;bob\@jabber.org&quot;,
                                              from=&gt;&quot;jabber.org&quot;,
                                              errorcode=&gt;404,
                                              error=&gt;&quot;Not found&quot;);
  SetTo(string) - sets the to='' attribute.  You can either pass
  SetTo(JID)      a string or a JID object.  They must be valid JIDs
                  or the server will return an error message.
                  (ie.  bob@jabber.org/Work)
                  $Mess-&gt;SetTo(&quot;test\@jabber.org&quot;);
  SetFrom(string) - sets the from='' attribute.  You can either pass
  SetFrom(JID)      a string or a JID object.  They must be valid JIDs
                    or the server will return an error message. (ie.
                    jabber:bob@jabber.org/Work) This field is not
                    required if you are writing a Client since the
                    server will put the JID of your connection in
                    there to prevent spamming.
                    $Mess-&gt;SetFrom(&quot;me\@jabber.org&quot;);
  SetType(string) - sets the type attribute.  Valid settings are:
                      normal         regular message (default if blank)
                      chat           one one one chat style message
                      groupchat      multi-person chatroom message
                      headline       news headline, stock ticker, etc...
                      error          error message
                    $Mess-&gt;SetType(&quot;groupchat&quot;);
  SetSubject(string) - sets the subject of the &lt;message/&gt;.
                       $Mess-&gt;SetSubject(&quot;This is a test&quot;);
  SetBody(string) - sets the body of the &lt;message/&gt;.
                    $Mess-&gt;SetBody(&quot;To be or not to be...&quot;);
  SetThread(string) - sets the thread of the &lt;message/&gt;.  You should
                      copy this out of the message being replied to so
                      that the thread is maintained.
                      $Mess-&gt;SetThread(&quot;AE912B3&quot;);
  SetErrorCode(string) - sets the error code of the &lt;message/&gt;.
                         $Mess-&gt;SetErrorCode(403);
  SetError(string) - sets the error string of the &lt;message/&gt;.
                     $Mess-&gt;SetError(&quot;Permission Denied&quot;);
  Reply(hash) - creates a new Message object and populates the
                to/from, and the subject by putting &quot;re: &quot; in
                front.  If you specify a hash the same as with
                SetMessage then those values will override the
                Reply values.
                $Reply = $Mess-&gt;Reply();
                $Reply = $Mess-&gt;Reply(type=&gt;&quot;chat&quot;);
</pre> <h3>Removal functions</h3>
<pre>  RemoveTo() - removes the to attribute from the &lt;message/&gt;.
               $Mess-&gt;RemoveTo();
  RemoveFrom() - removes the from attribute from the &lt;message/&gt;.
                 $Mess-&gt;RemoveFrom();
  RemoveType() - removes the type attribute from the &lt;message/&gt;.
                 $Mess-&gt;RemoveType();
  RemoveSubject() - removes the &lt;subject/&gt; element from the
                    &lt;message/&gt;.
                    $Mess-&gt;RemoveSubject();
  RemoveBody() - removes the &lt;body/&gt; element from the
                 &lt;message/&gt;.
                 $Mess-&gt;RemoveBody();
  RemoveThread() - removes the &lt;thread/&gt; element from the &lt;message/&gt;.
                   $Mess-&gt;RemoveThread();
  RemoveError() - removes the &lt;error/&gt; element from the &lt;message/&gt;.
                  $Mess-&gt;RemoveError();
  RemoveErrorCode() - removes the code attribute from the &lt;error/&gt;
                      element in the &lt;message/&gt;.
                      $Mess-&gt;RemoveErrorCode();
</pre> <h3>Test functions</h3>
<pre>  DefinedTo() - returns 1 if the to attribute is defined in the
                &lt;message/&gt;, 0 otherwise.
                $test = $Mess-&gt;DefinedTo();
  DefinedFrom() - returns 1 if the from attribute is defined in the
                  &lt;message/&gt;, 0 otherwise.
                  $test = $Mess-&gt;DefinedFrom();
  DefinedType() - returns 1 if the type attribute is defined in the
                  &lt;message/&gt;, 0 otherwise.
                  $test = $Mess-&gt;DefinedType();
  DefinedSubject() - returns 1 if &lt;subject/&gt; is defined in the
                     &lt;message/&gt;, 0 otherwise.
                     $test = $Mess-&gt;DefinedSubject();
  DefinedBody() - returns 1 if &lt;body/&gt; is defined in the &lt;message/&gt;,
                  0 otherwise.
                  $test = $Mess-&gt;DefinedBody();
  DefinedThread() - returns 1 if &lt;thread/&gt; is defined in the &lt;message/&gt;,
                    0 otherwise.
                    $test = $Mess-&gt;DefinedThread();
  DefinedErrorCode() - returns 1 if &lt;error/&gt; is defined in the
                       &lt;message/&gt;, 0 otherwise.
                       $test = $Mess-&gt;DefinedErrorCode();
  DefinedError() - returns 1 if the code attribute is defined in the
                   &lt;error/&gt;, 0 otherwise.
                   $test = $Mess-&gt;DefinedError();
</pre> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
