---
title: "Icon::FamFamFam::Silk(3)"
name: "icon-famfamfam-silk"
section: "3"
letter: "i"
url: "/docs/linux/man/3-icon-famfamfam-silk/"
description: "Icon::FamFamFam::Silk – embed these famous icons in your code"
---

<p>Icon::FamFamFam::Silk – embed these famous icons in your code</p> <h2>VERSION</h2>
<p>0.002001003</p>
<p>(Version 0.002 of this module and version 1.3 of the icons.)</p> <h2>SYNOPSIS</h2>
<pre><code> use Icon::FamFamFam::Silk;
 my $wrench = Icon::FamFamFam::Silk-&gt;new('wrench_orange');
 print $wrench-&gt;base64;</code></pre><p>or</p><pre><code> use Icon::FamFamFam::Silk;
 print Icon::FamFamFam::Silk::base64('wrench_orange');</code></pre><h2>DESCRIPTION</h2>
<p>These methods can be called as functions taking the name of the icon (a string) as their argument, or can be called as object methods on an instantiated icon object. (See &quot;SYNOPSIS&quot;.)</p>
<dl> 
<dt>&quot;Icon::FamFamFam::Silk-&gt;new($name)&quot;</dt> 
<dd>Returns a blessed icon object.</dd> 
<dt>&quot;Icon::FamFamFam::Silk-&gt;list&quot;</dt> 
<dd>Returns a list of all the icons.</dd> 
<dt>&quot;$icon-&gt;name&quot;</dt> 
<dd>Returns the name of the icon.</dd> 
<dt>&quot;$icon-&gt;base64&quot;</dt> 
<dd>Returns base64-encoded PNG data.</dd> 
<dt>&quot;$icon-&gt;raw&quot;</dt> 
<dd>Returns raw PNG data.</dd> 
<dt>&quot;$icon-&gt;uri&quot;</dt> 
<dd>Returns a &quot;data:&quot; URI for the icon.</dd> 
<dt>&quot;$icon-&gt;attribution_data&quot; =item &quot;Icon::FamFamFam::Silk-&gt;attribution_data&quot;</dt> 
<dd>Returns a hash of data useful for giving credit to Mark James. <p>This is in a format suitable for passing to HTML::HTML5::Builder's &quot;CREATIVE_COMMONS&quot; function, should you want to do something like that.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://famfamfam.com/lab/icons/silk/&gt;.</p> <h2>AUTHOR</h2>
<p>Icons by Mark James of &lt;http://famfamfam.com/&gt;.</p>
<p>Module by Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Mark James distributes the icons themselves under the CC-BY 3.0 licence &lt;http://creativecommons.org/licenses/by/3.0/&gt;. Applications using Icon::FamFamFam::Silk (even indirectly via another module) must provide credit. Including a link to &lt;http://famfamfam.com/lab/icons/silk/&gt; in the documentation of the application is probably sufficient.</p>
<p>Toby Inkster releases the additional Perl coding into the Public Domain.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
