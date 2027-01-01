---
title: "Template::Plugin::URL(3)"
name: "template-plugin-url"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-url/"
description: "Template::Plugin::URL – Plugin to construct complex URLs"
---

<p>Template::Plugin::URL – Plugin to construct complex URLs</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE url('/cgi-bin/foo.pl') %]
    [% url(debug = 1, id = 123) %]
       # ==&gt; /cgi/bin/foo.pl?debug=1&amp;amp;id=123
    [% USE mycgi = url('/cgi-bin/bar.pl', mode='browse', debug=1) %]
    [% mycgi %]
       # ==&gt; /cgi/bin/bar.pl?mode=browse&amp;amp;debug=1
    [% mycgi(mode='submit') %]
       # ==&gt; /cgi/bin/bar.pl?mode=submit&amp;amp;debug=1
    [% mycgi(debug='d2 p0', id='D4-2k[4]') %]
       # ==&gt; /cgi-bin/bar.pl?mode=browse&amp;amp;debug=d2%20p0&amp;amp;id=D4-2k%5B4%5D</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;URL&quot; plugin can be used to construct complex URLs from a base stem and a hash array of additional query parameters.</p>
<p>The constructor should be passed a base URL and optionally, a hash array reference of default parameters and values. Used from with a template, it would look something like the following:</p>

<pre>    [% USE url('http://www.somewhere.com/cgi-bin/foo.pl') %]
    [% USE url('/cgi-bin/bar.pl', mode='browse') %]
    [% USE url('/cgi-bin/baz.pl', mode='browse', debug=1) %]
</pre>
<p>When the plugin is then called without any arguments, the default base and parameters are returned as a formatted query string.</p>

<pre>    [% url %]
</pre>
<p>For the above three examples, these will produce the following outputs:</p>

<pre>    http://www.somewhere.com/cgi-bin/foo.pl
    /cgi-bin/bar.pl?mode=browse
    /cgi-bin/baz.pl?mode=browse&amp;amp;debug=1
</pre>
<p>Note that additional parameters are separated by '&quot;&amp;amp;&quot;' rather than simply '&quot;&amp;&quot;'. This is the correct behaviour for HTML pages but is, unfortunately, incorrect when creating URLs that do not need to be encoded safely for HTML. This is likely to be corrected in a future version of the plugin (most probably with TT3). In the mean time, you can set $Template::Plugin::URL::JOINT to &quot;&amp;&quot; to get the correct behaviour.</p>
<p>Additional parameters may be also be specified to the URL:</p>

<pre>    [% url(mode='submit', id='wiz') %]
</pre>
<p>Which, for the same three examples, produces:</p>

<pre>    http://www.somewhere.com/cgi-bin/foo.pl?mode=submit&amp;amp;id=wiz
    /cgi-bin/bar.pl?mode=browse&amp;amp;id=wiz
    /cgi-bin/baz.pl?mode=browse&amp;amp;debug=1&amp;amp;id=wiz
</pre>
<p>A new base URL may also be specified as the first option:</p>

<pre>    [% url('/cgi-bin/waz.pl', test=1) %]
</pre>
<p>producing</p>

<pre>    /cgi-bin/waz.pl?test=1
    /cgi-bin/waz.pl?mode=browse&amp;amp;test=1
    /cgi-bin/waz.pl?mode=browse&amp;amp;debug=1&amp;amp;test=1
</pre>
<p>The ordering of the parameters is non-deterministic due to fact that Perl's hashes themselves are unordered. This isn't a problem as the ordering of CGI parameters is insignificant (to the best of my knowledge). All values will be properly escaped thanks to some code borrowed from Lincoln Stein's &quot;CGI&quot; module. e.g.</p>

<pre>    [% USE url('/cgi-bin/woz.pl') %]
    [% url(name=&quot;Elrich von Benjy d'Weiro&quot;) %]
</pre>
<p>Here the space and &quot;&quot;'&quot;&quot; single quote characters are escaped in the output:</p>

<pre>    /cgi-bin/woz.pl?name=Elrich%20von%20Benjy%20d%27Weiro
</pre>
<p>An alternate name may be provided for the plugin at construction time as per regular Template Toolkit syntax.</p>

<pre>    [% USE mycgi = url('cgi-bin/min.pl') %]
    [% mycgi(debug=1) %]
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
