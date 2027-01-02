---
title: "tntnet(8)"
name: "tntnet"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tntnet/"
description: "tntnet – web application server for c++"
---

<p>tntnet – web application server for c++</p>
 <h2>SYNOPSIS</h2>
<p>tntnet [-c file] [--logall]</p><p>tntnet-C [-q query-string] componentId ...</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tntnet</b> command.</p>

<p><b>tntnet</b> is a web server that can generate dynamic content via precompiled C++ modules.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>

<p><b>-c</b> <i>file</i> <br/> Use file as the configuration file. If the -c is omitted, the first nonoption <br/> argument is used as the config file.</p>

<p><b>--logall</b> <br/> Initialize logging earlier. Normally logging is initialized after starting the <br/> listeners and changing user so that logfiles are created with the right owner. <br/> For debugging reasons this option forces to do that earlier.</p>

<p><b>-C</b> <br/> Call components and print the result to stdout instead of starting tntnet as a webserver</p>

<p><b>-q</b> <i>query-string</i> <br/> In -C mode pass this query string to the component. The option may be <br/> repeated multiple times to pass name-value-pairs easily.</p>
 <h2>EXAMPLE</h2>
<p><b>tntnet</b> <b>-C</b> <b>-q</b> <b>arg1=35</b> <b>-q</b> <b>arg2=7</b> <b>-q</b> <b>op=/</b> <i>calc@calc</i></p>

<p>calls the component <i>calc@calc</i> with query parameters and prints the result to stdout.</p>
 <h2>FILES</h2>
<p><i>/etc/tntnet/tntnet.xml</i> <br/> The default configuration file.</p>
 <h2>ENVIRONMENT</h2>
<p><b>TNTNET_CONF</b> <br/> This is checked for the configuration file name if it is not specified on the <br/> command line.</p>
 <h2>AUTHOR</h2>
<p>tntnet was written by Tommi Mäkitalo ⟨tommi@tntnet.org⟩.</p>

<p>This manual page was written by Kari Pahula ⟨kaol@debian.org⟩, for the Debian project (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<p>tntnet-project(1), ecpp(7), <a href="/docs/linux/man/1-ecppc/">ecppc</a>(1), tntnet.xml(7), tntnet-defcomp(1) Tntnet homepage ⟨http://www.tntnet.org⟩. More documentation can be found in /usr/share/doc/tntnet-doc/.</p>

<p>Tntnet July 23, 2006 tntnet(8)</p>
