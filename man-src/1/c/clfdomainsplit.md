---
title: "clfdomainsplit(1)"
name: "clfdomainsplit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clfdomainsplit/"
description: "clfdomainsplit – split Common-Log Format web logs based on domain name"
---

<p>clfdomainsplit – split Common-Log Format web logs based on domain name</p>
 <h2>SYNOPSIS</h2>
<pre><code>clfdomainsplit [--help] [-v] [-i input] [-d defaultfile] [-c cfg-file] [-o directory]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clfdomainsplit</b> program will split up large CLF format web logs based on domain name. This is for creating separate log analysis passes for each domain hosted on your server.</p>
 <h2>OVERVIEW</h2>
<p>The -v option specifies that verbose errors should be reported. The input parameter specifies the file to read (default is standard input).</p>
<p>The defaultfile parameter specifies where data goes if it doesn't have a domain (either it has an IP address for the server or it doesn't have the server-name - the URL is relative to the root of the web server only). The default will be to print them on standard error.</p>
<p>The <b>cfg-file</b> parameter is for specifying the rules for determining what is a different domain name. For example www.coker.com.au belongs in the same file as coker.com.au and abc.coker.com.au because domain names ending in .au have three major components. The domain names www.workbenelux.nl and workbenelux.nl belong in the same file because domain names ending in .nl have two major components (as do .com, and .gov), whereas anything ending in .va belongs to the same organization. The rules are of the form <b>number:pattern</b> which lists the number of domain parts which are significant (2 for .com and for a simple string comparison, the default will be:</p>
<dl> 
<dt>2:com</dt> 
 
<dt>2:nl</dt> 
 
<dt>3:au</dt> 
 
<dt>3:uk</dt> 

</dl>
<p>If no config file is specified then it will look for <b>/etc/clfdomainsplit.cfg</b>. Of course comments start with #. Also note that the first match will be used!</p>
<p>The <b>directory</b> parameter is to specify the location for the files to be created (default is the current directory). I recommend that you use a directory for this and nothing else as you never know how many files may be created!</p>
 <h2>EXIT STATUS</h2>
<p><b>0</b> No errors</p>
<p><b>1</b> Bad parameters</p>

 <h2>AUTHOR</h2>
<p>This program, its manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>clfsplit</b>(1),<b>clfmerge</b>(1)</p>
