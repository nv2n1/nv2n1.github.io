---
title: "Log::Agent::Rotate(3)"
name: "log-agent-rotate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-rotate/"
description: "Log::Agent::Rotate – parameters for logfile rotation"
---

<p>Log::Agent::Rotate – parameters for logfile rotation</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Rotate;
 my $policy = Log::Agent::Rotate-&gt;make(
     -backlog     =&gt; 7,
     -unzipped    =&gt; 2,
     -is_alone    =&gt; 0,
     -max_size    =&gt; 100_000,
     -max_time    =&gt; "1w",
     -file_perm   =&gt; 0666
 );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Log::Agent::Rotate&quot; class holds the parameters describing the logfile rotation policy, and is meant to be supplied to instances of &quot;Log::Agent::Driver::File&quot; via arguments in the creation routine, such as &quot;-rotate&quot;, or by using array references as values in the &quot;-channels&quot; hashref: See complementary information in Log::Agent::Driver::File.</p>
<p>As rotation cycles are performed, the current logfile is renamed, and possibly compressed, until the maximum backlog is reached, at which time files are deleted. Assuming a backlog of 5 and that the latest 2 files are not compressed, the following files can be present on the filesystem:</p>

<pre>    logfile           # the current logfile
    logfile.0         # most recently renamed logfile
    logfile.1
    logfile.2.gz
    logfile.3.gz
    logfile.4.gz      # oldest logfile, unlinked next cycle
</pre>
<p>The following <i>switches</i> are available to the creation routine <b>make()</b>, listed in alphabetical order, all taking a single integer value as argument:</p>
<dl> 
<dt><i>backlog</i></dt> 
<dd>The total amount of old logfiles to keep, besides the current logfile. <p>Defaults to 7.</p> </dd> 
<dt><i>file_perm</i></dt> 
<dd>The file permissions, given as an octal integer value, to supply to <b>sysopen()</b> during file creation. This value is modified during execution by the umask of the process. In most cases, it is good practice to leave this set to the default and let the user process controll the file permissions. <p>This option has no effect on Win32 systems.</p> <p>Defaults to 0666.</p> </dd> 
<dt><i>is_alone</i></dt> 
<dd>The argument is a boolean stating whether the program writing to the logfile will be the only one or not. This is a hint that drives some optimizations, but it is up to the program to <b>guarantee</b> that noone else will be able to write to or unlink the current logfile when set to <i>true</i>. <p>Defaults to <i>false</i>.</p> </dd> 
<dt><i>max_size</i></dt> 
<dd>The maximum logfile size. This is a threshold, which will cause a logfile rotation cycle to be performed, when crossed after a write to the file. If set to 0, this threshold is not checked. <p>Defaults to 1 megabyte.</p> </dd> 
<dt><i>max_time</i></dt> 
<dd>The maximum time in seconds between the moment we opened the file and the next rotation cycle occurs. This threshold is only checked after a write to the file. <p>The value can also be given as a string, postfixed by one of the following letters to specify the period unit (e.g. &quot;3w&quot;):</p>  <pre>    Letter   Unit
    ------   -------
       m     minutes
       h     hours
       d     days
       d     days
       w     weeks
       M     months (30 days of 24 hours)
       y     years
    </pre> <p>Defaults to 0, meaning it is not checked.</p> </dd> 
<dt><i>max_write</i></dt> 
<dd>The maximum amount of data we can write to the logfile. Like &quot;max_size&quot;, this is a threshold, which is only checked after a write to the logfile. This is not the total logfile size: if several programs write to the same logfile and &quot;max_size&quot; is not used, then the logfiles may never be rotated at all if none of the programs write at least &quot;max_write&quot; bytes to the logfile before exiting. <p>Defaults to 0, meaning it is not checked.</p> </dd> 
<dt><i>single_host</i></dt> 
<dd>The argument is a boolean stating whether the access to the logfiles will be made from one single host or not. This is a hint that drives some optimizations, but it is up to the program to <b>guarantee</b> that it is accurately set. <p>Defaults to <i>false</i>, which is always a safe value.</p> </dd> 
<dt><i>unzipped</i></dt> 
<dd>The amount of old logfiles, amongst the most recent ones, that should not be compressed but be kept as plain files. <p>Defaults to 1.</p> </dd>
</dl>
<p>To test whether two configurations are strictly identical, use <b>is_same()</b>, as in:</p>

<pre>    print &quot;identical\n&quot; if $x-&gt;is_same($y);
</pre>
<p>where both $x and $y are &quot;Log::Agent::Rotate&quot; objects.</p>
<p>All the aforementioned switches also have a corresponding querying routine that can be issued on instances of the class to get their value. It is not possible to modify those attributes.</p>
<p>For instance:</p>

<pre>    my $x = Log::Agent::Rotate-&gt;make(...);
    my $mwrite = $x-&gt;max_write();
</pre>
<p>would get the configured <i>max_write</i> threshold.</p> <h2>AUTHORS</h2>
<p>Originally written by Raphael Manfredi (Raphael_Manfredi@pobox.com), currently maintained by Mark Rogaski (mrogaski@cpan.org).</p>
<p>Thanks to Chris Meshkin for his suggestions on file permissions.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000, Raphael Manfredi.</p>
<p>Copyright (c) 2002-2015, Mark Rogaski; all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0, a copy of which can be found with perl.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Artistic License 2.0 for more details.</p>
<p>http://www.perlfoundation.org/artistic_license_2_0</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Driver::File</b>(3), <b>Log::Agent::Rotate::File</b>(3).</p>
