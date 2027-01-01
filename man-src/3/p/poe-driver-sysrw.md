---
title: "POE::Driver::SysRW(3)"
name: "poe-driver-sysrw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-driver-sysrw/"
description: "POE::Driver::SysRW – buffered, non-blocking I/O using sysread and syswrite"
---

<p>POE::Driver::SysRW – buffered, non-blocking I/O using sysread and syswrite</p> <h2>SYNOPSIS</h2>
<p>"SYNOPSIS" in POE::Driver illustrates how the interface works. This module is merely one implementation.</p><h2>DESCRIPTION</h2>
<p>This driver implements POE::Driver using sysread and syswrite.</p> <h2>PUBLIC METHODS</h2>
<p>POE::Driver::SysRW introduces some additional features not covered in the base interface.</p> <h3>new [BlockSize =&gt; OCTETS]</h3>
<p><b>new()</b> creates a new buffered I/O driver that uses <b>sysread()</b> to read data from a handle and <b>syswrite()</b> to flush data to that handle. The constructor accepts one optional named parameter, &quot;BlockSize&quot;, which indicates the maximum number of OCTETS that will be read at one time.</p>
<p>&quot;BlockSize&quot; is 64 kilobytes (65536 octets) by default. Higher values may improve performance in streaming applications, but the trade-off is a lower event granularity and increased resident memory usage.</p>
<p>Lower &quot;BlockSize&quot; values reduce memory consumption somewhat with corresponding throughput penalties.</p>

<pre>  my $driver = POE::Driver::SysRW-&gt;new;
  my $driver = POE::Driver::SysRW-&gt;new( BlockSize =&gt; $block_size );
</pre>
<p>Drivers are commonly instantiated within POE::Wheel constructor calls:</p>

<pre>  $_[HEAP]{wheel} = POE::Wheel::ReadWrite-&gt;new(
    InputHandle =&gt; \*STDIN,
    OutputHandle =&gt; \*STDOUT,
    Driver =&gt; POE::Driver::SysRW-&gt;new(),
    Filter =&gt; POE::Filter::Line-&gt;new(),
  );
</pre>
<p>Applications almost always use POE::Driver::SysRW, so POE::Wheel objects almost always will create their own if no Driver is specified.</p> <h3>All Other Methods</h3>
<p>POE::Driver::SysRW documents the abstract interface documented in POE::Driver. Please see POE::Driver for more details about the following methods:</p>
<dl> 
<dt>flush</dt> 
 
<dt>get</dt> 
 
<dt>get_out_messages_buffered</dt> 
 
<dt>put</dt> 

</dl> <h2>SEE ALSO</h2>
<p>POE::Driver, POE::Wheel.</p>
<p>Also see the SEE ALSO section of POE, which contains a brief roadmap of POE's documentation.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
