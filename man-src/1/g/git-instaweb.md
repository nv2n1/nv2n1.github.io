---

title: "git-instaweb(1)"
name: "git-instaweb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-instaweb/"
description: "git-instaweb – Instantly browse your working repository in gitweb"
---

<p>git-instaweb – Instantly browse your working repository in gitweb</p> <h2>SYNOPSIS</h2>
<pre><code>git instaweb [--local] [--httpd=&lt;httpd&gt;] [--port=&lt;port&gt;]
               [--browser=&lt;browser&gt;]
git instaweb [--start] [--stop] [--restart]</code></pre><h2>DESCRIPTION</h2>
<p>A simple script to set up <b>gitweb</b> and a web server for browsing the local repository.</p> <h2>OPTIONS</h2>
<p>-l, --local</p>
<p>Only bind the web server to the local IP (127.0.0.1).</p>
<p>-d, --httpd</p>
<p>The HTTP daemon command-line that will be executed. Command-line options may be specified here, and the configuration file will be added at the end of the command-line. Currently apache2, lighttpd, mongoose, plackup, python and webrick are supported. (Default: lighttpd)</p>
<p>-m, --module-path</p>
<p>The module path (only needed if httpd is Apache). (Default: /usr/lib/apache2/modules)</p>
<p>-p, --port</p>
<p>The port number to bind the httpd to. (Default: 1234)</p>
<p>-b, --browser</p>
<p>The web browser that should be used to view the gitweb page. This will be passed to the <i>git web--browse</i> helper script along with the URL of the gitweb instance. See <b>git-web--browse</b>(1) for more information about this. If the script fails, the URL will be printed to stdout.</p>
<p>start, --start</p>
<p>Start the httpd instance and exit. Regenerate configuration files as necessary for spawning a new instance.</p>
<p>stop, --stop</p>
<p>Stop the httpd instance and exit. This does not generate any of the configuration files for spawning a new instance, nor does it close the browser.</p>
<p>restart, --restart</p>
<p>Restart the httpd instance and exit. Regenerate configuration files as necessary for spawning a new instance.</p> <h2>CONFIGURATION</h2>
<p>You may specify configuration in your .git/config</p>
 <pre>[instaweb]
        local = true
        httpd = apache2 -f
        port = 4321
        browser = konqueror
        modulePath = /usr/lib/apache2/modules</pre> 
<p>If the configuration variable <b>instaweb.browser</b> is not set, <b>web.browser</b> will be used instead if it is defined. See <b>git-web--browse</b>(1) for more information about this.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gitweb/">gitweb</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
