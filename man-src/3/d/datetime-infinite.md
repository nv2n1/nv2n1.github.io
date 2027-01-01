---
title: "DateTime::Infinite(3)"
name: "datetime-infinite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-infinite/"
description: "DateTime::Infinite – Infinite past and future DateTime objects"
---

<p>DateTime::Infinite – Infinite past and future DateTime objects</p> <h2>VERSION</h2>
<p>version 1.65</p> <h2>SYNOPSIS</h2>
<pre><code>  my $future = DateTime::Infinite::Future-&gt;new;
  my $past   = DateTime::Infinite::Past-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides two DateTime subclasses, &quot;DateTime::Infinite::Future&quot; and &quot;DateTime::Infinite::Past&quot;.</p>
<p>The objects are always in the &quot;floating&quot; timezone, and this cannot be changed.</p> <h2>METHODS</h2>
<p>The only constructor for these two classes is the &quot;new&quot; method, as shown in the &quot;SYNOPSIS&quot;. This method takes no parameters.</p>
<p>All &quot;get&quot; methods in this module simply return infinity, positive or negative. If the method is expected to return a string, it returns the string representation of positive or negative infinity used by your system. For example, on my system calling &quot;$dt-&gt;year&quot;&gt; returns a number which when printed appears either &quot;Inf&quot; or &quot;-Inf&quot;.</p>
<p>This also applies to methods that are compound stringifications, which return the same strings even for things like &quot;$dt-&gt;ymd&quot; or &quot;$dt-&gt;iso8601&quot;</p>
<p>The object is not mutable, so the &quot;$dt-&gt;set&quot;, &quot;$dt-&gt;set_time_zone&quot;, and &quot;$dt-&gt;truncate&quot; methods are all do-nothing methods that simply return the object they are called with.</p>
<p>Obviously, the &quot;$dt-&gt;is_finite&quot; method returns false and the &quot;$dt-&gt;is_infinite&quot; method returns true.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p> <h2>BUGS</h2>
<p>There seem to be lots of problems when dealing with infinite numbers on Win32. This may be a problem with this code, Perl, or Win32's IEEE math implementation. Either way, the module may not be well-behaved on Win32 operating systems.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime.pm/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime can be found at &lt;https://github.com/houseabsolute/DateTime.pm&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2003 - 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
