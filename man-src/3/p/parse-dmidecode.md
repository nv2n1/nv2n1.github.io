---
title: "Parse::DMIDecode(3)"
name: "parse-dmidecode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dmidecode/"
description: "Parse::DMIDecode – Interface to SMBIOS using dmidecode"
---

<p>Parse::DMIDecode – Interface to SMBIOS using dmidecode</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use Parse::DMIDecode ();
 
 my $decoder = new Parse::DMIDecode;
 $decoder-&gt;probe; # Actively probe using dmidecode
  
 # Manually supply your own dmidecode output to be parsed
 # $decoder-&gt;parse(qx(sudo /usr/sbin/dmidecode));
  
 printf("System: %s, %s",
         $decoder-&gt;keyword("system-manufacturer"),
         $decoder-&gt;keyword("system-product-name"),
     );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an OO interface to SMBIOS information through the <i>dmidecode</i> command which is known to work under a number of Linux, BSD and BeOS variants.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $decoder = Parse::DMIDecode-&gt;new(
                     dmidecode =&gt; &quot;/usr/sbin/dmidecode&quot;,
                     nowarnings =&gt; 1,
                 );
</pre>
<p>This is the constructor method to create a Parse::DMIDeocde object. It accepts two optional arguments; &quot;dmidecode&quot; and &quot;nowarnings&quot;.</p>
<p>The &quot;dmidecode&quot; argument specifies the full path and filename of the <i>dmodecode</i> command that should used by the &quot;probe&quot; method.</p>
<p>The &quot;nowarnings&quot; argument instructs Parse::DMIDecode not to emit any parser warnings.</p> <h3>probe</h3>
<pre> $decoder-&gt;probe;
</pre>
<p>This method executes an active probe to gather information using the <i>dmidecode</i> command. It does not accept any arguments.</p> <h3>parse</h3>
<pre> my $raw = qx(sudo /usr/sbin/dmidecode);
 $decoder-&gt;prase($raw);
</pre>
<p>This method is a passive alternative to the &quot;probe&quot; method. It accepts a single string argument which should contain output from the <i>dmidecode</i> command, which it will parse.</p> <h3>keyword</h3>
<pre> my $serial_number = $decoder-&gt;keyword(&quot;system-serial-number&quot;);
</pre> <h3>keywords</h3>
<pre> my @keywords = $decoder-&gt;keywords;
 my @bios_keywords = $decoder-&gt;keywords(&quot;bios&quot;);
 
 for my $keyword (@bios_keywords) {
     printf(&quot;%s =&gt; %s\n&quot;,
             $keyword,
             $decoder-&gt;keyword($keyword)
         );
 }
</pre> <h3>handle_addresses</h3>
<pre> my @addresses = $decoder-&gt;handle_addresses;
</pre> <h3>get_handles</h3>
<pre> use Parse::DMIDecode::Constants qw(@TYPES);
 
 # Available groups to query: bios, system, baseboard,
 #    chassis, processor, memory, cache, connector, slot
 for my $handle ($decoder-&gt;get_handles( group =&gt; &quot;memory&quot; )) {
     printf(&quot;&gt;&gt; Found handle at %s (%s):\n%s\n&quot;,
             $handle-&gt;address,
             $TYPES[$handle-&gt;dmitype],
             $handle-&gt;raw
         );
 }
</pre>
<p>See Parse::DMIDecode::Handle for accessor method documentation for handle objects.</p> <h3>smbios_version</h3>
<pre> my $smbios_version = $decoder-&gt;smbios_version;
</pre>
<p>Returns the SMBIOS version number.</p> <h3>dmidecode_version</h3>
<pre> my $dmidecode_version = $decoder-&gt;dmidecode_version;
</pre>
<p>Returns the version number of the copy of <i>dmidecode</i> that was used to create the source data that was parsed. This value may not be available when using older versions of <i>dmidecode</i>.</p> <h3>table_location</h3>
<pre> my $memory_address = $decoder-&gt;table_location;
</pre> <h3>structures</h3>
<pre> my $total_structures = $decoder-&gt;structures;
</pre> <h2>SEE ALSO</h2>
<p>Parse::DMIDecode::Handle, Parse::DMIDecode::Constants, Parse::DMIDecode::Examples, examples/*.pl, &lt;http://search.cpan.org/src/NICOLAW/Parse-DMIDecode-0.03/examples/&gt;, &lt;http://www.nongnu.org/dmidecode/&gt;, &lt;http://linux.dell.com/libsmbios/&gt;, &lt;http://sourceforge.net/projects/x86info/&gt;, &lt;http://www.dmtf.org/standards/smbios&gt;, <b><a href="/docs/linux/man/8-biosdecode/">biosdecode</a></b>(8), <b><a href="/docs/linux/man/8-dmidecode/">dmidecode</a></b>(8), <b><a href="/docs/linux/man/8-vpddecode/">vpddecode</a></b>(8)</p> <h2>VERSION</h2>
<p>$Id: DMIDecode.pm 1004 2007-03-11 12:43:25Z nicolaw $</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt;</p>
<p>&lt;http://perlgirl.org.uk&gt;</p>
<p>If you like this software, why not show your appreciation by sending the author something nice from her Amazon wishlist ?</p>
<p>&lt;http://www.amazon.co.uk/gp/registry/1VZXC59ESWYK0?sort=priority&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006,2007 Nicola Worthington.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
