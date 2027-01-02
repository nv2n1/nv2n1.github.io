---
title: "Statistics::R::Win32(3)"
name: "statistics-r-win32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-win32/"
description: "Statistics::R::Win32 – Helper functions for Statistics::R on MS Windows platforms"
---

<p>Statistics::R::Win32 – Helper functions for Statistics::R on MS Windows platforms</p> <h2>DESCRIPTION</h2>
<p><b>Do not use this module directly. Use Statistics::R instead.</b></p>
<p>Helper functions to deal with environment variables and escape file paths on MS Windows platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>   if ( $^O =~ m/^(?:.*?win32|dos)$/i ) {
      require Statistics::R::Win32;
   }</code></pre><h2>METHODS</h2>
<dl> 
<dt>win32_path_adjust( )</dt> 
<dd>Looks for paths where R could be installed, e.g. C:\Program Files (x86)\R-2.1\bin and add it to the PATH environment variable.</dd> 
<dt>win32_space_quote( )</dt> 
<dd>Takes a path and return a path that is surrounded by double-quotes if the path contains whitespaces. Example:  <pre>   C:\Program Files\R\bin\x64
    </pre> <p>becomes</p>  <pre>   &quot;C:\Program Files\R\bin\x64&quot;
    </pre> </dd> 
<dt>win32_space_escape( )</dt> 
<dd>Takes a path and return a path where spaces have been escaped by a backslash. contains whitespaces. Example:  <pre>   C:\Program Files\R\bin\x64
    </pre> <p>becomes</p>  <pre>   C:\Program\ Files\R\bin\x64
    </pre> </dd> 
<dt>win32_double_bs</dt> 
<dd>Takes a path and return a path where each backslash was replaced by two backslashes. <br/> Example:  <pre>   C:\Program Files\R\bin\x64
    </pre> <p>becomes</p>  <pre>   C:\\Program Files\\R\\bin\\x64
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Statistics::R</dd>
</dl> <h2>AUTHORS</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt; (2011 rewrite)</p>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt; (original code)</p> <h2>MAINTAINERS</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this program is no exception. If you find a bug, please report it on the CPAN Tracker of Statistics::R: &lt;http://rt.cpan.org/Dist/Display.html?Name=Statistics-R&gt;</p>
<p>Bug reports, suggestions and patches are welcome. The Statistics::R code is developed on Github (&lt;http://github.com/bricas/statistics-r&gt;) and is under Git revision control. To get the latest revision, run:</p>

<pre>   git clone git@github.com:bricas/statistics-r.git
</pre>
