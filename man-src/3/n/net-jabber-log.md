---
title: "Net::Jabber::Log(3)"
name: "net-jabber-log"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-log/"
description: "Net::Jabber::Log – Jabber Log Module"
---

<p>Net::Jabber::Log – Jabber Log Module</p> <h2>SYNOPSIS</h2>
<pre><code>  Net::Jabber::Log is a companion to the Net::Jabber module.
  It provides the user a simple interface to set and retrieve all 
  parts of a Jabber Log.</code></pre><h2>DESCRIPTION</h2>
<pre>  To initialize the Log with a Jabber &lt;log/&gt; you must pass it the 
  XML::Parser Tree array.  For example:
    my $log = new Net::Jabber::Log(@tree);
  There has been a change from the old way of handling the callbacks.
  You no longer have to do the above, a Net::Jabber::Log object is passed
  to the callback function for the log:
    use Net::Jabber;
    sub log {
      my ($Log) = @_;
      .
      .
      .
    }
  You now have access to all of the retrieval functions available.
  To create a new log to send to the server:
    use Net::Jabber;
    $Log = new Net::Jabber::Log();
  Now you can call the creation functions below to populate the tag before
  sending it.
  For more information about the array format being passed to the CallBack
  please read the Net::Jabber::Client documentation.
</pre> <h3>Retrieval functions</h3>
<pre>    $from       = $Log-&gt;GetFrom();
    $fromJID    = $Log-&gt;GetFrom(&quot;jid&quot;);
    $type       = $Log-&gt;GetType();
    $data       = $Log-&gt;GetData();
    $str        = $Log-&gt;GetXML();
    @log        = $Log-&gt;GetTree();
</pre> <h3>Creation functions</h3>
<pre>    $Log-&gt;SetLog(type=&gt;&quot;error&quot;,
                 from=&gt;&quot;users.jabber.org&quot;,
                 data=&gt;&quot;The moon is full... I can't run anymore.&quot;);
    $Log-&gt;SetFrom(&quot;foo.jabber.org&quot;);
    $Log-&gt;SetType(&quot;warn&quot;);
    $Log-&gt;SetData(&quot;I can't find a config file.  Using defaults.&quot;);
</pre> <h3>Test functions</h3>
<pre>    $test = $Log-&gt;DefinedFrom();
    $test = $Log-&gt;DefinedType();
</pre> <h2>METHODS</h2> <h3>Retrieval functions</h3>
<pre>  GetFrom()      -  returns either a string with the Jabber Identifier,
  GetFrom(&quot;jid&quot;)    or a Net::Jabber::JID object for the person who
                    sent the &lt;log/&gt;.  To get the JID object set 
                    the string to &quot;jid&quot;, otherwise leave blank for the 
                    text string.
  GetType() - returns a string with the type &lt;log/&gt; this is.
  GetData() - returns a string with the cdata of the &lt;log/&gt;.
  GetXML() - returns the XML string that represents the &lt;log/&gt;.
             This is used by the Send() function in Client.pm to send
             this object as a Jabber Log.
  GetTree() - returns an array that contains the &lt;log/&gt; tag
              in XML::Parser Tree format.
</pre> <h3>Creation functions</h3>
<pre>  SetLog(from=&gt;string|JID, - set multiple fields in the &lt;log/&gt;
         type=&gt;string,       at one time.  This is a cumulative
         data=&gt;string)       and over writing action.  If you set
                             the &quot;from&quot; attribute twice, the second
                             setting is what is used.  If you set
                             the type, and then set the data
                             then both will be in the &lt;log/&gt;
                             tag.  For valid settings read the
                             specific Set functions below.
  SetFrom(string) - sets the from attribute.  You can either pass a string
  SetFrom(JID)      or a JID object.  They must be valid Jabber 
                    Identifiers or the server will return an error log.
                    (ie.  jabber:bob@jabber.org/Silent Bob, etc...)
  SetType(string) - sets the type attribute.  Valid settings are:
                    notice     general logging
                    warn       warning
                    alert      critical error (can still run but not 
                               correctly)
                    error      fatal error (cannot run anymore)
  SetData(string) - sets the cdata of the &lt;log/&gt;.
</pre> <h3>Test functions</h3>
<pre>  DefinedFrom() - returns 1 if the from attribute is defined in the 
                  &lt;log/&gt;, 0 otherwise.
  DefinedType() - returns 1 if the type attribute is defined in the 
                  &lt;log/&gt;, 0 otherwise.
</pre> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in May of 2000 for http://jabber.org..</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
