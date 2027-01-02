---
title: "Test2::Plugin::MemUsage(3)"
name: "test2-plugin-memusage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-memusage/"
description: "Test2::Plugin::MemUsage – Collect and display memory usage information."
---

<p>Test2::Plugin::MemUsage – Collect and display memory usage information.</p> <h2>PLATFORM SUPPORT</h2>
<p>The plugin selects a memory collector based on $^O:</p>
<dl> 
<dt>Linux, Cygwin, GNU/kFreeBSD</dt> 
<dd>Reads &quot;/proc/PID/status&quot;. Reports rss, size (VmSize), and peak (VmPeak).</dd> 
<dt>macOS (darwin), *BSD, Solaris, AIX, HP-UX</dt> 
<dd>Shells out to &quot;ps -o rss=,vsz= -p $$&quot;. Reports rss and size; peak is NA unless BSD::Resource is installed (see below).</dd> 
<dt>MSWin32</dt> 
<dd>Uses Win32::Process::Memory if installed to call &quot;GetProcessMemoryInfo&quot;. Reports rss (WorkingSetSize), peak (PeakWorkingSetSize), and size (PagefileUsage).</dd> 
<dt>Other / fallback</dt> 
<dd>If BSD::Resource is installed, &quot;getrusage&quot; is used to fill in a peak RSS value when the primary collector did not provide one (or when no native collector matched the platform at all).</dd>
</dl>
<p>If no collector and no fallback applies, the plugin is a silent no-op.</p> <h2>DESCRIPTION</h2>
<p>This plugin will collect memory usage info from &quot;/proc/PID/status&quot; and display it for you when the test is done running.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Plugin::MemUsage;</code></pre><p>This is also useful at the command line for 1-time use:</p><pre><code>    $ perl -MTest2::Plugin::MemUsage path/to/test.t</code></pre><p>Output:</p><pre><code>    # rss:  36708kB
    # size: 49836kB
    # peak: 49836kB</code></pre><h2>SOURCE</h2>
<p>The source code repository for Test2-Plugin-MemUsage can be found at <i>https://github.com/Test-More/Test2-Plugin-MemUsage/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2019 Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
