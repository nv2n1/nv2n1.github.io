---
title: "yaz-url(1)"
name: "yaz-url"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-url/"
description: "yaz-url – YAZ URL fetch utility"
---

<p>yaz-url – YAZ URL fetch utility</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-url [-H name:value] [-m method] [-O fname] [-p fname] [-R num] [-u user/password] [-v] [-x proxy] [url...]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-url</b> is utility to get web content. It is very limited in functionality compared to programs such as curl, wget.</p>
<p>The options must precede the URL given on the command line, to take effect.</p>
<p>Fetched HTTP content is written to stdout, unless option -O is given.</p> <h2>OPTIONS</h2>
<p>-H <i>name:value</i></p>
<p>Specifies HTTP header content with name and value. This option can be given multiple times (for different names, of course).</p>
<p>-m <i>method</i></p>
<p>Specifies the HTTP method to be used for the next URL. Default is method &quot;GET&quot;. However, option -p sets it to &quot;POST&quot;.</p>
<p>-O <i>fname</i></p>
<p>Sets output filename for HTTP content.</p>
<p>-p <i>fname</i></p>
<p>Sets a file to be POSTed in the following URL.</p>
<p>-R <i>num</i></p>
<p>Sets maximum number of HTTP redirects to be followed. A value of zero disables follow of HTTP redirects.</p>
<p>-u <i>user/password</i></p>
<p>Specifies a user and a password to be used in HTTP basic authentication in the following URL fetch. The user and password must be separated by a slash (thus it is not possible to specify a user with a slash in it).</p>
<p>-v</p>
<p>Makes yaz-url dump each HTTP request/response to stdout.</p>
<p>-x <i>proxy</i></p>
<p>Specifies a proxy to be used for URL fetch.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
