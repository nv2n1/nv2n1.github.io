---
title: "Badger::Workplace(3)"
name: "badger-workplace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-workplace/"
description: "Badger::Workplace – a place to do work"
---

<p>Badger::Workplace – a place to do work</p> <h2>DESCRIPTION</h2>
<p>This is a very simple base class for modules that operate on or around a particular filesystem directory. See Badger::Config::Filesystem for an example of it in us.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>root / dir / directory</h3>
<p>Any of &quot;root&quot;, &quot;dir&quot; or &quot;directory&quot; can be provided to specify the root directory of the workplace.</p> <h3>urn</h3>
<p>This option can be set to define a Universal Resource Name (URN) for the workplace for reference purposes. If undefined it defaults to the name of the root directory.</p> <h3>uri</h3>
<p>This option can be set to define a Universal Resource Identifier (URN) for the workplace for reference purposes. If undefined it defaults to the name of the value of urn.</p> <h3>mkdir</h3>
<p>The object constructor will fail if the root directory specified via root (or &quot;dir&quot; or &quot;directory&quot;) does not exist. Alternately, set the &quot;mkdir&quot; option to any true value and the directory will be created automatically.</p> <h2>METHODS</h2> <h3>dir($name) / directory($name)</h3>
<p>Returns a Badger::Filesystem::Directory object for a named sub-directory relative to the workplace root.</p>
<p>When called with any arguments it returns a Badger::Filesystem::Directory object for the workplace root directory.</p> <h3>file($name)</h3>
<p>Returns a Badger::Filesystem::File object for a named files relative to the workplace root.</p> <h3>uri($path)</h3>
<p>When called without any arguments this method returns the base URI for the workspace.</p>

<pre>    print $workspace-&gt;uri;              # e.g. foo
</pre>
<p>When called with a relative URI path as an argument, it returns the URI resolved relative to the project base URI.</p>

<pre>    print $workspace-&gt;uri('bar');       # e.g. foo/bar
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2014 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
