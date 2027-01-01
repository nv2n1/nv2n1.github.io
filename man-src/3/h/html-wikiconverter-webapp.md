---
title: "HTML::WikiConverter::WebApp(3)"
name: "html-wikiconverter-webapp"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-wikiconverter-webapp/"
description: "HTML::WikiConverter::WebApp – Web interface to HTML::WikiConverter"
---

<p>HTML::WikiConverter::WebApp – Web interface to HTML::WikiConverter</p> <h2>SYNOPSIS</h2>
<p>Inside the index.cgi instance script (which is included with this distribution):</p><pre><code>  #!/usr/bin/perl
  use HTML::WikiConverter::WebApp;
  
  my %config = (
    template_path =&gt; '/path/to/web/templates',
  );
  HTML::WikiConverter::WebApp-&gt;new( PARAMS =&gt; \%config )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a CGI::Application interface to HTML::WikiConverter and all installed dialect modules.</p>
<p>Refer to the INSTALL file for installation instructions.</p> <h2>QUERY PARAMETERS</h2>
<p>This application accepts a number of query parameters to control its behavior. The most basic is the run mode parameter, &quot;m&quot;. This application can be in one of two run modes: &quot;new&quot; or &quot;convert&quot;. (These correspond to the &quot;new_page()&quot; and &quot;output_page()&quot; methods, respectively.) &quot;new&quot; causes a new page to be displayed, while &quot;convert&quot; displays the results of html-to-wiki conversion.</p>
<p>Additional query parameters can be passed independent of run mode:</p>
<ul> <li>source_type <p>One of &quot;raw_html&quot;, &quot;from_uri&quot;, or &quot;sample_html&quot;.</p> </li> <li>dialect <p>Any installed dialect, eg &quot;MediaWiki&quot;.</p> </li> <li>base_uri <p>Base URL to be used for converting relative links to absolute ones.</p> </li> <li>wiki_uri <p>Template for wiki URLs. When scanning the HTML source, if a URL (as in an &quot;a href&quot; or &quot;img src&quot; attribute value) is found matching this template, it will be treated to a link to a wiki article/image. Consult &quot;ATTRIBUTES&quot; in HTML::WikiConverter for more information.</p> <p>Note that this is a bit less flexible than using the &quot;wiki_uri&quot; attribute directly in HTML::WikiConverter. That attribute allows multiple templates, allows coderefs, and regexps, etc. This option only accepts a single scalar representing a very simple wiki URL template.</p> </li> <li>show_parsed_html <p>If enabled, an additional textarea containing the parsed HTML will be displayed.</p> </li> <li>escape_entities <p>If enabled, unsafe HTML entities (&quot;&lt;&quot;, &quot;&gt;&quot;, and &quot;&amp;&quot;) will be encoded using HTML::Entities.</p> </li> <li>format <p>One of &quot;html&quot; or &quot;xml&quot;. Determines the type of output displayed by this application.</p> </li>
</ul> <h2>METHODS</h2> <h3>setup</h3>
<p>Sets up the app for CGI::Application.</p> <h3>new_page</h3>
<p>Corresponds to the &quot;new&quot; run mode. Returns a blank form. If arguments are available on the CGI query string, these are used as default values for the form fields.</p> <h3>output_page</h3>
<p>Corresponds to the &quot;convert&quot; run mode. Same as &quot;new_page()&quot; but returns the wiki markup for the provided html as well.</p> <h3>load_template</h3>
<p>Loads the specified HTML::Template template.</p> <h3>display_error</h3>
<p>Error-catching method called by CGI::Application if a run mode fails for any reason. Displays a basic form with a styled error message up top.</p> <h2>AUTHOR</h2>
<p>David J. Iberri, &quot;&lt;diberri at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-wikiconverter at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-WikiConverter&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc HTML::WikiConverter::WebApp
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-WikiConverter-WebApp&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-WikiConverter-WebApp&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-WikiConverter-WebApp&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/HTML-WikiConverter-WebApp&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
