---
title: "Data::Printer::Filter::Web(3)"
name: "data-printer-filter-web"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter-web/"
description: "Data::Printer::Filter::Web – pretty-printing of HTTP/JSON/LWP/Plack/Dancer/Catalyst/Mojo..."
---

<p>Data::Printer::Filter::Web – pretty-printing of HTTP/JSON/LWP/Plack/Dancer/Catalyst/Mojo...</p> <h2>SYNOPSIS</h2>
<p>In your ".dataprinter" file:</p><pre><code>    filters = Web</code></pre><p>You may also customize the look and feel with the following options (defaults shown):</p><pre><code>    filter_web.show_class_name          = 0
    filter_web.expand_headers           = 1
    filter_web.show_redirect            = 1
    filter_web.show_request_in_response = 0
    # you can even customize your themes:
    colors.filter_web_json_true         = #ccffcc
    colors.filter_web_json_false        = #ffcccc
    colors.filter_web_cookie            = #0b3e21
    colors.filter_web_method            = #fefe33
    colors.filter_web_uri               = $fefe88
    colors.filter_web_response_success  = #fefe33
    colors.filter_web_response_info     = #fefe33
    colors.filter_web_response_redirect = #fefe33
    colors.filter_web_response_error    = #fefe33</code></pre><h2>DESCRIPTION</h2>
<p>This is a filter plugin for Data::Printer. It filters through several web-related objects and display their content in a (hopefully!) more useful way than a regular dump.</p> <h2>PARSED MODULES</h2> <h3>JSON</h3>
<p>Because Perl has no &quot;true&quot; or &quot;false&quot; tokens, many JSON parsers implement boolean objects to represent those. With this filter, you'll get &quot;true&quot; and &quot;false&quot; (which is what probably you want to see) instead of an object dump on those booleans. This module filters through the following modules:</p>
<p>&quot;JSON::PP&quot;, &quot;JSON::XS&quot;, &quot;JSON&quot;, &quot;JSON::MaybeXS&quot;, &quot;Cpanel::JSON::XS&quot;, &quot;JSON&quot;, &quot;JSON::SL&quot;, &quot;Pegex::JSON&quot;, &quot;JSON::Tiny&quot;, &quot;JSON::Any&quot;, &quot;JSON::DWIW&quot; and &quot;Mojo::JSON&quot;.</p>
<p>Also, if you use &quot;JSON::Typist&quot; to parse your JSON strings, a Data::Printer dump using this filter will always properly print numbers as numbers and strings as strings.</p> <h3>COOKIES</h3>
<p>This filter is able to handle cookies from &quot;Dancer&quot;/&quot;Dancer2&quot; and &quot;Mojolicious&quot; frameworks. Other frameworks like &quot;Catalyst&quot; rely on &quot;HTTP::CookieJar&quot; and &quot;HTTP::Cookies&quot;, which simply store them in a hash, not an object.</p> <h3>HTTP REQUEST/RESPONSE</h3>
<p>&quot;HTTP::Request&quot; and &quot;HTTP::Response&quot; objects are filtered to display headers and content. These are returned by LWP::UserAgent, WWW::Mechanize and many others.</p>
<p>If the response comes from chained redirects (that the source HTTP::Response object knows about), this filter will show you the entire redirect chain above the actual object. You may disable this by changing the &quot;filter_web.show_redirect&quot; option.</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
