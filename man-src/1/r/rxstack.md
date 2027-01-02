---
title: "rxstack(1)"
name: "rxstack"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rxstack/"
description: "rxstack – The Regina Rexx Interpreter stack daemon"
---

<p>rxstack – The Regina Rexx Interpreter stack daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>rxstack [-h, --help] [-D, --debug] [-d, --daemon] [-k, --kill] [-p num, --port num] [-w, --world]</code></pre><h2>DESCRIPTION</h2>
<p><b>rxstack</b> is a daemon that provides access to Regian Rexx external queues directly to Regina Rexx programs or indirectly (via rxqueue) to any other program via <i>stdin</i> and <i>stdout</i>.</p>
<dl> 
<dt>Without any options, rxstack runs in the foreground.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays short help.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Turns debugging on</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>Starts rxstack as a daemon</dd> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kills the running rxstack process</dd> 
<dt><b>-p</b>, <b>--port</b> num</dt> 
<dd>Specify the port on which <b>rxstack</b> listens. Overwrites the <b>RXSTACK</b> environment variable. Default is <i>5757</i>.</dd> 
<dt><b>-w</b>, <b>--world</b></dt> 
<dd>Accept connections from anywhere. By default <b>rxstack</b> only allows connections from the <i>localhost</i>.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>rxstack</b> uses the following environment variables if set.</p>

<dl> 
<dt>RXDEBUG</dt> 
<dd>Enables debugging. Same as specifying -D or --debug option.  </dd> 
<dt>RXSTACK</dt> 
<dd>The port number on which <b>rxstack</b> listens. By default this is <i>5757</i>. Same as specifying -p or --port option.  </dd> 
<dt>RXQUEUE</dt> 
<dd>The name of the default queue to be used if not specified by the client. By default this is <i>SESSION</i>.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Regina Rexx interpreter is distributed under the GNU Library General Public License, see the file `COPYING-LIB' in the source code distribution.</p>
 <h2>AUTHOR</h2>
<p>Anders Christensen, University of Trondheim, Norway &lt;anders (at) pvv.unit.no&gt;.</p>
 <h2>MAINTAINER</h2>
<p>Changes to Regina since 0.07a, Mark Hessling &lt;mark (at) rexx.org&gt; with significant assistance from Florian Grosse-Coosmann.</p>
 <h2>SEE ALSO</h2>
<p><b>rxqueue</b>(1)</p>
<p>There are several good reference books on Rexx. The most famous is &quot;The Rexx Language&quot; by Mike Cowlishaw. Visit http://www.rexxla.org (The Rexx Language Association) for any Rexx related information.</p>
