---
title: "Mail::SpamAssassin::Pyzor::Client(3)"
name: "mail-spamassassin-pyzor-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-pyzor-client/"
description: "Mail::SpamAssassin::Pyzor::Client – Pyzor client logic"
---

<p>Mail::SpamAssassin::Pyzor::Client – Pyzor client logic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::SpamAssassin::Pyzor::Client ();
    use Mail::SpamAssassin::Pyzor::Digest ();
    my $client = Mail::SpamAssassin::Pyzor::Client-&gt;new();
    my $digest = Mail::SpamAssassin::Pyzor::Digest::get( $msg );
    my $check_ref = $client-&gt;check($digest);
    die $check_ref-&gt;{'Diag'} if $check_ref-&gt;{'Code'} ne '200';
    my $report_ref = $client-&gt;report($digest);
    die $report_ref-&gt;{'Diag'} if $report_ref-&gt;{'Code'} ne '200';</code></pre><h2>DESCRIPTION</h2>
<p>A bare-bones Pyzor &lt;http://pyzor.org&gt; client that currently only implements the functionality needed for Mail::SpamAssassin.</p> <h2>PROTOCOL DETAILS</h2>
<p>The Pyzor protocol is not a published standard, and there appears to be no meaningful public documentation. What follows is enough information, largely gleaned through forum posts and reverse engineering, to facilitate effective use of this module:</p>
<p>Pyzor is an RPC-oriented, message-based protocol. Each message is a simple dictionary of 7-bit ASCII keys and values. Server responses always include at least the following:</p>
<ul> <li>&quot;Code&quot; - Similar to HTTP status codes; anything besides 200 is an error.</li> <li>&quot;Diag&quot; - Similar to HTTP status reasons: a text description of the status.</li>
</ul>
<p>(NB: There are additional standard response headers that are useful only for the protocol itself and thus are not part of this module's returns.)</p> <h3>Reliability</h3>
<p>Pyzor uses UDP rather than TCP, so no message is guaranteed to reach its destination. A transmission failure can happen in either the request or the response; in either case, a timeout error will result. Such errors are represented as thrown instances of Mail::Pyzor::X::Timeout.</p> <h2>CONSTRUCTOR</h2> <h3>new(%OPTS)</h3>
<p>Create a new pyzor client.</p>
<dl> 
<dt>Input</dt> 
<dd>%OPTS are (all optional):</dd>
</dl> <ul> <li>&quot;server_host&quot; - The pyzor server host to connect to (default is &quot;public.pyzor.org&quot;)</li> <li>&quot;server_port&quot; - The pyzor server port to connect to (default is 24441)</li> <li>&quot;username&quot; - The username to present to the pyzor server (default is &quot;anonymous&quot;)</li> <li>&quot;password&quot; - The password to present to the pyzor server (default is empty)</li> <li>&quot;timeout&quot; - The maximum time, in seconds, to wait for a response from the pyzor server (defeault is 3.5)</li>
</ul> 
<dl> 
<dt>Output</dt> 

</dl> <p>Returns a Mail::SpamAssassin::Pyzor::Client object.</p>  <h2>REQUEST METHODS</h2> <h3>report($digest)</h3>
<p>Report the digest of a spam message to the pyzor server. This function will throw if a messaging failure or timeout happens.</p>
<dl> 
<dt>Input</dt> 

</dl> <dl> 
<dt>$digest &quot;SCALAR&quot;</dt> 
<dd>The message digest to report, as given by Mail::SpamAssassin::Pyzor::Digest::get().</dd>
</dl> 
<dl> 
<dt>Output</dt> 

</dl> <dl> 
<dt>&quot;HASHREF&quot;</dt> 
<dd>Returns a hashref of the standard attributes noted above.</dd>
</dl>  <h3>check($digest)</h3>
<p>Check the digest of a message to see if the pyzor server has a report for it. This function will throw if a messaging failure or timeout happens.</p>
<dl> 
<dt>Input</dt> 

</dl> <dl> 
<dt>$digest &quot;SCALAR&quot;</dt> 
<dd>The message digest to check, as given by Mail::SpamAssassin::Pyzor::Digest::get().</dd>
</dl> 
<dl> 
<dt>Output</dt> 

</dl> <dl> 
<dt>&quot;HASHREF&quot;</dt> 
<dd>Returns a hashref of the standard attributes noted above as well as the following:</dd>
</dl> <ul> <li>&quot;Count&quot; - The number of reports the server has received for the given digest.</li> <li>&quot;WL-Count&quot; - The number of whitelist requests the server has received for the given digest.</li>
</ul>
