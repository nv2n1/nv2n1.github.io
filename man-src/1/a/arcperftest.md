---

title: "arcperftest(1)"
name: "arcperftest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcperftest/"
description: "arcperftest – ARC service performance tester"
---

<p>arcperftest – ARC service performance tester</p>
 <h2>SYNOPSIS</h2>
<pre><code>arcperftest [ -c config ] [ -d debug ] [ -r ] url threads duration</code></pre><h2>DESCRIPTION</h2>
<p>The <b>arcperftest</b> command test the performance of an ARC service specified by its <i>url</i> sending <i>threads</i> number of concurrent requests for a duration of <i>duration</i> seconds.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>config</i></dt> 
<dd>The file containing client chain XML configuration with 'soap' entry point and HOSTNAME, PORTNUMBER and PATH keyword for hostname, port and HTTP path of 'echo' service.  </dd> 
<dt><b>-d</b> <i>debuglevel</i></dt> 
<dd>FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG</dd> 
<dt><b>-r</b></dt> 
<dd>If specified close connection and reconnect after every request.  </dd>
</dl> <h2>EXAMPLES</h2><p> Axis2C: <br/> with TLS: <br/> arcperftest https://glueball.uio.no:50443/axis2/services/echo 10 30 <br/> without TLS: <br/> arcperftest http://glueball.uio.no:50000/axis2/services/echo 10 30</p>
<p> <br/> HED: <br/> with TLS: <br/> arcperftest https://glueball.uio.no:60000/echo 10 30 <br/> without TLS: <br/> arcperftest http://glueball.uio.no:60010/echo 10 30</p>

 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p>
