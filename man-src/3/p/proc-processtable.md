---
title: "Proc::ProcessTable(3)"
name: "proc-processtable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-processtable/"
description: "Proc::ProcessTable – Perl extension to access the unix process table"
---

<p>Proc::ProcessTable – Perl extension to access the unix process table</p> <h2>SYNOPSIS</h2>
<pre><code>  use Proc::ProcessTable;
  my $p = Proc::ProcessTable-&gt;new( 'cache_ttys' =&gt; 1 ); 
  my @fields = $p-&gt;fields;
  my $ref = $p-&gt;table;</code></pre><h2>DESCRIPTION</h2>
<p>Perl interface to the unix process table.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new ProcessTable object. The constructor can take the following flags: <p>enable_ttys -- causes the constructor to use the tty determination code, which is the default behavior. Setting this to 0 disables this code, thus preventing the module from traversing the device tree, which on some systems, can be quite large and/or contain invalid device paths (for example, Solaris does not clean up invalid device entries when disks are swapped). If this is specified with cache_ttys, a warning is generated and the cache_ttys is overridden to be false.</p> <p>cache_ttys -- causes the constructor to look for and use a file that caches a mapping of tty names to device numbers, and to create the file if it doesn't exist. This feature requires the Storable module. By default, the cache file name consists of a prefix <i>/tmp/TTYDEVS_</i> and a byte order tag. The file name can be accessed (and changed) via $Proc::ProcessTable::TTYDEVSFILE.</p> </dd> 
<dt>fields</dt> 
<dd>Returns a list of the field names supported by the module on the current architecture.</dd> 
<dt>table</dt> 
<dd>Reads the process table and returns a reference to an array of Proc::ProcessTable::Process objects. Attributes of a process object are returned by accessors named for the attribute; for example, to get the uid of a process just do: <p>$process-&gt;uid</p> <p>The priority and pgrp methods also allow values to be set, since these are supported directly by internal perl functions.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre> # A cheap and sleazy version of ps
 use Proc::ProcessTable;
 my $FORMAT = &quot;%-6s %-10s %-8s %-24s %s\n&quot;;
 my $t = Proc::ProcessTable-&gt;new;
 printf($FORMAT, &quot;PID&quot;, &quot;TTY&quot;, &quot;STAT&quot;, &quot;START&quot;, &quot;COMMAND&quot;); 
 foreach my $p ( @{$t-&gt;table} ){
   printf($FORMAT, 
          $p-&gt;pid, 
          $p-&gt;ttydev, 
          $p-&gt;state, 
          scalar(localtime($p-&gt;start)), 
          $p-&gt;cmndline);
 }
 # Dump all the information in the current process table
 use Proc::ProcessTable;
 my $t = Proc::ProcessTable-&gt;new;
 foreach my $p (@{$t-&gt;table}) {
  print &quot;--------------------------------\n&quot;;
  foreach my $f ($t-&gt;fields){
    print $f, &quot;:  &quot;, $p-&gt;{$f}, &quot;\n&quot;;
  }
 }
</pre> <h2>CAVEATS</h2>
<p>Please see the file README in the distribution for a list of supported operating systems. Please see the file PORTING for information on how to help make this work on your OS.</p> <h2>AUTHOR</h2>
<p>J. Bargsten, D. Urist</p> <h2>SEE ALSO</h2>
<p>Proc::ProcessTable::Process, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
