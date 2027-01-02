---
title: "HTTP::Exception::3XX(3)"
name: "http-exception-3xx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-exception-3xx/"
description: "HTTP::Exception::3XX – Base Class for 3XX (redirect) Exceptions"
---

<p>HTTP::Exception::3XX – Base Class for 3XX (redirect) Exceptions</p> <h2>VERSION</h2>
<p>version 0.04007</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Exception;
    # all are exactly the same
    HTTP::Exception-&gt;throw(301, location =&gt; 'google.com');
    HTTP::Exception::301-&gt;throw(location =&gt; 'google.com');
    HTTP::Exception::MOVED_PERMANENTLY-&gt;throw(location =&gt; 'google.com');
    # and in your favourite Webframework
    eval { ... }
    if (my $e = HTTP::Exception::301-&gt;caught) {
        my $self-&gt;req-&gt;redirect($e-&gt;location);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This package is the base class for all 3XX (redirect) Exceptions. This makes adding features for a range of exceptions easier.</p>
<p>DON'T USE THIS PACKAGE DIRECTLY. 'use HTTP::Exception' does this for you.</p> <h2>ADDITIONAL FIELDS</h2>
<p>Fields, that 3XX-Exceptions provide over HTTP::Exceptions.</p> <h3>location</h3>
<p>Indicates, where the browser is being redirected to.</p> <h2>AUTHOR</h2>
<p>Thomas Mueller, &quot;&lt;tmueller at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-http-exception at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTTP-Exception&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTTP::Exception::Base
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTTP-Exception&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTTP-Exception&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTTP-Exception&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/HTTP-Exception&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Thomas Mueller.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
