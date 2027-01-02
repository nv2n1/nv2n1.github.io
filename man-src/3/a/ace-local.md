---
title: "Ace::Local(3)"
name: "ace-local"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-local/"
description: "Ace::Local – use giface, tace or gifaceclient to open a local connection to an Ace database"
---

<p>Ace::Local – use giface, tace or gifaceclient to open a local connection to an Ace database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace::Local
  my $ace = Ace::Local-&gt;connect(-path=&gt;'/usr/local/acedb/elegans');
  $ace-&gt;query('find author Se*');
  die "Query unsuccessful" unless $ace-&gt;status;
  $ace-&gt;query('show');
  while ($ace-&gt;encore) {
    print $ace-&gt;read;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class is provided for low-level access to local (non-networked) Ace databases via the <i>giface</i> program. You will generally not need to access it directly. Use Ace.pm instead.</p>
<p>For the sake of completeness, the method can also use the <i>aceclient</i> program for its access. However the Ace::AceDB class is more efficient for this purpose.</p> <h2>METHODS</h2> <h3><b>connect()</b></h3>
<pre>  $accessor = Ace::Local-&gt;connect(-path=&gt;$path_to_database);
</pre>
<p>Connect to the database at the indicated path using <i>giface</i> and return a connection object (an &quot;accessor&quot;). <i>Giface</i> must be on the current search path. Multiple accessors may be open simultaneously.</p>
<p>Arguments include:</p>
<dl> 
<dt><b>-path</b></dt> 
<dd>Path to the database (location of the &quot;wspec/&quot; directory).</dd> 
<dt><b>-program</b></dt> 
<dd>Used to indicate the location of the desired <i>giface</i> or <i>gifaceclient</i> executable. You may also use <i>tace</i> or <i>aceclient</i>, but in that case the <b>asGIF()</b> functionality will nog work. Can be used to override the search path.</dd> 
<dt><b>-host</b></dt> 
<dd>Used when invoking <i>gifaceclient</i>. Indicates the host to connect to.</dd> 
<dt><b>-port</b></dt> 
<dd>Used when invoking <i>gifaceclient</i>. Indicates the port to connect to.</dd> 
<dt><b>-nosync</b></dt> 
<dd>Ordinarily Ace::Local synchronizes with the tace/giface prompt, throwing out all warnings and copyright messages. If this is set, Ace::Local will not do so. In this case you must call the <b>low_read()</b> method until it returns undef in order to synchronize.</dd>
</dl> <h3><b>query()</b></h3>
<pre>  $status = $accessor-&gt;query('query string');
</pre>
<p>Send the query string to the server and return a true value if successful. You must then call <b>read()</b> repeatedly in order to fetch the query result.</p> <h3><b>read()</b></h3>
<p>Read the result from the last query sent to the server and return it as a string. ACE may return the result in pieces, breaking between whole objects. You may need to read repeatedly in order to fetch the entire result. Canonical example:</p>

<pre>  $accessor-&gt;query(&quot;find Sequence D*&quot;);
  die &quot;Got an error &quot;,$accessor-&gt;error() if $accessor-&gt;status == STATUS_ERROR;
  while ($accessor-&gt;status == STATUS_PENDING) {
     $result .= $accessor-&gt;read;
  }
</pre> <h3><b>low_read()</b></h3>
<p>Read whatever data's available, or undef if none. This is only used by the ace.pl replacement for giface/tace.</p> <h3><b>status()</b></h3>
<p>Return the status code from the last operation. Status codes are exported by default when you <b>use</b> Ace.pm. The status codes you may see are:</p>

<pre>  STATUS_WAITING    The server is waiting for a query.
  STATUS_PENDING    A query has been sent and Ace is waiting for
                    you to read() the result.
  STATUS_ERROR      A communications or syntax error has occurred
</pre> <h3><b>error()</b></h3>
<p>May return a more detailed error code supplied by Ace. Error checking is not fully implemented.</p> <h3><b>encore()</b></h3>
<p>This method will return true after you have performed one or more <b>read()</b> operations, and indicates that there is more data to read. <b>encore()</b> is functionally equivalent to:</p>

<pre>   $encore = $accessor-&gt;status == STATUS_PENDING;
</pre>
<p>In fact, this is how it's implemented.</p> <h3><b>auto_save()</b></h3>
<p>Sets or queries the <i>auto_save</i> variable. If true, the &quot;save&quot; command will be issued automatically before the connection to the database is severed. The default is true.</p>
<p>Examples:</p>

<pre>   $accessor-&gt;auto_save(1);
   $flag = $accessor-&gt;auto_save;
</pre> <h2>SEE ALSO</h2>
<p>Ace, Ace::Object, Ace::Iterator, Ace::Model</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@w3.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1997-1998, Lincoln D. Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
