---
title: "Paranoid::IO::Lockfile(3)"
name: "paranoid-io-lockfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-lockfile/"
description: "Paranoid::IO::Lockfile – Paranoid Lockfile support"
---

<p>Paranoid::IO::Lockfile – Paranoid Lockfile support</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/Lockfile.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::IO::Lockfile;
  use Fcntl qw(:flock);  # only needed if you use plock in lieu 
                         # of the other functions
  $rv = plock($lockfile);
  $rv = plock($lockfile, LOCK_SH | LOCK_NB);
  $rv = plock($lockfile, LOCK_SH | LOCK_NB, $mode);
  $rv = pexclock($lockfile);
  $rv = pshlock($lockfile);
  $rv = punlock($lockfile);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides convenience functions for using a lockfile to coordinate multi-process activities. While basically just a thin wrapper for Paranoid::IO functions it removes the small tedium of having to perform the multiple opens required to ensure all processes are working off the same files while avoiding race conditions.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    plock pexclock pshlock punlock
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>plock</h3>
<pre>  $rv = plock($filename);
  $rv = plock($filename, LOCK_EX);
  $rv = plock($filename, LOCK_EX, 0666);
</pre>
<p>Creates or opens the requested file while applying the lock condition. The lock type defaults to <b>LOCK_EX</b> if omitted, while the file permissions default to <b>0660</b>. As always, umask applies.</p>
<p>There is one scenario in which one would want to use <i>plock</i> in lieu of <i>pexclock</i>, etc: if you wish to perform non-blocking lock attempts. All convenience functions are blocking.</p> <h3>pexclock</h3>
<pre>  $rv = pexclock($filename);
  $rv = pexclock($filename, $mode);
</pre>
<p>A wrapper for <b>plock($filename, LOCK_EX)</b>.</p> <h3>pshlock</h3>
<pre>  $rv = pshlock($filename);
  $rv = pshlock($filename, $mode);
</pre>
<p>A wrapper for <b>plock($filename, LOCK_SH)</b>.</p> <h3>punlock</h3>
<pre>  $rv = punlock($filename);
  $rv = punlock($filename, $mode);
</pre>
<p>A wrapper for <b>plock($filename, LOCK_UN)</b>. This does not close the open file handle to the lock file. For that you need to call Paranoid::IO's <i>pclose</i> function.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd>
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
