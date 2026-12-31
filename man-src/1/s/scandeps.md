---

title: "scandeps(1)"
name: "scandeps"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scandeps/"
description: "scandeps – Scan file prerequisites"
---

<p>scandeps – Scan file prerequisites</p> <h2>SYNOPSIS</h2>
<pre><code>    % scandeps *.pm          # Print PREREQ_PM section for *.pm
    % scandeps -e 'STRING'      # Scan an one-liner
    % scandeps -B *.pm       # Include core modules
    % scandeps -V *.pm       # Show autoload/shared/data files
    % scandeps -R *.pm       # Don't recurse
    % scandeps -C CACHEFILE  # use CACHEFILE to cache dependencies</code></pre><h2>DESCRIPTION</h2>
<p><i>scandeps</i> is a simple-minded utility that prints out the &quot;PREREQ_PM&quot; section needed by modules.</p>
<p>If the option &quot;-T&quot; is specified and you have <b>CPANPLUS</b> installed, modules that are part of an earlier module's distribution with be denoted with &quot;S&quot;; modules without a distribution name on CPAN are marked with &quot;?&quot;.</p>
<p>Also, if the &quot;-B&quot; option is specified, module belongs to a perl distribution on CPAN (and thus uninstallable by &quot;CPAN.pm&quot; or &quot;CPANPLUS.pm&quot;) are marked with &quot;C&quot;.</p>
<p>Finally, modules that has loadable shared object files (usually needing a compiler to install) are marked with &quot;X&quot;; with the &quot;-V&quot; flag, those files (and all other files found) will be listed before the main output. Additionally, all module files that the scanned code depends on but were not found (and thus not scanned recursively) are listed. These may include genuinely missing modules or false positives. That means, modules your code does not depend on (on this particular platform) but that were picked up by the heuristic anyway.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--eval</b>=<i>STRING</i></dt> 
<dd>Scan <i>STRING</i> as a string containing perl code.</dd> 
<dt><b>-c</b>, <b>--compile</b></dt> 
<dd>Compiles the code and inspects its %INC, in addition to static scanning.</dd> 
<dt><b>-x</b>, <b>--execute</b></dt> 
<dd>Executes the code and inspects its %INC, in addition to static scanning. You may use <b>--xargs</b> to specify @ARGV when executing the code.</dd> 
<dt><b>--xargs</b>=<i>STRING</i></dt> 
<dd>If <b>-x</b> is given, splits the &quot;STRING&quot; using the function &quot;shellwords&quot; from Text::ParseWords and passes the result as @ARGV when executing the code.</dd> 
<dt><b>-B</b>, <b>--bundle</b></dt> 
<dd>Include core modules in the output and the recursive search list.</dd> 
<dt><b>-R</b>, <b>--no-recurse</b></dt> 
<dd>Only show dependencies found in the files listed and do not recurse.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Verbose mode: Output all files found during the process; show dependencies between modules and availability. <p>Additionally, warns of any missing dependencies. If you find missing dependencies that aren't really dependencies, you have probably found false positives.</p> </dd> 
<dt><b>-C</b>, <b>--cachedeps</b>=<i>CACHEFILE</i></dt> 
<dd>Use CACHEFILE to speed up the scanning process by caching dependencies. Creates CACHEFILE if it does not exist yet.</dd> 
<dt><b>-T</b>, <b>--modtree</b></dt> 
<dd>Retrieves module information from CPAN if you have <b>CPANPLUS</b> installed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Module::ScanDeps, CPANPLUS::Backend, PAR</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Simon Cozens, for suggesting this script to be written.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004, 2005, 2006 by Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
