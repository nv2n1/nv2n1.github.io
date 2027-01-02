---
title: "HTTP::OAI::Error(3)"
name: "http-oai-error"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-error/"
description: "HTTP::OAI::Error – Encapsulates OAI error codes"
---

<p>HTTP::OAI::Error – Encapsulates OAI error codes</p> <h2>METHODS</h2>
<dl> 
<dt>$err = new HTTP::OAI::Error(code=&gt;'badArgument',[message=&gt;'An incorrect argument was supplied'])</dt> 
<dd>This constructor method returns a new HTTP::OAI::Error object. <p>If no message is specified, and the code is a valid OAI error code, the appropriate message from the OAI protocol document is the default message.</p> </dd> 
<dt>$code = $err-&gt;code([$code])</dt> 
<dd>Returns and optionally sets the error name.</dd> 
<dt>$msg = $err-&gt;message([$msg])</dt> 
<dd>Returns and optionally sets the error message.</dd>
</dl> <h2>NOTE - noRecordsMatch</h2>
<p>noRecordsMatch, without additional errors, is not treated as an error code. If noRecordsMatch was returned by a repository the HTTP::OAI::Response object will have a verb 'error' and will contain the noRecordsMatch error, however is_success will return true.</p>
<p>e.g.</p>

<pre>        my $r = $ha-&gt;ListIdentifiers(metadataPrefix='oai_dc',from=&gt;'3000-02-02');
        if( $r-&gt;is_success ) {
                print &quot;Successful\n&quot;;
        } else {
                print &quot;Failed\n&quot;;
        }
        print $r-&gt;verb, &quot;\n&quot;;
</pre>
<p>Will print &quot;Successful&quot; followed by &quot;error&quot;.</p>
