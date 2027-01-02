---
title: "Mason::Manual::RequestDispatch(3)"
name: "mason-manual-requestdispatch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-requestdispatch/"
description: "Mason::Manual::RequestDispatch – How request paths get mapped to page components"
---

<p>Mason::Manual::RequestDispatch – How request paths get mapped to page components</p> <h2>DESCRIPTION</h2>
<p>Given the request path</p>

<pre>    /news/sports/hockey
</pre>
<p>Mason searches for the following components in order, setting $m-&gt;path_info as noted.</p>

<pre>    /news/sports/hockey.{mp,mc}
    /news/sports/hockey/index.{mp,mc}
    /news/sports/hockey/dhandler.{mp,mc}
    /news/sports/dhandler.{mp,mc}  # $m-&gt;path_info = hockey
    /news/sports.{mp,mc}           # $m-&gt;path_info = hockey (but see next section)
    /news/dhandler.{mp,mc}         # $m-&gt;path_info = sports/hockey
    /news.{mp,mc}                  # $m-&gt;path_info = sports/hockey (but see next section)
    /dhandler.{mp,mc}              # $m-&gt;path_info = news/sports/hockey
</pre>
<p>where &quot;.{mp,mc}&quot; means either &quot;.mp&quot; (indicating a <i>pure-perl</i> component). or &quot;.mc&quot; (indicating a <i>top-level</i> component).</p>
<p>The following sections describe these elements in more detail.</p> <h3>Autoextended path</h3>
<p>The request path is suffixed with &quot;.mp&quot; and &quot;.mc&quot; to translate it to a component path.</p>

<pre>    /news/sports/hockey.{mp,mc}
</pre> <h3>Index</h3>
<p>An index matches its exact directory, nothing underneath.</p>

<pre>    /news/sports/hockey/index.{mp,mc}
</pre> <h3>Dhandlers</h3>
<p>A dhandler matches its directory as well as anything underneath, setting &quot;$m-&gt;path_info&quot; to the remainder.</p>

<pre>    /news/sports/hockey/dhandler.{mp,mc}
    /news/sports/dhandler.{mp,mc}  # $m-&gt;path_info = hockey
    /news/dhandler.{mp,mc}         # $m-&gt;path_info = sports/hockey
    /dhandler.{mp,mc}              # $m-&gt;path_info = news/sports/hockey
</pre> <h3>Partial paths</h3>
<p>A component can match an initial part of the URL, setting &quot;$m-&gt;path_info&quot; to the remainder:</p>

<pre>    /news/sports.{mp,mc}           # $m-&gt;path_info = hockey
    /news.{mp,mc}                  # $m-&gt;path_info = sports/hockey
</pre>
<p>Since this isn't always desirable behavior, it must be explicitly enabled for the component. Mason will call method &quot;allow_path_info&quot; on the component class, and will only allow the match if it returns true:</p>

<pre>    &lt;%class&gt;
    method allow_path_info { 1 }
    &lt;/%class&gt;
</pre>
<p>The default &quot;allow_path_info&quot; returns false.</p>
<p>&quot;allow_path_info&quot; is not checked on dhandlers, since the whole point of dhandlers is to match partial paths.</p> <h3>Trailing slash</h3>
<p>If the request URL has a trailing slash (ends with &quot;/&quot;), we remove it before the match process begins and add it to the &quot;$m-&gt;path_info&quot;. Components that should match must have &quot;allow_path_info&quot; return true.</p>
<p>For example:</p>

<pre>    ## request URL /news/
    /news/index.{mp,mc}     # $m-&gt;path_info = / if index.{mp,mc} has
                            # allow_path_info =&gt; true
    /news/dhandler.{mp,mc}  # $m-&gt;path_info = /
    /news.{mp,mc}           # $m-&gt;path_info = / if news.{mp,mc} has
                            # allow_path_info =&gt; true
    ## request URL /news/sports/
    /news/sports/index.{mp,mc}     # $m-&gt;path_info = / if index.{mp,mc} has
                                   # allow_path_info =&gt; true
    /news/sports/dhandler.{mp,mc}  # $m-&gt;path_info = /
    /news/sports.{mp,mc}           # $m-&gt;path_info = / if sports.{mp,mc}
                                   # has allow_path_info =&gt; true
    /news/dhandler.{mp,mc}         # $m-&gt;path_info = sports/
    /news.{mp,mc}                  # $m-&gt;path_info = /sports/ if news.{mp,mc}
                                   # has allow_path_info =&gt; true
</pre> <h3>Routes</h3>
<p>It is possible to use route syntax to more elegantly parse &quot;$m-&gt;path_info&quot; for dhandlers and partial paths, e.g.</p>

<pre>    &lt;%class&gt;
    route &quot;{year:[0-9]+}/{month:[0-9]{2}}&quot;;
    &lt;/%class&gt;
</pre>
<p>See Mason::Plugin::RouterSimple.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
