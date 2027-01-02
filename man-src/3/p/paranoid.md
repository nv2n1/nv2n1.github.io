---
title: "Paranoid(3)"
name: "paranoid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid/"
description: "Paranoid – Paranoia support for safer programs"
---

<p>Paranoid – Paranoia support for safer programs</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid;
  $errMsg = Paranoid::ERROR;
  psecureEnv("/bin:/usr/bin");
  sub foo {
    # this function can return '0' as a valid return value
    # that should be construed as a boolean true value
    return PTRUE_ZERO;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This collection of modules started out as modules which perform things (debatably) in a safer and taint-safe manner. Since then it's also grown to include functionality that fit into the same framework and conventions of the original modules, including keeping the debug hooks for command-line debugging.</p>
<p>All the modules below are intended to be used directly in your programs if you need the functionality they provide.</p>
<p>This module does provide one function meant to secure your environment enough to satisfy taint-enabled programs, and as a container which holds the last reported error from any code in the Paranoid framework.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    psecureEnv
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults PTRUE_ZERO
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>psecureEnv</h3>
<pre>  psecureEnv(&quot;/bin:/usr/bin&quot;);
</pre>
<p>This function deletes some of the dangerous environment variables that can be used to subvert perl when being run in setuid applications. It also sets the path, either to the passed argument (if passed) or a default of &quot;/bin:/sbin:/usr/bin:/usr/sbin&quot;.</p>
<p><b>NOTE:</b> I did explicitly exclude <i>/usr/local</i> directories from the default path for the following reason: <i>/usr/local</i> is often used by admins to stash random scripts and programs which may not have undergone any serious scrutiny and review for security issues. Only the base OS directories are presumed as safe, and even that may be stretching the truth as it is. You can override the defaults as desired.</p> <h3>Paranoid::ERROR</h3>
<pre>  $errMsg = Paranoid::ERROR;
  Paranoid::ERROR = $errMsg;
</pre>
<p>This lvalue function is not exported and must be referenced via the <b>Paranoid</b> namespace.</p> <h3>PTRUE_ZERO</h3>
<p>This is a constant that evaluates to '0 but true', which allows <i>0</i> to be passed for boolean true use-cases.</p> <h2>TAINT NOTES</h2>
<p>Taint-mode programming can be somewhat of an adventure until you know all the places considered dangerous under perl's taint mode. The following functions should generally have their arguments detainted before using:</p>

<pre>  exec        system      open        glob
  unlink      mkdir       chdir       rmdir
  chown       chmod       umask       utime
  link        symlink     kill        eval
  truncate    ioctl       fcntl       chroot
  setpgrp     setpriority syscall     socket
  socketpair  bind        connect
</pre> <h2>DEPENDENCIES</h2>
<p>While this module itself doesn't have any external dependencies various child modules do. Please check their documentation for any particulars should you use them.</p> <h2>SEE ALSO</h2>
<p>The following modules are available for use. You should check their POD for specifics on use:</p>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Args: Command-line argument parsing functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Data: Misc. data manipulation functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Data::AVLTree: AVL-Balanced Tree Class</dd> 
<dt>o</dt> 
<dd>Paranoid::Data::AVLTree::AVLNode: AVL-Balanced Tree Node Class</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug: Command-line debugging framework and functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Filesystem: Filesystem operation functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Glob: Paranoid Glob objects</dd> 
<dt>o</dt> 
<dd>Paranoid::IO: File I/O wrappers for sysopen, etc.</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer: File Multiplexer Object</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block: Block-level Allocator/Accessor</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block::BATHeader: BAT Header Block</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block::FileHeader: File Header Block</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block::StreamHeader: Stream Header Block</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::Line: I/O functions for working with line-based files</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::Lockfile: I/O functions for working with lock files</dd> 
<dt>o</dt> 
<dd>Paranoid::Input: Input-related functions (file reading, detainting)</dd> 
<dt>o</dt> 
<dd>Paranoid::Log: Unified logging framework and functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Log::Buffer: Buffered-based logging mechanism</dd> 
<dt>o</dt> 
<dd>Paranoid::Log::File: File-based logging mechanism</dd> 
<dt>o</dt> 
<dd>Paranoid::Module: Run-time module loading functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Network: Network-related functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::IPv4: General IPv4-related functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::IPv6: General IPv6-related functions</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::Socket: Wrapper module for Socket &amp; Socket6</dd> 
<dt>o</dt> 
<dd>Paranoid::Process: Process management functions</dd>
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
