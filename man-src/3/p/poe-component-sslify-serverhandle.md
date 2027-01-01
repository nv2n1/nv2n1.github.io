---
title: "POE::Component::SSLify::ServerHandle(3)"
name: "poe-component-sslify-serverhandle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-sslify-serverhandle/"
description: "POE::Component::SSLify::ServerHandle – Server-side handle for SSLify"
---

<p>POE::Component::SSLify::ServerHandle – Server-side handle for SSLify</p> <h2>VERSION</h2>
<pre>  This document describes v1.012 of POE::Component::SSLify::ServerHandle - released November 14, 2014 as part of POE-Component-SSLify.
</pre> <h2>DESCRIPTION</h2>
<pre>        This is a subclass of Net::SSLeay::Handle because their read() and sysread()
        does not cooperate well with POE. They block until length bytes are read from the
        socket, and that is BAD in the world of POE...
        This subclass behaves exactly the same, except that it doesn't block :)
</pre> <h3>DIFFERENCES</h3>
<pre>        This subclass doesn't know what to do with PRINT/READLINE, as they usually are not used in POE::Wheel operations...
</pre> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>POE::Component::SSLify</dd>
</dl> <h2>AUTHOR</h2>
<p>Apocalypse &lt;APOCAL@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Apocalypse.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE PROGRAM &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM IS WITH YOU. SHOULD THE PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MODIFIES AND/OR CONVEYS THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER PROGRAMS), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
