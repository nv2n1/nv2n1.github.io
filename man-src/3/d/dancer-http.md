---
title: "Dancer::HTTP(3)"
name: "dancer-http"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-http/"
description: "Dancer::HTTP – helper for rendering HTTP status codes for Dancer"
---

<p>Dancer::HTTP – helper for rendering HTTP status codes for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Helper for rendering HTTP status codes for Dancer</p> <h2>METHODS</h2> <h3>status( $status )</h3>
<p>Returns the numerical status of $status.</p>

<pre>    # all three are equivalent, and will return '405'
    $x = Dancer::HTTP-&gt;status( 405 );
    $x = Dancer::HTTP-&gt;status( 'Method Not Allowed' );
    $x = Dancer::HTTP-&gt;status( 'method_not_allowed' );
</pre> <h3>codes</h3>
<p>Returns a hashref of all HTTP status known to &quot;Dancer&quot;. The keys are the numerical statuses and the values their string equivalents.</p>

<pre>    print Dancer::HTTP-&gt;codes-&gt;{404}; # prints 'File Not Found'
</pre> <h2>HTTP CODES</h2>
<p>The following codes/aliases are understood by any <b>status()</b> call made from a Dancer script. The aliases can be used as-is (e.g., <i>Moved</i> <i>Permanently</i>), or as lower-case string with all non-alphanumerical characters changed to underscores (e.g., <i>moved_permanently</i>).</p>

<pre>    get '/user/:user' =&gt; sub {
        my $user = find_user( param('user') );
        unless ( $user ) {
            status 404;
            # or could be
            status 'not_found';
            # or even
            status 'Not Found';
        }
        ...
    };
</pre> <h3>Processed Codes</h3>
<dl> 
<dt>200 - OK</dt> 
 
<dt>201 - Created</dt> 
 
<dt>202 - Accepted</dt> 
 
<dt>204 - No Content</dt> 
 
<dt>205 - Reset Content</dt> 
 
<dt>206 - Partial Content</dt> 

</dl> <h3>Redirections</h3>
<dl> 
<dt>301 - Moved Permanently</dt> 
 
<dt>302 - Found</dt> 
 
<dt>304 - Not Modified</dt> 
 
<dt>306 - Switch Proxy</dt> 

</dl> <h3>Problem with request</h3>
<dl> 
<dt>400 - Bad Request</dt> 
 
<dt>401 - Unauthorized</dt> 
 
<dt>402 - Payment Required</dt> 
 
<dt>403 - Forbidden</dt> 
 
<dt>404 - Not Found</dt> 
 
<dt>405 - Method Not Allowed</dt> 
 
<dt>406 - Not Acceptable</dt> 
 
<dt>407 - Proxy Authentication Required</dt> 
 
<dt>408 - Request Timeout</dt> 
 
<dt>409 - Conflict</dt> 
 
<dt>410 - Gone</dt> 
 
<dt>411 - Length Required</dt> 
 
<dt>412 - Precondition Failed</dt> 
 
<dt>413 - Request Entity Too Large</dt> 
 
<dt>414 - Request-URI Too Long</dt> 
 
<dt>415 - Unsupported Media Type</dt> 
 
<dt>416 - Requested Range Not Satisfiable</dt> 
 
<dt>417 - Expectation Failed</dt> 

</dl> <h3>Problem with server</h3>
<dl> 
<dt>500 - Internal Server Error</dt> 
<dd>Also aliases as 'error'.</dd> 
<dt>501 - Not Implemented</dt> 
 
<dt>502 - Bad Gateway</dt> 
 
<dt>503 - Service Unavailable</dt> 
 
<dt>504 - Gateway Timeout</dt> 
 
<dt>505 - HTTP Version Not Supported</dt> 

</dl> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@cpan.org&gt;</p> <h2>SOURCE CODE</h2>
<p>The source code for this module is hosted on GitHub &lt;https://github.com/PerlDancer/Dancer&gt;</p> <h2>LICENSE</h2>
<p>This module is free software and is published under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
