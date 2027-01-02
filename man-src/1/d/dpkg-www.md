---
title: "dpkg-www(1)"
name: "dpkg-www"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-www/"
description: "dpkg-www – program to remotely open a WWW Debian package browser"
---

<p>dpkg-www – program to remotely open a WWW Debian package browser</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-www [-s|--stdout] [-h|--host host] [query]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-www</b> is used to remotely control a web browser and open a dpkg URL on the localhost from an interactive shell or script.</p>
<p>If the command is invoked while running under the X Window System the script will try to find an installed X browser to open the specified URL. If not running under X, it will try to use a text browser instead.</p>
<p>If one of the known browsers is found and there is an instance already running it will be asked to open the dpkg URL on localhost with the optional <i>query</i> supplied on the command line. If there is no browser running, it will start automatically a new one.</p>
<p>The functionality provided by this program is identical to running a web browser with the <b>-remote openURL(http://localhost/cgi-bin/dpkg)</b> argument or opening the same URL from within the browser.</p>
<p><b>dpkg-www-installer</b>(8) is a helper application which can configured in the WWW browser for web installation. It should never be invoked directly by the user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--stdout</b></dt> 
<dd>Redirect output to stdout. Requires one of the text browsers (elinks, links2, links or w3m) installed.</dd> 
<dt><b>-h</b>, <b>--host</b> <i>host</i></dt> 
<dd>Send the query to a remote host, where <b>dpkg-www</b> must be installed.</dd> 
<dt><i>query</i></dt> 
<dd>Specifies an optional package name, an absolute pathname or a query argument which is passed to the dpkg cgi-bin. See <b>dpkg-www</b>(8) for more information about the use of the CGI.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dpkg-www.conf</i></dt> 
 
<dt><i>~/.dpkg-www</i></dt> 
<dd>Configuration files for <b>dpkg-www</b>. It is not necessary for these files to exist, there are sensible defaults for everything, but you can specify your preferred www browser with the <b>DPKG_WWW_BROWSER</b> variable, for example <b>DPKG_WWW_BROWSER=firefox</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>dpkg-www</b></dt> 
<dd>This would open a dpkg URL on localhost listing all the installed packages.</dd> 
<dt><b>dpkg-www bash</b></dt> 
<dd>This would open a dpkg URL asking info on the bash package.</dd> 
<dt><b>dpkg-www -h pisolo bash</b></dt> 
<dd>This would open a dpkg URL asking info on the bash package on host <i>pisolo</i>.</dd> 
<dt><b>dpkg-www 'dpkg*'</b></dt> 
<dd>This would open a dpkg URL listing all packages matching <i>dpkg*</i>.</dd> 
<dt><b>dpkg-www /bin/bash</b></dt> 
<dd>This would open a dpkg URL asking info on the package(s) owning the file <i>/bin/bash</i>.</dd> 
<dt><b>dpkg-www depends=coreutils</b></dt> 
<dd>This would open a dpkg URL listing all packages depending on <i>coreutils</i>.</dd> 
<dt><b>dpkg-www --stdout depends=awk | grep ^ii</b></dt> 
<dd>This would list on stdout all packages depending on <i>awk</i> and <i>grep</i> all lines of installed packages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b>dpkg-www</b>(8).</p>
