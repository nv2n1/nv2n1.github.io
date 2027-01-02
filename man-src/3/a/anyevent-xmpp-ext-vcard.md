---
title: "AnyEvent::XMPP::Ext::VCard(3)"
name: "anyevent-xmpp-ext-vcard"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-vcard/"
description: "AnyEvent::XMPP::Ext::VCard – VCards (XEP-0054 & XEP-0084)"
---

<p>AnyEvent::XMPP::Ext::VCard – VCards (XEP-0054 &amp; XEP-0084)</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Ext::VCard;
   my $vcard = AnyEvent::XMPP::Ext::VCard-&gt;new;
   $con-&gt;reg_cb (
      stream_ready =&gt; sub { $vcard-&gt;hook_on ($con) }
   );
   $vcard-&gt;retrieve ($con, 'elmex@jabber.org', sub {
      my ($jid, $vcard, $error) = @_;
      if ($error) {
         warn "couldn't get vcard for elmex@jabber.org: " . $error-&gt;string . "\n";
      } else {
         print "vCard nick for elmex@jabber.org: ".$vcard-&gt;{NICKNAME}."\n";
         print "Avatar hash for elmex@jabber.org: ".$vcard-&gt;{_avatar_hash}."\n";
      }
   });
   $vcard-&gt;store ($con, undef, { NICKNAME =&gt; 'net-xmpp2' }, sub {
      my ($error) = @_;
      if ($error) {
         warn "upload failed: " . $error-&gt;string . "\n";
      } else {
         print "upload successful\n";
      }
   });
   $disco-&gt;enable_feature ($vcard-&gt;disco_feature);</code></pre><h2>DESCRIPTION</h2>
<p>This extension handles setting and retrieval of the VCard and the VCard based avatars.</p>
<p>For example see the test suite of AnyEvent::XMPP.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Creates a new vcard extension. It can take a &quot;cache&quot; argument, which should be a tied hash which should be able to save the retrieved vcards. If no &quot;cache&quot; is set a internal hash will be used and the vcards will be retrieved everytime the program is restarted. The keys will be the stringprepped bare JIDs of the people we got a vcard from and the value will be a non-cyclic hash/array datastructure representing the vcard. <p>About this datastructure see below at <b>VCARD STRUCTURE</b>.</p> <p>If you want to support avatars correctly make sure you hook up the connection via the &quot;hook_on&quot; method.</p> </dd> 
<dt><b>hook_on ($con, </b><b>$dont_retrieve_vcard</b><b>)</b></dt> 
<dd>$con must be an object of the class AnyEvent::XMPP::Connection (or derived). Once the vCard extension has been hooked up on a connection it will add the avatar information to all outgoing presence stanzas. <p>IMPORTANT: You need to hook on the connection <b>BEFORE</b> it was connected. The initial presence stanza needs to contain the information that we support avatars. The vcard will automatically retrieved if the session wasn't already started. Otherwise you will have to retrieve the vcard manually if you hook it up after the &quot;session_ready&quot; event was received. You can prevent the automatic retrieval by giving a true value in $dont_retrieve_vcard. However, just make sure to hook up on any connection before it is connected if you want to offer avatar support on it.</p> <p>Best is probably to do it like this:</p>  <pre>   my $vcard = AnyEvent::XMPP::Ext::VCard-&gt;new;
   $con-&gt;reg_cb (
      stream_ready =&gt; sub { $vcard-&gt;hook_on ($con) }
   );
    </pre> </dd> 
<dt><b>my_vcard ($con)</b></dt> 
<dd>This method returns the vcard for the account connected by $con. This only works if vcard was (successfully) retrieved. If the connection was hoooked up the vcard was automatically retrieved. <p>Alternatively $con can also be a string reprensenting the JID of an account.</p> </dd> 
<dt><b>cache ([$newcache])</b></dt> 
<dd>See also &quot;new&quot; about the meaning of cache hashes. If no argument is given the current cache is returned.</dd> 
<dt><b>store ($con, </b><b>$vcard</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method will store your $vcard on the connected server. $cb is called when either an error occured or the storage was successful. If an error occured the first argument is not undefined and contains an AnyEvent::XMPP::Error::IQ object. <p>$con should be a AnyEvent::XMPP::Connection or an object from some derived class.</p> <p>$vcard has a datastructure as described below in <b>VCARD STRUCTURE</b>.</p> </dd> 
<dt><b>retrieve ($con, </b><b>$jid</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method will retrieve the vCard for $jid via the connection $con. If $jid is undefined the vCard of yourself is retrieved. The callback $cb is called when an error occured or the vcard was retrieved. The first argument of the callback will be the JID to which the vCard belongs, the second argument is the vCard itself (as described in <b>VCARD STRUCTURE</b> below) and the thrid argument is the error, if an error occured (undef otherwise).</dd>
</dl> <h2>VCARD STRUCTURE</h2>
<p>As there are currently no nice DOM implementations in Perl and I strongly dislike the DOM API in general this module has a simple Perl datastructure without cycles to represent the vCard.</p>
<p>First an example: A fetched vCard hash may look like this:</p>

<pre>  {
    'URL' =&gt; ['http://www.ta-sa.org/'],
    'ORG' =&gt; [{
               'ORGNAME' =&gt; 'nethype GmbH'
             }],
    'N' =&gt; [{
             'FAMILY' =&gt; 'Redeker'
           }],
    'EMAIL' =&gt; ['elmex@ta-sa.org'],
    'BDAY' =&gt; ['1984-06-01'],
    'FN' =&gt; ['Robin'],
    'ADR' =&gt; [
       {
         HOME =&gt; undef,
         'COUNTRY' =&gt; 'Germany'
       },
       {
          WORK =&gt; undef,
          COUNTRY =&gt; 'Germany',
          LOCALITY =&gt; 'Karlsruhe'
       }
    ],
    'NICKNAME' =&gt; ['elmex'],
    'ROLE' =&gt; ['Programmer']
  }
</pre>
<p>The keys represent the toplevel element of a vCard, the values are always array references containig one or more values for the key. If the value is a hash reference again it's value will not be an array reference but either undef or plain values.</p>
<p>The values of the toplevel keys are all array references because fields like &quot;ADR&quot; may occur multiple times.</p>
<p>Consult XEP-0054 for an explanation what these fields mean or contain.</p>
<p>There are special fields in this structure for handling avatars: &quot;_avatar&quot; contains the binary data for the avatar image. &quot;_avatar_hash&quot; contains the sha1 hexencoded hash of the binary image data. &quot;_avatar_type&quot; contains the mime type of the avatar.</p>
<p>If you want to store the vcard you only have to set &quot;_avatar&quot; and &quot;_avatar_type&quot; if you want to store an avatar.</p> <h2>EVENTS</h2>
<p>The vcard extension will emit these events:</p> <h2>TODO</h2>
<p>Implement caching, the cache stuff is just a storage hash at the moment. Or maybe drop it completly and let the application handle caching.</p>
<dl> 
<dt>retrieve_vcard_error =&gt; $iq_error</dt> 
<dd>When a vCard retrieval was not successful, this event is emitted. This is neccessary as some retrievals may happen automatically.</dd> 
<dt>vcard =&gt; $jid, $vcard</dt> 
<dd>Whenever a vCard is retrieved, either automatically or manually, this event is emitted with the retrieved vCard.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
