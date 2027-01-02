---
title: "HTTP::Async::Polite(3)"
name: "http-async-polite"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-async-polite/"
description: "HTTP::Async::Polite – politely process multiple HTTP requests"
---

<p>HTTP::Async::Polite – politely process multiple HTTP requests</p> <h2>SYNOPSIS</h2>
<pre><code>See HTTP::Async - the usage is unchanged.</code></pre><h2>DESCRIPTION</h2>
<p>This HTTP::Async module allows you to have many requests going on at once. This can be very rude if you are fetching several pages from the same domain. This module add limits to the number of simultaneous requests to a given domain and adds an interval between the requests.</p>
<p>In all other ways it is identical in use to the original HTTP::Async.</p> <h2>NEW METHODS</h2> <h3>send_interval</h3>
<p>Getter and setter for the &quot;send_interval&quot; - the time in seconds to leave between each request for a given domain. By default this is set to 5 seconds.</p> <h2>OVERLOADED METHODS</h2>
<p>These methods are overloaded but otherwise work exactly as the original methods did. The docs here just describe what they do differently.</p> <h3>new</h3>
<p>Sets the &quot;send_interval&quot; value to the default of 5 seconds.</p> <h3>add_with_opts</h3>
<p>Adds the request to the correct queue depending on the domain.</p> <h3>to_send_count</h3>
<p>Returns the number of requests waiting to be sent. This is the number in the actual queue plus the number in each domain specific queue.</p> <h2>SEE ALSO</h2>
<p>HTTP::Async - the module that this one is based on.</p> <h2>AUTHOR</h2>
<p>Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;.</p>
<p>&lt;http://www.ecclestoad.co.uk/&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006, Edmund von der Burg &quot;&lt;evdb@ecclestoad.co.uk&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
