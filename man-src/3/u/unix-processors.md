---
title: "Unix::Processors(3)"
name: "unix-processors"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unix-processors/"
description: "Unix::Processors – Interface to processor (CPU) information"
---

<p>Unix::Processors – Interface to processor (CPU) information</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unix::Processors;
  my $procs = new Unix::Processors;
  print "There are ", $procs-&gt;max_online, " CPUs at ", $procs-&gt;max_clock, "\n";
  if ($procs-&gt;max_online != $procs-&gt;max_physical) {
      print "Hyperthreading between ",$procs-&gt;max_physical," physical CPUs.\n";
  }
  (my $FORMAT =   "%2s  %-8s     %4s    \n") =~ s/\s\s+/ /g;
  printf($FORMAT, "#", "STATE", "CLOCK",  "TYPE", );
  foreach my $proc (@{$procs-&gt;processors}) {
      printf ($FORMAT, $proc-&gt;id, $proc-&gt;state, $proc-&gt;clock, $proc-&gt;type);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package provides accessors to per-processor (CPU) information. The object is obtained with the Unix::Processors::processors call. the operating system in a OS independent manner.</p>
<dl> 
<dt>max_online</dt> 
<dd>Return number of threading processors currently online. On hyperthreaded Linux systems, this indicates the maximum number of simultaneous threads that may execute; see max_physical for the real physical CPU count.</dd> 
<dt>max_physical</dt> 
<dd>Return number of physical processor cores currently online. For example, a single chip quad-core processor returns four.</dd> 
<dt>max_socket</dt> 
<dd>Returns the number of populated CPU sockets, if known, else the same number as max_physical. For example, a single chip quad-core processor returns one.</dd> 
<dt>max_clock</dt> 
<dd>Return the maximum clock speed across all online processors. Not all OSes support this call.</dd> 
<dt>processors</dt> 
<dd>Return an array of processor references. See the Unix::Processors::Info manual page. Not all OSes support this call.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>The latest version is available from CPAN and from &lt;http://www.veripool.org/&gt;.</p>
<p>Copyright 1999-2017 by Wilson Snyder. This package is free software; you you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Unix::Processors::Info, Sys::Sysconf</p>
