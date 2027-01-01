---
title: "PDL::Dbg(3)"
name: "pdl-dbg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-dbg/"
description: "PDL::Dbg – functions to support debugging of PDL scripts"
---

<p>PDL::Dbg – functions to support debugging of PDL scripts</p> <h2>SYNOPSIS</h2>
<pre><code>       use PDL;
       use PDL::Dbg;
       $c = $x-&gt;slice("5:10,2:30")-&gt;px-&gt;diagonal(3,4);
       PDL-&gt;px;</code></pre><h2>DESCRIPTION</h2>
<p>These packages implements a couple of functions that should come in handy when debugging your PDL scripts. They make a lot of sense while you're doing rapid prototyping of new PDL code, let's say inside the perldl shell.</p> <h2>FUNCTIONS</h2> <h3>px</h3>
<p>Print info about an ndarray (or all known ndarrays)</p>

<pre>    pdl&gt; PDL-&gt;px
    pdl&gt; $y += $x-&gt;clump(2)-&gt;px('clumptest')-&gt;sumover
    pdl&gt; $x-&gt;px('%C (%A) Type: %T') # prints nothing unless $PDL::debug
    pdl&gt; $PDL::debug = 1
    pdl&gt;  $x-&gt;px('%C (%A) Type: %T')
    PDL (52433464) Type: Double
</pre>
<p>This function prints some information about ndarrays. It can be invoked as a class method (e.g. &quot;PDL-&gt;px&quot; ) or as an instance method (e.g. &quot;$pdl-&gt;px($arg)&quot;). If</p>
<dl> 
<dt>invoked as a class method</dt> 
<dd>it prints info about all ndarrays found in the current package (<i>excluding</i> &quot;my&quot; variables). This comes in quite handy when you are not quite sure which pdls you have already defined, what data they hold , etc. &quot;px&quot; is supposed to support inheritance and prints info about all symbols for which an isa($class) is true. An optional string argument is interpreted as the package name for which to print symbols:  <pre>  pdl&gt; PDL-&gt;px('PDL::Mypack')
    </pre> <p>The default package is that of the caller.</p> </dd> 
<dt>invoked as an instance method</dt> 
<dd>it prints info about that particular ndarray if $PDL::debug is true and returns the pdl object upon completion. It accepts an optional string argument that is simply prepended to the default info if it doesn't contain a &quot;%&quot; character. If, however, the argument contains a &quot;%&quot; then the string is passed to the &quot;info&quot; method to control the format of the printed information. This can be used to achieve customized output from &quot;px&quot;. See the documentation of &quot;PDL::info&quot; for further details.</dd>
</dl>
<p>The output of px will be determined by the default formatting string that is passed to the &quot;info&quot; method (unless you pass a string containing &quot;%&quot; to px when invoking as an instance method, see above). This default string is stored in $PDL::Dbg::Infostr and the default output format can be accordingly changed by setting this variable. If you do this you should also change the default title string that the class method branch prints at the top of the listing to match your new format string. The default title is stored in the variable $PDL::Dbg::Title.</p>
<p>For historical reasons &quot;vars&quot; is an alias for &quot;px&quot;.</p> <h3>vars</h3>
<p>Alias for &quot;px&quot;</p> <h2>BUGS</h2>
<p>There are probably some. Please report if you find any. Bug reports should be sent to the PDL mailing list pdl-general@lists.sourceforge.net.</p> <h2>AUTHOR</h2>
<p>Copyright(C) 1997 Christian Soeller (c.soeller@auckland.ac.nz). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
