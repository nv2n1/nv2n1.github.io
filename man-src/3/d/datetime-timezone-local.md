---
title: "DateTime::TimeZone::Local(3)"
name: "datetime-timezone-local"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-timezone-local/"
description: "DateTime::TimeZone::Local – Determine the local system's time zone"
---

<p>DateTime::TimeZone::Local – Determine the local system's time zone</p> <h2>VERSION</h2>
<p>version 2.69</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tz = DateTime::TimeZone-&gt;new( name =&gt; 'local' );
  my $tz = DateTime::TimeZone::Local-&gt;TimeZone();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface for determining the local system's time zone. Most of the functionality for doing this is in OS-specific subclasses.</p> <h2>USAGE</h2>
<p>This class provides the following methods:</p> <h3>DateTime::TimeZone::Local-&gt;<b>TimeZone()</b></h3>
<p>This attempts to load an appropriate subclass and asks it to find the local time zone. This method is called by when you pass &quot;local&quot; as the time zone name to &quot;DateTime:TimeZone-&gt;new()&quot;.</p>
<p>If your OS is not explicitly handled, you can create a module with a name of the form &quot;DateTime::TimeZone::Local::$^O&quot;. If it exists, it will be used instead of falling back to the Unix subclass.</p>
<p>If no OS-specific module exists, we fall back to using the Unix subclass.</p>
<p>See DateTime::TimeZone::Local::Unix, DateTime::TimeZone::Local::Android, DateTime::TimeZone::Local::hpux, DateTime::TimeZone::Local::Win32, and DateTime::TimeZone::Local::VMS for OS-specific details.</p> <h2>SUBCLASSING</h2>
<p>If you want to make a new OS-specific subclass, there are several methods provided by this module you should know about.</p> <h3>$class-&gt;<b>Methods()</b></h3>
<p>This method should be provided by your class. It should provide a list of methods that will be called to try to determine the local time zone.</p>
<p>Each of these methods is expected to return a new &quot;DateTime::TimeZone&quot; object if it can successfully determine the time zone.</p> <h3>$class-&gt;<b>FromEnv()</b></h3>
<p>This method tries to find a valid time zone in an %ENV value. It calls &quot;$class-&gt;EnvVars()&quot; to determine which keys to look at.</p>
<p>To use this from a subclass, simply return &quot;FromEnv&quot; as one of the items from &quot;$class-&gt;Methods()&quot;.</p> <h3>$class-&gt;<b>EnvVars()</b></h3>
<p>This method should be provided by your subclass. It should return a list of env vars to be checked by &quot;$class-&gt;FromEnv()&quot;.</p>
<p>Your class should always include the &quot;TZ&quot; key as one of the variables to check.</p> <h3>$class-&gt;_IsValidName($name)</h3>
<p>Given a possible time zone name, this returns a boolean indicating whether or not the name looks valid. It always return false for &quot;local&quot; in order to avoid infinite loops.</p> <h2>EXAMPLE SUBCLASS</h2>
<p>Here is a simple example subclass:</p>

<pre>  package DateTime::TimeZone::SomeOS;
  use strict;
  use warnings;
  use base 'DateTime::TimeZone::Local';
  sub Methods { qw( FromEnv FromEther ) }
  sub EnvVars { qw( TZ ZONE ) }
  sub FromEther
  {
      my $class = shift;
      ...
  }
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-TimeZone/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-TimeZone can be found at &lt;https://github.com/houseabsolute/DateTime-TimeZone&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
