---
title: "AnyEvent::XMPP::Ext::OOB(3)"
name: "anyevent-xmpp-ext-oob"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-oob/"
description: "AnyEvent::XMPP::Ext::OOB – XEP-0066 Out of Band Data"
---

<p>AnyEvent::XMPP::Ext::OOB – XEP-0066 Out of Band Data</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::Connection-&gt;new (...);
   $con-&gt;add_extension (my $disco = AnyEvent::XMPP::Ext::Disco-&gt;new);
   $con-&gt;add_extension (my $oob = AnyEvent::XMPP::Ext::OOB-&gt;new);
   $disco-&gt;enable_feature ($oob-&gt;disco_feature);
   $oob-&gt;reg_cb (oob_recv =&gt; sub {
      my ($oob, $con, $node, $url) = @_;
      if (got ($url)) {
         $oob-&gt;reply_success ($con, $node);
      } else {
         $oob-&gt;reply_failure ($con, $node, 'not-found');
      }
   });
   $oob-&gt;send_url (
      $con, 'someonewho@wants.an.url.com', "http://nakedgirls.com/marie_021.jpg",
      "Yaww!!! Hot like SUN!",
      sub {
         my ($error) = @_;
         if ($error) { # then error
         } else { # everything fine
         }
      }
   )</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a helper abstraction for handling out of band data as specified in XEP-0066.</p>
<p>The object that is generated handles out of band data requests to and from others.</p>
<p>There is are also some utility function defined to get for example the oob info from an XML element:</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>url_from_node ($node)</b></dt> 
<dd>This function extracts the URL and optionally a description field from the XML element in $node (which must be a AnyEvent::XMPP::Node). <p>$node must be the XML node which contains the &lt;url&gt; and optionally &lt;desc&gt; element (which is eg. a &lt;x xmlns='jabber:x:oob'&gt; element)!</p> <p>(This method searches both, the jabber:x:oob and jabber:iq:oob namespaces for the &lt;url&gt; and &lt;desc&gt; elements).</p> <p>It returns a hash reference which should have following structure:</p>  <pre>   {
      url  =&gt; &quot;http://someurl.org/mycoolparty.jpg&quot;,
      desc =&gt; &quot;That was a party!&quot;,
   }
    </pre> <p>If nothing was found this method returns nothing (undef).</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new ()</b></dt> 
<dd>This is the constructor, it takes no further arguments.</dd> 
<dt><b>reply_success ($con, </b><b>$node</b><b>)</b></dt> 
<dd>This method replies to the sender of the oob that the URL was retrieved successfully. <p>$con and $node are the $con and $node arguments of the &quot;oob_recv&quot; event you want to reply to.</p> </dd> 
<dt><b>reply_failure ($con, </b><b>$node</b><b>, </b><b>$type</b><b>)</b></dt> 
<dd>This method replies to the sender that either the transfer was rejected or it was not fount. <p>If the transfer was rejectes you have to set $type to 'reject', otherwise $type must be 'not-found'.</p> <p>$con and $node are the $con and $node arguments of the &quot;oob_recv&quot; event you want to reply to.</p> </dd> 
<dt><b>send_url ($con, </b><b>$jid</b><b>, </b><b>$url</b><b>, </b><b>$desc</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method sends a out of band file transfer request to $jid. $url is the URL that the otherone has to download. $desc is an optional description string (human readable) for the file pointed at by the url and can be undef when you don't want to transmit any description. <p>$cb is a callback that will be called once the transfer is successful.</p> <p>The first argument to the callback will either be undef in case of success or 'reject' when the other side rejected the file or 'not-found' if the other side was unable to download the file.</p> </dd>
</dl> <h2>EVENTS</h2>
<p>These events can be registered to whith &quot;reg_cb&quot;:</p>
<dl> 
<dt>oob_recv =&gt; $con, $node, $url</dt> 
<dd>This event is generated whenever someone wants to send you a out of band data file. $url is a hash reference like it's returned by &quot;url_from_node&quot;. <p>$con is the AnyEvent::XMPP::Connection (Or AnyEvent::XMPP::IM::Connection) the data was received from.</p> <p>$node is the AnyEvent::XMPP::Node of the IQ request, you can get the senders JID from the 'from' attribute of it.</p> <p>If you fetched the file successfully you have to call &quot;reply_success&quot;. If you want to reject the file or couldn't get it call &quot;reply_failure&quot;.</p> </dd>
</dl>
