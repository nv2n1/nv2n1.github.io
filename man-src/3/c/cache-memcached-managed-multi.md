---
title: "Cache::Memcached::Managed::Multi(3)"
name: "cache-memcached-managed-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-memcached-managed-multi/"
description: "Cache::Memcached::Managed::Multi – multiple Cache::Memcache::Managed objects"
---

<p>Cache::Memcached::Managed::Multi – multiple Cache::Memcache::Managed objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Cache::Memcached::Managed::Multi;
 my $multi = Cache::Memcached::Managed::Multi-&gt;new( @managed );</code></pre><h2>DESCRIPTION</h2>
<p>Provides the same API as Cache::Memcached::Managed, but applies all methods called to all of the objects specified, except for new and objects.</p> <h2>CONTEXT</h2>
<p>All methods are called on all of the Cache::Memcached::Managed objects in the same context (list, scalar or void) in which the method is called on the Cache::Memcached::Managed::Multi object. The return value differs in format depending on the context also:</p>
<dl> 
<dt>scalar</dt> 
<dd> <pre> my $listref = $multi-&gt;method;
 print &quot;Result: @{$listref}\n&quot;;
    </pre> <p>When called in scalar context, a list ref with scalar values is returned in the same order in which the objects are used (which is determined by the order in which they were supplied with new and returned by objects..</p> </dd> 
<dt>list</dt> 
<dd> <pre> my @listref = $multi-&gt;method;
 print &quot;Result $_: @{$listref[$_]}\n&quot; foreach 0..$#listref;
    </pre> <p>When called in list context, a list of list references is returned in the same order in which the objects are used (which is determined by the order in which they were supplied with new and returned by objects.</p> </dd> 
<dt>void</dt> 
<dd> <pre> $multi-&gt;method;
    </pre> <p>When called in void context, nothing is returned (not strangely enough ;-).</p> </dd>
</dl> <h2>SPECIFIC CLASS METHODS</h2>
<p>There is only one specific class method.</p> <h3>new</h3>
<pre> my $multi = Cache::Memcached::Managed::Multi-&gt;new( @managed );
</pre>
<p>Create an object containing multiple Cache::Memcached::Managed objects. Returns the instantiated object.</p> <h2>SPECIFIC INSTANCE METHODS</h2> <h3>objects</h3>
<pre> my @managed = $multi-&gt;objects;
</pre>
<p>Returns the list of instantiated Cache::Memcached::Managed objects that the object is a proxy for.</p> <h2>AUTHOR</h2>
<pre> Elizabeth Mattijsen
</pre> <h2>COPYRIGHT</h2>
<p>(C) 2005 - 2006 BOOKINGS (C) 2007 BOOKING.COM</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
