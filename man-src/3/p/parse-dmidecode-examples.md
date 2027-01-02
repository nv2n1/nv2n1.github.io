---
title: "Parse::DMIDecode::Examples(3)"
name: "parse-dmidecode-examples"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dmidecode-examples/"
description: "Parse::DMIDecode::Examples – Examples using Parse::DMIDecode::Examples"
---

<p>Parse::DMIDecode::Examples – Examples using Parse::DMIDecode::Examples</p> <h2>EXAMPLES</h2> <h3>Example 1: Find the Number of Physical CPUs</h3>
<pre> use strict;
 use Parse::DMIDecode qw();
 
 my $dmi = Parse::DMIDecode-&gt;new( nowarnings =&gt; 1 );
 $dmi-&gt;probe;
 
 my $physical_cpus = 0;
 for my $handle ($dmi-&gt;get_handles(group =&gt; &quot;processor&quot;)) {
     my $type = ($handle-&gt;keyword(&quot;processor-type&quot;) or &quot;&quot;);
     next unless $type =~ /Central Processor/i;
 
     # Check the status of the cpu
     my $status = ($handle-&gt;keyword(&quot;processor-status&quot;) or &quot;&quot;);
     if ($status !~ /Unpopulated/i) {
         $physical_cpus++;
     }
 }
 
 printf(&quot;There %s %d physical %s in this machine.\n&quot;,
         ($physical_cpus == 1 ? &quot;is&quot; : &quot;are&quot;),
         $physical_cpus,
         ($physical_cpus == 1 ? &quot;CPU&quot; : &quot;CPUs&quot;),
     );
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Nicola Worthington.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
