---
title: "DateTime::TimeZone::Local::Unix(3)"
name: "datetime-timezone-local-unix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-local-unix/"
description: "DateTime::TimeZone::Local::Unix – Determine the local system's time zone on Unix"
---

<p>DateTime::TimeZone::Local::Unix – Determine the local system's time zone on Unix</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tz = DateTime::TimeZone-&gt;new( name =&gt; 'local' );
  my $tz = DateTime::TimeZone::Local-&gt;TimeZone();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for determining the local time zone on a Unix platform.</p> <h2>HOW THE TIME ZONE IS DETERMINED</h2>
<p>This class tries the following methods of determining the local time zone, in the order listed here:</p>
<ul> <li>$ENV{TZ} <p>It checks $ENV{TZ} for a valid time zone name.</p> </li> <li><i>/etc/timezone</i> <p>If this file exists, it is read and its contents are used as a time zone name.</p> <p>Note that this file may be out of date on many systems, as modern distros may not do a good job of updating this file. If you find that this file is not being updated, you may want to consider deleting it so that one of the following methods can be used.</p> </li> <li><i>/etc/localtime</i> <p>If this file is a symlink to an Olson database time zone file (usually in <i>/usr/share/zoneinfo</i>) then it uses the target file's path name to determine the time zone name. For example, if the path is <i>/usr/share/zoneinfo/America/Chicago</i>, the time zone is &quot;America/Chicago&quot;.</p> <p>Some systems just copy the relevant file to <i>/etc/localtime</i> instead of making a symlink. In this case, we look in <i>/usr/share/zoneinfo</i> for a file that has the same size and content as <i>/etc/localtime</i> to determine the local time zone.</p> </li> <li><i>/etc/TIMEZONE</i> <p>If this file exists, it is opened and we look for a line starting like &quot;TZ = ...&quot;. If this is found, it should indicate a time zone name.</p> </li> <li><i>/etc/sysconfig/clock</i> <p>If this file exists, it is opened and we look for a line starting like &quot;TIMEZONE = ...&quot; or &quot;ZONE = ...&quot;. If this is found, it should indicate a time zone name.</p> </li> <li><i>/etc/default/init</i> <p>If this file exists, it is opened and we look for a line starting like &quot;TZ=...&quot;. If this is found, it should indicate a time zone name.</p> </li>
</ul>
<p><b>Note:</b> Some systems such as virtual machine boxes may lack any of these files. You can confirm that this is case by running:</p>

<pre>    $ ls -l /etc/localtime /etc/timezone /etc/TIMEZONE \
        /etc/sysconfig/clock /etc/default/init
</pre>
<p>If this is the case, then when checking for timezone handling you are likely to get an exception:</p>

<pre>    $ perl -wle 'use DateTime; DateTime-&gt;now( time_zone =&gt; &quot;local&quot; )'
    Cannot determine local time zone
</pre>
<p>In that case, you should consult your system <i>man</i> pages for details on how to address that problem. In one such case reported to us, a FreeBSD virtual machine had been built without any of these files. The user was able to run the FreeBSD <i>tzsetup</i> utility. That installed <i>/etc/localtime</i>, after which the above timezone diagnostic ran silently, <i>i.e.</i>, without throwing an exception.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
