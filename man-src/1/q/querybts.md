---
title: "querybts(1)"
name: "querybts"
section: "1"
letter: "q"
url: "/docs/linux/man/1-querybts/"
description: "querybts – view outstanding bug reports on a debbugs server"
---

<p>querybts – view outstanding bug reports on a debbugs server</p> <h2>SYNOPSIS</h2>
<pre><code>querybts [options] &lt;package | number [number2]...&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>querybts</b> is designed to provide a convenient and easy-to-use interface to the Debbugs bug tracking system, as used by Debian and several other projects. You can specify a package name or one or more report numbers.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`<b>--</b>'). A summary of options are included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of <b>querybts</b> and exit.</dd> 
<dt><b>-A, --archive</b></dt> 
<dd>Browse archived bugs instead of current reports. Debbugs servers clear out closed reports after 28 days and place them in a separate archive; this option allows those older, resolved reports to be viewed (at least for servers that maintain an archive).</dd> 
<dt><b>-B SYSTEM, --bts=SYSTEM</b></dt> 
<dd>Instead of the Debian bug server, use the server specified by <b>SYSTEM</b>. Valid options are <b>default</b> and <b>debian</b> but check <b>--help</b> for an updated list.</dd> 
<dt><b>-b, --buglist</b></dt> 
<dd>Display a bugs list for the given package.</dd> 
<dt><b>--latest-first</b></dt> 
<dd>Display the bug reports list sorted and with the latest reports at the top.</dd> 
<dt><b>--mbox-reader-cmd=MBOX_READER_CMD</b></dt> 
<dd>Specify a command to open the bug reports mbox file. You can use <b>%s</b> to substitute the mbox file to be used, and <b>%%</b> to insert a literal percent sign. If no <b>%s</b> is specified, the mbox file name is supplied at the end of the argument list.</dd> 
<dt><b>-m, --mbox</b></dt> 
<dd>Retrieve the given bug number(s) or package name(s) as a mailbox file, instead of viewing it. It will be dumped to standard output.</dd> 
<dt><b>--proxy=PROXY, --http_proxy=PROXY</b></dt> 
<dd>Specify the WWW proxy server to use to handle the queries to the bug tracking system. You should only need this parameter if you are behind a firewall.</dd> 
<dt><b>-s, --source</b></dt> 
<dd>Query on source packages, rather than binary packages.</dd> 
<dt><b>--timeout=SECONDS</b></dt> 
<dd>Specify the network timeout, the number of seconds to wait for a resource to respond. If nothing is specified, a default timeout of 1 minute is selected. <p>In case of a network error, there are chances it's due to a too low timeout: try passing the --timeout option with a higher value than default.</p> </dd> 
<dt><b>-u INTERFACE, --ui=INTERFACE, --interface=INTERFACE</b></dt> 
<dd>Specify the user interface to use. Valid options are <b>text</b>, <b>urwid</b>, <b>gtk</b>; default is taken from the reportbug configuration files.</dd> 
<dt><b>-w, --web</b></dt> 
<dd>Launch a web browser to view bug reports, instead of using the internal interface. This will also allow you to see the whole discussion about a particular bug at once, instead of one message at a time as <b>querybts</b> would do. (Only the first bug number on the command line will be opened.)</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p><b>querybts</b> supports a simple run control file syntax. Commands are read from <b>/etc/reportbug.conf</b> and <b>$HOME/.reportbugrc</b> with commands in the latter overriding those in the former.</p>
<p>Commands are not case sensitive, and currently take 0 or 1 argument; arguments containing whitespace must be enclosed in quotes.</p>
<p>Any line starting with # is taken to be a comment and will be ignored.</p>
<p>Generally, options corresponding to the long options for <b>querybts</b> are supported, without leading <b>--</b> sequences. See the default <b>/etc/reportbug.conf</b> for all acceptable options and <b>reportbug.conf(5)</b> for all acceptable options and detailed information.</p>
<p>Options only supported by <b>reportbug</b> will be silently ignored.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>http_proxy</b></dt> 
<dd>Provides the address of a proxy server to handle the BTS query. This should be a valid <b>http</b> URL for a proxy server, including any required port number (simply specifying a hostname, or omitting a port other than 80, WILL NOT WORK).</dd>
</dl> <h2>SEE ALSO</h2>
<p>reportbug(1), reportbug.conf(5), <a href="/docs/linux/man/1-bts/">bts</a>(1)</p> <h2>AUTHOR</h2>
<p>Chris Lawrence &lt;lawrencc@debian.org&gt;, Sandro Tosi &lt;morph@debian.org&gt;.</p>
