---

title: "mktap(1)"
name: "mktap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mktap/"
description: "mktap – create twisted.servers"
---

<p> mktap &#8211; create twisted.servers</p>
<h2>SYNOPSIS</h2>
<p> <code>mktap</code> [<i>options</i>] <i>apptype</i> [<i>application_option</i>]&#8230; </p>
<p> <code>mktap</code> <i>apptype</i> &#8211;help</p>
<h2>DESCRIPTION</h2>
<p> The <code>--help</code> prints out a usage message to standard output.</p>
<dl>
<dt><code>--debug</code>, <code>-d</code></dt>
<dd> Show debug information for plugin loading.</dd>
<dt><code>--progress</code>, <code>-p</code></dt>
<dd> Show progress information for plugin loading.</dd>
<dt><code>--encrypted</code>, <code>-e</code></dt>
<dd> Encrypt file before writing (will make the extension of the resultant file begin with &#8216;e&#8217;).</dd>
<dt><code>--uid</code>, <code>-u</code> <i>&lt;uid&gt;</i></dt>
<dd> Application belongs to this uid, and should run with its permissions.</dd>
<dt><code>--gid</code>, <code>-d</code> <i>&lt;gid&gt;</i></dt>
<dd> Application belongs to this gid, and should run with its permissions.</dd>
<dt><code>--append</code>, <code>-a</code> <i>&lt;file&gt;</i></dt>
<dd> Append given servers to given file, instead of creating a new one. File should be be a tap file.</dd>
<dt><code>--appname</code>, <code>-n</code> <i>&lt;name&gt;</i></dt>
<dd> Use the specified name as the process name when the application is run with <i><a href="/docs/linux/man/1-twistd/">twistd</a>(1)</i>. This option also causes some initialization code to be duplicated when <i><a href="/docs/linux/man/1-twistd/">twistd</a>(1)</i> is run.</dd>
<dt><code>--type</code>, <code>-t</code> <i>&lt;type&gt;</i></dt>
<dd> Specify the output file type. Available types are:</dd>
<dd> pickle &#8211; (default) Output as a python pickle file.<br/>
 xml &#8211; Output as a .tax XML file.<br/>
 source &#8211; Output as a .tas (AOT Python source) file. <i>apptype</i> Can be &#8216;web&#8217;, &#8216;portforward&#8217;, &#8216;toc&#8217;, &#8216;coil&#8217;, &#8216;words&#8217;,</dd></dl>
<h2><code>portforward</code> options</h2>
<dl>
<dt><code>-h</code>, <code>--host</code> <i>&lt;host&gt;</i></dt>
<dd> Proxy connections to <i>&lt;host&gt;</i></dd>
<dt><code>-d</code>, <code>--dest_port</code> <i>&lt;port&gt;</i></dt>
<dd> Proxy connections to <i>&lt;port&gt;</i> on remote host.</dd>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Listen locally on <i>&lt;port&gt;</i></dd></dl>
<h2><code>web</code> options</h2>
<dl>
<dt><code>-u</code>, <code>--user</code></dt>
<dd> Makes a server with ~/public_html and ~/.twistd-web-pb support for users.</dd>
<dt><code>--personal</code></dt>
<dd> Instead of generating a webserver, generate a ResourcePublisher which listens on ~/.twistd-web-pb</dd>
<dt><code>--path</code> <i>&lt;path&gt;</i></dt>
<dd> &lt;path&gt; is either a specific file or a directory to be set as the root of the web server. Use this if you have a directory full of HTML, cgi, php3, epy, or rpy files or any other files that you want to be served up raw.</dd>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> &lt;port&gt; is a number representing which port you want to start the server on.</dd>
<dt><code>-m</code>, <code>--mime_type</code> <i>&lt;mimetype&gt;</i></dt>
<dd> &lt;mimetype&gt; is the default MIME type to use for files in a &#8211;path web server when none can be determined for a particular extension. The default is &#8216;text/html&#8217;.</dd>
<dt><code>--allow_ignore_ext</code></dt>
<dd> Specify whether or not a request for &#8216;foo&#8217; should return &#8216;foo.ext&#8217;. Default is off.</dd>
<dt><code>--ignore-ext</code> <i>.&lt;extension&gt;</i></dt>
<dd> Specify that a request for &#8216;foo&#8217; should return &#8216;foo.<i>&lt;extension&gt;</i>&#8216;.</dd>
<dt><code>-t</code>, <code>--telnet</code> <i>&lt;port&gt;</i></dt>
<dd> Run a telnet server on &lt;port&gt;, for additional configuration later.</dd>
<dt><code>-i</code>, <code>--index</code> <i>&lt;name&gt;</i></dt>
<dd> Use an index name other than &quot;index.html&quot;</dd>
<dt><code>--https</code> <i>&lt;port&gt;</i></dt>
<dd> Port to listen on for Secure HTTP.</dd>
<dt><code>-c</code>, <code>--certificate</code> <i>&lt;filename&gt;</i></dt>
<dd> SSL certificate to use for HTTPS. [default: server.pem]</dd>
<dt><code>-k</code>, <code>--privkey</code> <i>&lt;filename&gt;</i></dt>
<dd> SSL certificate to use for HTTPS. [default: server.pem]</dd>
<dt><code>--processor</code> <i>&lt;ext&gt;=&lt;class name&gt;</i></dt>
<dd> Adds a processor to those file names. (Only usable if after <code>--path)</code></dd>
<dt><code>--resource-script</code> <i>&lt;script name&gt;</i></dt>
<dd> Sets the root as a resource script. This script will be re-evaluated on every request.</dd></dl>
<p> This creates a web.tap file that can be used by twistd. If you specify no arguments, it will be a demo webserver that has the Test class from twisted.web.test in it.</p>
<h2><code>toc</code> options</h2>
<dl>
<dt><code>-p</code> <i>&lt;port&gt;</i></dt>
<dd> &lt;port&gt; is a number representing which port you want to start the server on.</dd></dl>
<h2><code>mail</code> options</h2>
<dl>
<dt><code>-r</code>, <code>--relay</code> <i>&lt;ip&gt;,&lt;port&gt;=&lt;queue directory&gt;</i></dt>
<dd> Relay mail to all unknown domains through given IP and port, using queue directory as temporary place to place files.</dd>
<dt><code>-d</code>, <code>--domain</code> <i>&lt;domain&gt;</i>=<i>&lt;path&gt;</i></dt>
<dd> generate an SMTP/POP3 virtual maildir domain named &quot;domain&quot; which saves to &quot;path&quot;</dd>
<dt><code>-u</code>, <code>--username</code> <i>&lt;name&gt;</i>=<i>&lt;password&gt;</i></dt>
<dd> add a user/password to the last specified domains</dd>
<dt><code>-b</code>, <code>--bounce_to_postmaster</code></dt>
<dd> undelivered mails are sent to the postmaster, instead of being rejected.</dd>
<dt><code>-p</code>, <code>--pop</code> <i>&lt;port&gt;</i></dt>
<dd> &lt;port&gt; is a number representing which port you want to start the pop3 server on.</dd>
<dt><code>-s</code>, <code>--smtp</code> <i>&lt;port&gt;</i></dt>
<dd> &lt;port&gt; is a number representing which port you want to start the smtp server on.</dd></dl>
<p> This creates a mail.tap file that can be used by <a href="/docs/linux/man/1-twistd/">twistd</a>(1)</p>
<h2><code>telnet</code> options</h2>
<dl>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Run the telnet server on &lt;port&gt;</dd>
<dt><code>-u</code>, <code>--username</code> <i>&lt;name&gt;</i></dt>
<dd> set the username to &lt;name&gt;</dd>
<dt><code>-w</code>, <code>--password</code> <i>&lt;password&gt;</i></dt>
<dd> set the password to &lt;password&gt;</dd></dl>
<h2><code>socks</code> options</h2>
<dl>
<dt><code>-i</code>, <code>--interface</code> <i>&lt;interface&gt;</i></dt>
<dd> Listen on interface &lt;interface&gt;</dd>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Run the SOCKSv4 server on &lt;port&gt;</dd>
<dt><code>-l</code>, <code>--log</code> <i>&lt;filename&gt;</i></dt>
<dd> log connection data to &lt;filename&gt;</dd></dl>
<h2><code>ftp</code> options</h2>
<dl>
<dt><code>-a</code>, <code>--anonymous</code></dt>
<dd> Allow anonymous logins</dd>
<dt><code>-3</code>, <code>--thirdparty</code></dt>
<dd> Allow third party connections</dd>
<dt><code>--otp</code></dt>
<dd> Use one time passwords (OTP)</dd>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Run the FTP server on &lt;port&gt;</dd>
<dt><code>-r</code>, <code>--root</code> <i>&lt;path&gt;</i></dt>
<dd> Define the local root of the FTP server</dd>
<dt><code>--anonymoususer</code> <i>&lt;username&gt;</i></dt>
<dd> Define the the name of the anonymous user</dd></dl>
<h2><code>manhole</code> options</h2>
<dl>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Run the manhole server on &lt;port&gt;</dd>
<dt><code>-u</code>, <code>--user</code> <i>&lt;name&gt;</i></dt>
<dd> set the username to &lt;name&gt;</dd>
<dt><code>-w</code>, <code>--password</code> <i>&lt;password&gt;</i></dt>
<dd> set the password to &lt;password&gt;</dd></dl>
<h2><code>words</code> options</h2>
<dl>
<dt><code>-p</code>, <code>--port</code> <i>&lt;port&gt;</i></dt>
<dd> Run the Words server on &lt;port&gt;</dd>
<dt><code>-i</code>, <code>--irc</code> <i>&lt;port&gt;</i></dt>
<dd> Run IRC server on port &lt;port&gt;</dd>
<dt><code>-w</code>, <code>--web</code> <i>&lt;port&gt;</i></dt>
<dd> Run web server on port &lt;port&gt;</dd></dl>
<h2>AUTHOR</h2>
<p> Written by Moshe Zadka, based on mktap&#8217;s help messages</p>
<h2>REPORTING BUGS</h2>
<p> To report a bug, visit <i><a rel="nofollow" href="http://twistedmatrix.com/bugs/">http://twistedmatrix.com/bugs/</a></i></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2000-2008 Twisted Matrix Laboratories.<br/>
 This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-twistd/">twistd</a>(1) </p>
