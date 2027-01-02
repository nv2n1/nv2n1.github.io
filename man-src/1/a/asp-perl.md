---
title: "asp-perl(1)"
name: "asp-perl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asp-perl/"
description: "asp-perl – Apache::ASP CGI and command line script processor"
---

<p>asp-perl – Apache::ASP CGI and command line script processor</p> <h2>SYNOPSIS</h2>
<p>asp-perl [-hsdb] [-f asp.conf] [-o directory] file1 @arguments file2 @arguments ...</p><pre><code>    -h  Help you are getting now!
    -f  Specify an alternate configuration file other than ./asp.conf
    -s  Setup $Session and $Application state for script.
    -d  Set to debug code upon errors.
    -b  Only return body of document, no headers.
    -o  Output directory, writes to files there instead of STDOUT
    -p  GlobalPackage config, what perl package are the scripts compiled in.</code></pre><h2>DESCRIPTION</h2>
<p>This program will run Apache::ASP scripts from the command line. Each file that is specified will be run, and the $Request-&gt;<b>QueryString()</b> and $Request-&gt;<b>Form()</b> data will be initialized by the @arguments following the script file name.</p>
<p>The @arguments will be written as space separated words, and will be initialized as an associate array where %arguments = @arguments. As an example:</p>

<pre> asp-perl file.asp key1 value1 key2 value2
</pre>
<p>would be similar to calling the file.asp in a web environment like</p>

<pre> /file.asp?key1=value1&amp;key2=value2
</pre>
<p>The asp.conf script will be read from the current directory for parameters that would be set with PerlSetVar normally under mod_perl. For more information on how to configure the asp.conf file, please see &lt; http://www.apache-asp.org/cgi.html &gt;</p> <h2>SEE ALSO</h2>
<p>perldoc Apache::ASP, and also http://www.apache-asp.org</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2004 Joshua Chamas, Chamas Enterprises Inc.</p>
<p>This program is distributed under the GPL. Please see the LICENSE file in the Apache::ASP distribution for more information.</p>
