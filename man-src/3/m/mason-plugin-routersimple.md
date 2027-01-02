---
title: "Mason::Plugin::RouterSimple(3)"
name: "mason-plugin-routersimple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-routersimple/"
description: "Mason::Plugin::RouterSimple – Specify routes for page components"
---

<p>Mason::Plugin::RouterSimple – Specify routes for page components</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<p>In a top-level component '/archives.mc':</p><pre><code>    &lt;%class&gt;
    route ":section/{year:[0-9]{4}}/{month:[0-9]{2}}";
    &lt;/%class&gt;
    Archives for &lt;b&gt;&lt;% $.section %&gt;&lt;/b&gt;
    For the month of &lt;% $.month %&gt;/&lt;% $.year %&gt;</code></pre><p>then "/archives/news/2010/02" outputs</p><pre><code>    Archives for &lt;b&gt;news&lt;/b&gt;
    For the month of 2010/02</code></pre><h2>DESCRIPTION</h2>
<p>See Mason::Manual::RequestDispatch for background on how request paths get mapped to page components.</p>
<p>This plugin allows you to parse &quot;$m-&gt;path_info&quot; (the remainder of the top-level path) using Router::Simple routes.</p>
<p>It can be used whenever &quot;$m-&gt;path_info&quot; is set, i.e. with a dhandler or with a partial path.</p>
<p>Use the &quot;route&quot; keyword to declare routes in a &lt;%class&gt; block. Like Router::Simple::connect, &quot;route&quot; takes a string/regex pattern and a destination hashref; the latter defaults to &quot;{}&quot; if omitted. e.g.</p>

<pre>    &lt;%class&gt;
    route &quot;wiki/:page&quot;, { action =&gt; &quot;wiki&quot; };
    route &quot;download/*.*&quot;, { action =&gt; &quot;download&quot; };
    route &quot;blog/{year:[0-9]+}/{month:[0-9]{2}}&quot;;
    &lt;/%class&gt;
</pre>
<p>This plugin overrides the default allow_path_info to return true for any component that declares at least one route. For components that do not declare a route, you will need to override &quot;allow_path_info&quot; as usual.</p>
<p>Any named captured arguments, including &quot;splat&quot;, are placed in component attributes, which are automatically declared (as standard read-write attributes) if you do not otherwise declare them.</p>
<p>If you specify more than one route in a component, they will be tried in turn, with the first matching route taking precedence.</p>
<p>If none of the routes match, the request will be declined; in a web context this generally means a 404.</p>
<p>e.g. Given the route declarations above in a component named '/site.mc',</p>
<ul> <li>The URL &quot;/site/wiki/HomePage&quot; will set &quot;$.action = &quot;wiki&quot;&quot; and &quot;$.page = &quot;HomePage&quot;&quot;.</li> <li>The URL &quot;/site/download/ping.mp3&quot; will set &quot;$.action = &quot;download&quot;&quot; and &quot;$.splat = ['ping', 'mp3']&quot;.</li> <li>The URL &quot;/site/blog/2010/02&quot; will set &quot;$.year = &quot;2010&quot;&quot; and &quot;$.month = &quot;02&quot;&quot;.</li> <li>The URLs &quot;/site/other&quot; and &quot;/site/blog/10/02&quot; will result in a decline/404.</li>
</ul> <h2>SUPPORT</h2>
<p>The mailing list for Mason and Mason plugins is mason-users@lists.sourceforge.net. You must be subscribed to send a message. To subscribe, visit &lt;https://lists.sourceforge.net/lists/listinfo/mason-users&gt;.</p>
<p>You can also visit us at &quot;#mason&quot; on &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=Mason-Plugin-RouterSimple
    bug-mason-plugin-routersimple@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-mason-plugin-routersimple
    git clone git://github.com/jonswar/perl-mason-plugin-routersimple.git
</pre> <h2>SEE ALSO</h2>
<p>Mason, Router::Simple</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
