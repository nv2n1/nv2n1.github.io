---
title: "Module::Find(3)"
name: "module-find"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-find/"
description: "Module::Find – Find and use installed modules in a (sub)category"
---

<p>Module::Find – Find and use installed modules in a (sub)category</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::Find;
  # use all modules in the Plugins/ directory
  @found = usesub Mysoft::Plugins;
  # use modules in all subdirectories
  @found = useall Mysoft::Plugins;
  # find all DBI::... modules
  @found = findsubmod DBI;
  # find anything in the CGI/ directory
  @found = findallmod CGI;
  
  # set your own search dirs (uses @INC otherwise)
  setmoduledirs(@INC, @plugindirs, $appdir);
  
  # not exported by default
  use Module::Find qw(ignoresymlinks followsymlinks);
  
  # ignore symlinks
  ignoresymlinks();
  
  # follow symlinks (default)
  followsymlinks();</code></pre><h2>DESCRIPTION</h2>
<p>Module::Find lets you find and use modules in categories. This can be very useful for auto-detecting driver or plugin modules. You can differentiate between looking in the category itself or in all subcategories.</p>
<p>If you want Module::Find to search in a certain directory on your harddisk (such as the plugins directory of your software installation), make sure you modify @INC before you call the Module::Find functions.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>setmoduledirs(@directories)</dt> 
<dd>Sets the directories to be searched for modules. If not set, Module::Find will use @INC. If you use this function, @INC will <i>not</i> be included automatically, so add it if you want it. Set to undef to revert to default behaviour.</dd> 
<dt>&quot;@found = findsubmod Module::Category&quot;</dt> 
<dd>Returns modules found in the Module/Category subdirectories of your perl installation. E.g. &quot;findsubmod CGI&quot; will return &quot;CGI::Session&quot;, but not &quot;CGI::Session::File&quot; .</dd> 
<dt>&quot;@found = findallmod Module::Category&quot;</dt> 
<dd>Returns modules found in the Module/Category subdirectories of your perl installation. E.g. &quot;findallmod CGI&quot; will return &quot;CGI::Session&quot; and also &quot;CGI::Session::File&quot; .</dd> 
<dt>&quot;@found = usesub Module::Category&quot;</dt> 
<dd>Uses and returns modules found in the Module/Category subdirectories of your perl installation. E.g. &quot;usesub CGI&quot; will return &quot;CGI::Session&quot;, but not &quot;CGI::Session::File&quot; . <p>If any module dies during loading, usesub will also die at this point.</p> </dd> 
<dt>&quot;@found = useall Module::Category&quot;</dt> 
<dd>Uses and returns modules found in the Module/Category subdirectories of your perl installation. E.g. &quot;useall CGI&quot; will return &quot;CGI::Session&quot; and also &quot;CGI::Session::File&quot; . <p>If any module dies during loading, useall will also die at this point.</p> </dd> 
<dt>ignoresymlinks()</dt> 
<dd>Do not follow symlinks. This function is not exported by default.</dd> 
<dt>followsymlinks()</dt> 
<dd>Follow symlinks (default behaviour). This function is not exported by default.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt>0.01, 2004-04-22</dt> 
<dd>Original version; created by h2xs 1.22</dd> 
<dt>0.02, 2004-05-25</dt> 
<dd>Added test modules that were left out in the first version. Thanks to Stuart Johnston for alerting me to this.</dd> 
<dt>0.03, 2004-06-18</dt> 
<dd>Fixed a bug (non-localized $_) by declaring a loop variable in use functions. Thanks to Stuart Johnston for alerting me to this and providing a fix. <p>Fixed non-platform compatibility by using File::Spec. Thanks to brian d foy.</p> <p>Added setmoduledirs and updated tests. Idea shamelessly stolen from ...errm... inspired by brian d foy.</p> </dd> 
<dt>0.04, 2005-05-20</dt> 
<dd>Added POD tests.</dd> 
<dt>0.05, 2005-11-30</dt> 
<dd>Fixed issue with bugfix in PathTools-3.14.</dd> 
<dt>0.06, 2008-01-26</dt> 
<dd>Module::Find now won't report duplicate modules several times anymore (thanks to Uwe Völker for the report and the patch)</dd> 
<dt>0.07, 2009-09-08</dt> 
<dd>Fixed RT#38302: Module::Find now follows symlinks by default (can be disabled).</dd> 
<dt>0.08, 2009-09-08</dt> 
<dd>Fixed RT#49511: Removed Mac OS X extended attributes from distribution</dd> 
<dt>0.09, 2010-02-26</dt> 
<dd>Fixed RT#38302: Fixed META.yml generation (thanks very much to cpanservice for the help).</dd> 
<dt>0.10, 2010-02-26</dt> 
<dd>Fixed RT#55010: Removed Unicode BOM from Find.pm.</dd> 
<dt>0.11, 2012-05-22</dt> 
<dd>Fixed RT#74251: defined(@array) is deprecated under Perl 5.15.7. Thanks to Roman F, who contributed the implementation.</dd> 
<dt>0.12, 2014-02-08</dt> 
<dd>Fixed RT#81077: useall fails in taint mode Thanks to Aran Deltac, who contributed the implementation and test. <p>Fixed RT#83596: Documentation doesn't describe behaviour if a module fails to load Clarified documentation for useall and usesub.</p> <p>Fixed RT#62923: setmoduledirs(undef) doesn't reset to searching @INC Added more explicit tests. Thanks to Colin Robertson for his input.</p> </dd> 
<dt>0.13, 2015-03-09</dt> 
<dd>This release contains two contributions from Moritz Lenz: <p>Link to Module::Pluggable and Class::Factory::Util in &quot;SEE ALSO&quot;</p> <p>Align package name parsing with how perl does it (allowing single quotes as module separator)</p> <p>Also, added a test for meta.yml</p> </dd> 
<dt>0.14, 2019-12-25</dt> 
<dd>A long overdue update. Thank you for the many contributions! <p>Fixed RT#99055: Removed file readability check (pull request contributed by Moritz Lenz)</p> <p>Now supports @INC hooks (pull request contributed by Graham Knop)</p> <p>Now filters out filenames starting with a dot (pull request contributed by Desmond Daignault)</p> <p>Now uses strict (pull request contributed by Shlomi Fish)</p> <p>Fixed RT#122016: test/ files show up in metacpan (bug report contributed by Karen Etheridge)</p> </dd> 
<dt>0.15, 2019-12-26</dt> 
<dd>Fixed RT#127657 (bug report contributed by Karen Etheridge): Module::Find now uses @ModuleDirs (if specified) for loading modules. Previously, when using <b>setmoduledirs()</b> to set an array of directories that did not contain @INC, Module::Find would find the modules correctly, but load them from @INC.</dd> 
<dt>0.16, 2022-08-01</dt> 
<dd>Fixes an issue where symlink tests failed on systems that do not support creation of symlinks. The issue appears on Windows systems due to changed behaviour in &quot;File::Find&quot; described in perl5/issue #19995 &lt;https://github.com/Perl/perl5/issues/19995&gt; Symlink tests were previously skipped if symlink() is not available, and now also if creation of a symlink is not possible. <p>Fixes issue #9 &lt;https://github.com/crenz/Module-Find/issues/9&gt;. Note that on Windows system, the patch to &quot;File::Find&quot; from perl5/PR #20008 &lt;https://github.com/Perl/perl5/pull/20008&gt; will be required for proper operation.</p> </dd> 
<dt>0.17, 2025-02-16</dt> 
<dd>Fixes issue 13 &lt;https://github.com/crenz/Module-Find/issues/13&gt; / 148978 &lt;https://rt.cpan.org/Ticket/Display.html?id=148978&gt; where warnings where produced upon extracting the installation archive, which prevented installation under cpanm and other tools.</dd>
</dl> <h2>DEVELOPMENT NOTES</h2>
<p>The development repository for this module is hosted on GitHub: &lt;http://github.com/crenz/Module-Find/&gt;. Please report any bugs by opening an issue there.</p> <h2>SEE ALSO</h2>
<p>perl, Module::Pluggable, Class::Factory::Util</p> <h2>AUTHOR</h2>
<p>Christian Renz, &lt;crenz@web42.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2025 by Christian Renz &lt;crenz@web42.com&gt;. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
