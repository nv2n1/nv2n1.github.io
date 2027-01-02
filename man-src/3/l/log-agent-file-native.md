---
title: "Log::Agent::File::Native(3)"
name: "log-agent-file-native"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-file-native/"
description: "Log::Agent::File::Native – low-overhead IO::File"
---

<p>Log::Agent::File::Native – low-overhead IO::File</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::File::Native;
 my $fh = Log::Agent::File::Native-&gt;make(\*main::STDERR);</code></pre><h2>DESCRIPTION</h2>
<p>This class is a stripped down implementation of IO::File, to avoid using the IO::* hierarchy which does not work properly for my simple needs.</p>
<dl> 
<dt>make <i>glob</i></dt> 
<dd>This is the creation routine. Encapsulates the <i>glob</i> reference so that we can use object-oriented calls on it.</dd> 
<dt>print <i>args</i></dt> 
<dd>Prints <i>args</i> to the file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::File::Rotate</b>(3), <b>Log::Agent::Driver::File</b>(3).</p>
