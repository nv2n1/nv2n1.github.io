---
title: "Boxer::Task(3)"
name: "boxer-task"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boxer-task/"
description: "Boxer::Task – This is the base class for Boxer tasks."
---

<h2>VERSION</h2>
<p>Version v1.4.3</p> <h2>DESCRIPTION</h2>
<p>This is the base class for Boxer tasks.</p>
<p>Tasks coerce, validate, and process application commands.</p>
<p>Currently implemented tasks:</p>
<ul> <li>Classify</li> <li>Serialize</li> <li>Bootstrap</li>
</ul> <h2>IDEAS</h2>
<p>Tasks are separated from commands to allow for different front-end interfaces, even if currently only a single command-line tool is provided.</p> <h3>wrappers</h3>
<p>Might be useful to provide wrappers for existing command-line tools, preserving full behavior of the underlying tool only extending it with relevant boxer options.</p>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;debootstrap-boxer [...] [--boxer-node=NODE[,NODE2...]] [...]&quot;</dd>
</dl> <h3>web</h3>
<p>Would be cool to offer a web service where you could request a customized system image to be generated for you on demand.</p> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright © 2013-2016 Jonas Smedegaard</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
