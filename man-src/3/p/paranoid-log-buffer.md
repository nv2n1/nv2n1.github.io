---
title: "Paranoid::Log::Buffer(3)"
name: "paranoid-log-buffer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-log-buffer/"
description: "Paranoid::Log::Buffer – Log Buffer Functions"
---

<p>Paranoid::Log::Buffer – Log Buffer Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Log/Buffer.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Log;
  
  startLogger('events', 'Buffer', PL_DEBUG, PL_GE);
  startLogger('crit-events', 'buffer', PL_CRIT, PL_EQ, { size =&gt; 100 });
  @messages = Paranoid::Log::Buffer::dumpBuffer($name);</code></pre><h2>DESCRIPTION k</h2>
<p>This module implements named buffers to be used for logging purposes. Each buffer is an fixed length array of message records. Each message record consists of a two-element array, with the first element being the message time (in UNIX epoch seconds) and the second being the message text itself.</p>
<p>With the exception of the <b>dumpBuffer</b> function this module is not meant to be used directly. <b>Paranoid::Log</b> should be your exclusive interface for logging.</p>
<p>When creating a named buffer with Paranoid::Log you can specify a size option on a per-buffer basis. The default size is 20.</p> <h2>OPTIONS</h2>
<p>The options recognized for use in the options hash are as follows:</p>

<pre>    Option      Value       Description
    -----------------------------------------------------
    size        integer     number of entries to maintian 
                            in buffer
</pre> <h2>SUBROUTINES/METHODS</h2>
<p><b>NOTE</b>: Given that this module is not intended to be used directly nothing is exported.</p> <h3>init</h3> <h3>logMsg</h3> <h3>addLogger</h3> <h3>delLogger</h3> <h3>dumpBuffer</h3>
<pre>  @entries = Paranoid::Log::Buffer::dumpBuffer($name);
</pre>
<p>This dumps all current entries in the named buffer. Each entry is an array reference to a two-element array. The first element is the timestamp of the message (in UNIX epoch seconds), the second the actual message itself.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Log</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
