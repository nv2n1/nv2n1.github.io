---
title: "Mail::IMAPClient::BodyStructure(3)"
name: "mail-imapclient-bodystructure"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-imapclient-bodystructure/"
description: "Mail::IMAPClient::BodyStructure – parse fetched results"
---

<p>Mail::IMAPClient::BodyStructure – parse fetched results</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::IMAPClient;
  use Mail::IMAPClient::BodyStructure;
  my $imap = Mail::IMAPClient-&gt;new(
      Server =&gt; $server, User =&gt; $login, Password =&gt; $pass
  );
  $imap-&gt;select("INBOX") or die "Could not select INBOX: $@\n";
  my @recent = $imap-&gt;search("recent") or die "No recent msgs in INBOX\n";
  foreach my $id (@recent) {
      my $bsdat = $imap-&gt;fetch( $id, "bodystructure" );
      my $bso   = Mail::IMAPClient::BodyStructure-&gt;new( join("", $imap-&gt;History) );
      my $mime  = $bso-&gt;bodytype . "/" . $bso-&gt;bodysubtype;
      my $parts = map( "\n\t" . $_, $bso-&gt;parts );
      print "Msg $id (Content-type: $mime) contains these parts:$parts\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This extension will parse the result of an IMAP FETCH BODYSTRUCTURE command into a perl data structure. It also provides helper methods to help pull information out of the data structure.</p>
<p>This module requires Parse::RecDescent.</p> <h2>Class Methods</h2>
<p>The following class method is available:</p> <h3>new</h3>
<p>This class method is the constructor method for instantiating new Mail::IMAPClient::BodyStructure objects. The <b>new</b> method accepts one argument, a string containing a server response to a FETCH BODYSTRUCTURE directive.</p>
<p>The module <b>Mail::IMAPClient</b> provides the <b>get_bodystructure</b> convenience method to simplify use of this module when starting with just a messages sequence number or unique ID (UID).</p> <h2>Object Methods</h2>
<p>The following object methods are available:</p> <h3>bodytype</h3>
<p>The <b>bodytype</b> object method requires no arguments. It returns the bodytype for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodysubtype</h3>
<p>The <b>bodysubtype</b> object method requires no arguments. It returns the bodysubtype for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodyparms</h3>
<p>The <b>bodyparms</b> object method requires no arguments. It returns the bodyparms for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodydisp</h3>
<p>The <b>bodydisp</b> object method requires no arguments. It returns the bodydisp for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodyid</h3>
<p>The <b>bodyid</b> object method requires no arguments. It returns the bodyid for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodydesc</h3>
<p>The <b>bodydesc</b> object method requires no arguments. It returns the bodydesc for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodyenc</h3>
<p>The <b>bodyenc</b> object method requires no arguments. It returns the bodyenc for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodysize</h3>
<p>The <b>bodysize</b> object method requires no arguments. It returns the bodysize for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodylang</h3>
<p>The <b>bodylang</b> object method requires no arguments. It returns the bodylang for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>bodystructure</h3>
<p>The <b>bodystructure</b> object method requires no arguments. It returns the bodystructure for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>envelopestruct</h3>
<p>The <b>envelopestruct</b> object method requires no arguments. It returns a <b>Mail::IMAPClient::BodyStructure::Envelope</b> object for the message from the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h3>textlines</h3>
<p>The <b>textlines</b> object method requires no arguments. It returns the textlines for the message whose structure is described by the calling <b>Mail::IMAPClient::Bodystructure</b> object.</p> <h2>Mail::IMAPClient::BodyStructure::Envelope</h2>
<p>The IMAP standard specifies that output from the IMAP <b>FETCH</b> <b>ENVELOPE</b> command will be an RFC2060 envelope structure. It further specifies that output from the <b>FETCH BODYSTRUCTURE</b> command may also contain embedded envelope structures (if, for example, a message's subparts contain one or more included messages). Objects belonging to <b>Mail::IMAPClient::BodyStructure::Envelope</b> are Perl representations of these envelope structures, which is to say the nested parenthetical lists of RFC2060 translated into a Perl datastructure.</p>
<p>Note that all of the fields relate to the specific part to which they belong. In other words, output from a FETCH nnnn ENVELOPE command (or, in <b>Mail::IMAPClient</b>, &quot;$imap-&quot;fetch($msgid,&quot;ENVELOPE&quot;)&gt; or &quot;my $env = $imap-&quot;get_envelope($msgid)&gt;) are for the message, but fields from within a bodystructure relate to the message subpart and not the parent message.</p>
<p>An envelope structure's <b>Mail::IMAPClient::BodyStructure::Envelope</b> representation is a hash of thingies that looks like this:</p>

<pre>  {
     subject   =&gt; &quot;subject&quot;,
     inreplyto =&gt; &quot;reference_message_id&quot;,
     from      =&gt; [ addressStruct1 ],
     messageid =&gt; &quot;message_id&quot;,
     bcc       =&gt; [ addressStruct1, addressStruct2 ],
     date      =&gt; &quot;Tue, 09 Jul 2002 14:15:53 -0400&quot;,
     replyto   =&gt; [ adressStruct1, addressStruct2 ],
     to        =&gt; [ adressStruct1, addressStruct2 ],
     sender    =&gt; [ adressStruct1 ],
     cc        =&gt; [ adressStruct1, addressStruct2 ],
  }
</pre>
<p>The <b>...::Envelope</b> object also has methods for accessing data in the structure. They are:</p>
<dl> 
<dt>date</dt> 
<dd>Returns the date of the message.</dd> 
<dt>inreplyto</dt> 
<dd>Returns the message id of the message to which this message is a reply.</dd> 
<dt>subject</dt> 
<dd>Returns the subject of the message.</dd> 
<dt>messageid</dt> 
<dd>Returns the message id of the message.</dd>
</dl>
<p>You can also use the following methods to get addressing information. Each of these methods returns an array of <b>Mail::IMAPClient::BodyStructure::Address</b> objects, which are perl data structures representing RFC2060 address structures. Some of these arrays would naturally contain one element (such as <b>from</b>, which normally contains a single &quot;From:&quot; address); others will often contain more than one address. However, because RFC2060 defines all of these as &quot;lists of address structures&quot;, they are all translated into arrays of <b>...::Address</b> objects.</p>
<p>See the section on <b>Mail::IMAPClient::BodyStructure::Address</b>, below, for alternate (and preferred) ways of accessing these data.</p>
<p>The methods available are:</p>
<dl> 
<dt>bcc</dt> 
<dd>Returns an array of blind cc'ed recipients' address structures. (Don't expect much in here unless the message was sent from the mailbox you're poking around in, by the way.)</dd> 
<dt>cc</dt> 
<dd>Returns an array of cc'ed recipients' address structures.</dd> 
<dt>from</dt> 
<dd>Returns an array of &quot;From:&quot; address structures--usually just one.</dd> 
<dt>replyto</dt> 
<dd>Returns an array of &quot;Reply-to:&quot; address structures. Once again there is usually just one address in the list.</dd> 
<dt>sender</dt> 
<dd>Returns an array of senders' address structures--usually just one and usually the same as <b>from</b>.</dd> 
<dt>to</dt> 
<dd>Returns an array of recipients' address structures.</dd>
</dl>
<p>Each of the methods that returns a list of address structures (i.e. a list of <b>Mail::IMAPClient::BodyStructure::Address</b> arrays) also has an analogous method that will return a list of E-Mail addresses instead. The addresses are in the format &quot;personalname &lt;mailboxname@hostname&gt;&quot; (see the section on <b>Mail::IMAPClient::BodyStructure::Address</b>, below) However, if the personal name is 'NIL' then it is omitted from the address.</p>
<p>These methods are:</p>
<dl> 
<dt>bcc_addresses</dt> 
<dd>Returns a list (or an array reference if called in scalar context) of blind cc'ed recipients' email addresses. (Don't expect much in here unless the message was sent from the mailbox you're poking around in, by the way.)</dd> 
<dt>cc_addresses</dt> 
<dd>Returns a list of cc'ed recipients' email addresses. If called in a scalar context it returns a reference to an array of email addresses.</dd> 
<dt>from_addresses</dt> 
<dd>Returns a list of &quot;From:&quot; email addresses. If called in a scalar context it returns the first email address in the list. (It's usually a list of just one anyway.)</dd> 
<dt>replyto_addresses</dt> 
<dd>Returns a list of &quot;Reply-to:&quot; email addresses. If called in a scalar context it returns the first email address in the list.</dd> 
<dt>sender_addresses</dt> 
<dd>Returns a list of senders' email addresses. If called in a scalar context it returns the first email address in the list.</dd> 
<dt>to_addresses</dt> 
<dd>Returns a list of recipients' email addresses. If called in a scalar context it returns a reference to an array of email addresses.</dd>
</dl>
<p>Note that context affects the behavior of all of the above methods.</p>
<p>Those fields that will commonly contain multiple entries (i.e. they are recipients) will return an array reference when called in scalar context. You can use this behavior to optimize performance.</p>
<p>Those fields that will commonly contain just one address (the sender's) will return the first (and usually only) address. You can use this behavior to optimize your development time.</p> <h2>Addresses and the Mail::IMAPClient::BodyStructure::Address</h2>
<p>Several components of an envelope structure are address structures. They are each parsed into their own object, <b>Mail::IMAPClient::BodyStructure::Address</b>, which looks like this:</p>

<pre>   {
      mailboxname  =&gt; 'somebody.special',
      hostname     =&gt; 'somplace.weird.com'
      personalname =&gt; 'Somebody Special
      sourceroute  =&gt; 'NIL'
   }
</pre>
<p>RFC2060 specifies that each address component of a bodystructure is a list of address structures, so <b>Mail::IMAPClient::BodyStructure</b> parses each of these into an array of <b>Mail::IMAPClient::BodyStructure::Address</b> objects.</p>
<p>Each of these objects has the following methods available to it:</p>
<dl> 
<dt>mailboxname</dt> 
<dd>Returns the &quot;mailboxname&quot; portion of the address, which is the part to the left of the '@' sign.</dd> 
<dt>hostname</dt> 
<dd>Returns the &quot;hostname&quot; portion of the address, which is the part to the right of the '@' sign.</dd> 
<dt>personalname</dt> 
<dd>Returns the &quot;personalname&quot; portion of the address, which is the part of the address that's treated like a comment.</dd> 
<dt>sourceroute</dt> 
<dd>Returns the &quot;sourceroute&quot; portion of the address, which is typically &quot;NIL&quot;.</dd>
</dl>
<p>Taken together, the parts of an address structure form an address that will look something like this:</p>
<p>&quot;personalname &lt;mailboxname@hostname&gt;&quot;</p>
<p>Note that because the <b>Mail::IMAPClient::BodyStructure::Address</b> objects come in arrays, it's generally easier to use the methods available to <b>Mail::IMAPClient::BodyStructure::Envelope</b> to obtain all of the addresses in a particular array in one operation. These methods are provided, however, in case you'd rather do things the hard way. (And also because the aforementioned methods from <b>Mail::IMAPClient::BodyStructure::Envelope</b> need them anyway.)</p> <h2>AUTHOR</h2>
<p>Original author: David J. Kernen; Reworked by: Mark Overmeer; Maintained by Phil Pearl.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Mail::IMAPClient, Parse::RecDescent, and RFC2060.</p>
