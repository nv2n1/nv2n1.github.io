---
title: "Sys::Syscall(3)"
name: "sys-syscall"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-syscall/"
description: "Sys::Syscall – access system calls that Perl doesn't normally provide access to"
---

<p>Sys::Syscall – access system calls that Perl doesn't normally provide access to</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sys::Syscall;</code></pre><h2>DESCRIPTION</h2>
<p>Use epoll, sendfile, from Perl. Mostly Linux-only support now, but more syscalls/OSes planned for future.</p> <h2>Exports</h2>
<p>Nothing by default.</p>
<p>May export: sendfile epoll_ctl epoll_create epoll_wait EPOLLIN EPOLLOUT EPOLLERR EPOLLHUP EPOLL_CTL_ADD EPOLL_CTL_DEL EPOLL_CTL_MOD</p>
<p>Export tags: :epoll and :sendfile</p> <h2>Functions</h2> <h3>epoll support</h3>
<dl> 
<dt>$ok = <b>epoll_defined()</b></dt> 
<dd>Returns true if epoll might be available. (caller must still test with epoll_create)</dd> 
<dt>$epfd = epoll_create([ $start_size ])</dt> 
<dd>Create a new epoll filedescriptor. Returns -1 if epoll isn't available.</dd> 
<dt>$rv = epoll_ctl($epfd, $op, $fd, $events)</dt> 
<dd>See manpage for epoll_ctl</dd> 
<dt>$count = epoll_wait($epfd, $max_events, $timeout, $arrayref)</dt> 
<dd>See manpage for epoll_wait. $arrayref is an arrayref to be modified with the items returned. The values put into $arrayref are arrayrefs of [$fd, $state].</dd>
</dl> <h3>sendfile support</h3>
<dl> 
<dt>$ok = <b>sendfile_defined()</b></dt> 
<dd>Returns true if sendfile should work on this operating system.</dd> 
<dt>$sent = sendfile($sock_fd, $file_fd, $max_send)</dt> 
<dd>Sends up to $max_send bytes from $file_fd to $sock_fd. Returns bytes actually sent, or -1 on error.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This module is Copyright (c) 2005 Six Apart, Ltd.</p>
<p>All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file. If you need more liberal licensing terms, please contact the maintainer.</p> <h2>Contributing</h2>
<p>Want to contribute? See:</p>

<pre>  L&lt;http://contributing.appspot.com/sys-syscall&gt;
</pre> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt;</p>
