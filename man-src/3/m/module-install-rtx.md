---
title: "Module::Install::RTx(3)"
name: "module-install-rtx"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-rtx/"
description: "Module::Install::RTx – RT extension installer"
---

<p>Module::Install::RTx – RT extension installer</p> <h2>SYNOPSIS</h2>
<p>In the Makefile.PL of the "RT-Extension-Example" module:</p><pre><code>    use inc::Module::Install;
    RTx 'RT-Extension-Example';
    requires_rt '5.0.0';
    rt_too_new  '6.0.0';
    WriteAll();</code></pre><h2>DESCRIPTION</h2>
<p>This <b>Module::Install</b> extension implements several functions for installing RT extensions:</p> <h3>RTx '<i>extension name</i>'</h3>
<p>This function arranges for the following directories to be installed, if they exist (assuming RTx('RT-Extension-Example')):</p>

<pre>    ./bin    =&gt; $RT::LocalPluginPath/RT-Extension-Example/bin
    ./etc    =&gt; $RT::LocalPluginPath/RT-Extension-Example/etc
    ./html   =&gt; $RT::LocalPluginPath/RT-Extension-Example/html
    ./lib    =&gt; $RT::LocalPluginPath/RT-Extension-Example/lib
    ./po     =&gt; $RT::LocalPluginPath/RT-Extension-Example/po
    ./sbin   =&gt; $RT::LocalPluginPath/RT-Extension-Example/sbin
    ./static =&gt; $RT::LocalPluginPath/RT-Extension-Example/static
    ./var    =&gt; $RT::LocalPluginPath/RT-Extension-Example/var
</pre>
<p>Accepts an optional argument hashref after the extension name with the following keys</p> <h3>deprecated_rt</h3>
<pre>    If set to a true value, skips the enforced RT-4.0.0 minimum version check
    You should set a perl_version if using this option and requires_rt(), because requires_rt
    only handles figuring our what perl you need if you're on RT 4.0.0 or higher.
</pre> <h3>no_readme_generation</h3>
<pre>    If set to a true value, will not call readme_from on the extension's primary perl module.
</pre> <h3>requires_rt <i>version</i></h3>
<p>Takes one argument, a valid RT version. If an attempt is made to install on an RT than that version, it will die before Makefile creation.</p> <h3>requires_rt_plugin <i>RT::Extension::Example</i> [, <i>version</i>]</h3>
<p>Ensures that the given RT extension (and optional version) is installed in the target RT instance; &quot;requires&quot; cannot be used because RT extensions are not in @INC.</p> <h3>rt_too_new <i>version</i> [, <i>message</i>]</h3>
<p>Takes one argument, a valid RT version, and prevents this module from being installed on any version of RT equal to or newer than that. Useful if a particular release of an extension only works on 4.0.x but not 4.2.x.</p>
<p>Takes an optional second argument which allows you to specify a custom error message. This message is passed to sprintf with two string arguments, the current RT version and the version you specify.</p> <h3>initialdata_requires_plugin</h3>
<p>If set to a true value, the generated &quot;initdb&quot; Makefile target will verify that the plugin is enabled in &quot;RT_SiteConfig.pm&quot; before inserting initial data. This is useful when initialdata depends on the plugin being loaded (e.g. it references a new lifecycle definition or other features registered by the plugin).</p> <h3>remove_files</h3>
<p>If set to a true value, during installation any files listed in a &quot;remove_files&quot; file will be removed from the destination directories. This feature is for removing files that have been deleted or moved in the current version and leaving the old version in place when upgrading can cause problems.</p>
<p>RTx looks for a &quot;remove_files&quot; file in the etc/upgrade directory of the distribution. The format of the &quot;remove_files&quot; file is as follows:</p>

<pre>    package Module::Install::RTx;
    @remove_files = qw(
    html/dir/file_to_remove
    );
    1;
</pre>
<p>The file locations are relative to the distribution. The destination directory prefix is added automatically.</p> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>Us the full name when calling RTx method in Makefile.PL; while RTx('Foo') was once supported, it is no longer.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>RTHOME</dt> 
<dd>Path to the RT installation that contains a valid <i>lib/RT.pm</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To install an extension which makes use of this installer:</p>

<pre>    perl Makefile.PL RTHOME=/opt/rt6
</pre>
<p>This will install all subdirs into the $RT::LocalPluginPath dir as configured in RT::Generated.</p>
<p>To install an extension into the (vendor) plugin path:</p>

<pre>    perl Makefile.PL RTHOME=/opt/rt6 INSTALLDIRS=vendor
</pre>
<p>This will install all subdirs into the $RT::PluginPath which is specifically meant for plugins that are installed through other packaging utils like APT or RPM.</p> <h2>SEE ALSO</h2>
<p>Module::Install</p>
<p>&lt;http://www.bestpractical.com/rt/&gt;</p> <h2>AUTHORS</h2>
<p>Best Practical Solutions</p>
<p>(Originally) Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004, 2007 by Audrey Tang &lt;cpan@audreyt.org&gt;. Copyright 2008-2026 Best Practical Solutions</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
