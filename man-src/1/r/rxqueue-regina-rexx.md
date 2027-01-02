---
title: "rxqueue-regina-rexx(1)"
name: "rxqueue-regina-rexx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rxqueue-regina-rexx/"
description: "rxqueue – The Regina Rexx Interpreter external queue filter"
---

<p>rxqueue – The Regina Rexx Interpreter external queue filter</p>
 <h2>SYNOPSIS</h2>
<pre><code>rxqueue [-h, --help] [-D, --debug] [-t string, --text string] [queue] [/fifo | /lifo | /clear | /pull | /queued]</code></pre><h2>DESCRIPTION</h2>
<p><b>rxqueue</b> is a utility that provides access to the Regian Rexx external queue daemon (rxstack). It acts as a filter by placing lines onto a queue via <i>stdin</i> or a single line with the <b>-t</b> or <b>--text</b> switches. Lines can be pulled off the queue to <i>stdout</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays short help.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Turns debugging on <b>-t</b> string, <b>--text</b> string Places the single line specified in <i>string</i> onto an optional queue in the order specified by <i>/fifo</i> or <i>/lifo</i></dd> 
<dt><b>queue</b></dt> 
<dd>The name of the queue to use. Format is queuename[@machine][:port]. If not specified the queue name used is SESSION on localhost using the default port.  </dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>/fifo</b></dt> 
<dd>Stacks the contents of <i>stdin</i> onto the queue in first in, first out order.</dd> 
<dt><b>/lifo</b></dt> 
<dd>Stacks the contents of <i>stdin</i> onto the queue in last in, first out order.</dd> 
<dt><b>/clear</b></dt> 
<dd>Removes all lines currently stacked in the queue.</dd> 
<dt><b>/pull</b></dt> 
<dd>Extracts the next line from the queue to <i>stdout</i> and removes it from the queue.</dd> 
<dt><b>/queued</b></dt> 
<dd>Returns the number of lines stacked on the queue to <i>stdout</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>rxqueue</b> uses the following environment variables if set.</p>

<dl> 
<dt>RXDEBUG</dt> 
<dd>Enables debugging. Same as specifying -D or --debug option.  </dd> 
<dt>RXSTACK</dt> 
<dd>The port number on which <b>rxstack</b> listens. By default this is <i>5757</i>.  </dd> 
<dt>RXQUEUE</dt> 
<dd>The name of the queue to be used if not specified by the client using rxqueue. By default this is <i>SESSION</i>.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Regina Rexx interpreter is distributed under the GNU Library General Public License, see the file `COPYING-LIB' in the source code distribution.</p>
 <h2>AUTHOR</h2>
<p>Anders Christensen, University of Trondheim, Norway &lt;anders (at) pvv.unit.no&gt;.</p>
 <h2>MAINTAINER</h2>
<p>Changes to Regina since 0.07a, Mark Hessling &lt;mark (at) rexx.org&gt; with significant assistance from Florian Grosse-Coosmann.</p>
 <h2>SEE ALSO</h2>
<p><b>rxstack</b>(1)</p>
<p>There are several good reference books on Rexx. The most famous is &quot;The Rexx Language&quot; by Mike Cowlishaw. Visit http://www.rexxla.org (The Rexx Language Association) for any Rexx related information.</p>
