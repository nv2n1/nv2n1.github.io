---
title: "Statistics::R::Legacy(3)"
name: "statistics-r-legacy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-legacy/"
description: "Statistics::R::Legacy – Legacy methods for Statistics::R"
---

<p>Statistics::R::Legacy – Legacy methods for Statistics::R</p> <h2>DESCRIPTION</h2>
<p><b>Do not use this module directly. Use Statistics::R instead.</b></p>
<p>This module contains legacy methods for <i>Statistics::R</i>. They are provided solely so that code that uses older versions of <i>Statistics::R</i> does not crash with recent version. Do not use these methods in new code!</p>
<p>Some of these legacy methods simply had their name changed, but some others were changed to do nothing and return only single value because it did not make sense to keep these methods as originally intended anymore.</p> <h2>METHODS</h2>
<dl> 
<dt><b>startR()</b></dt> 
<dd>This is the same thing as <b>start()</b>.</dd> 
<dt><b>stopR()</b></dt> 
<dd>This is the same thing as <b>stop()</b>.</dd> 
<dt><b>restartR()</b></dt> 
<dd>This is the same thing as <b>restart()</b>.</dd> 
<dt><b>Rbin()</b></dt> 
<dd>This is the same thing as <b>bin()</b>.</dd> 
<dt><b>start_sharedR()</b> / <b>start_shared()</b></dt> 
<dd>Use the shared option of <b>new()</b> instead.</dd> 
<dt>send / <b>read()</b> / <b>receive()</b></dt> 
<dd>Use <b>run()</b> instead.</dd> 
<dt><b>lock()</b></dt> 
<dd>Does nothing anymore.</dd> 
<dt><b>unlock()</b></dt> 
<dd>Does nothing anymore.</dd> 
<dt><b>is_blocked()</b> / <b>is_locked()</b></dt> 
<dd>Return 0.</dd> 
<dt><b>error()</b></dt> 
<dd>Return the empty string.</dd> 
<dt><b>clean_up()</b></dt> 
<dd>Does nothing anymore.</dd>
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
