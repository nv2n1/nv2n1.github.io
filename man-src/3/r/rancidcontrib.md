---
title: "rancidcontrib(3)"
name: "rancidcontrib"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rancidcontrib/"
description: "rancid – rancid Perl and Python modules"
---

<p>rancid – rancid Perl and Python modules</p> <h2>INTRODUCTION</h2>
<p>The <b>rancid</b> library provides functions for handling rancid.types configuration files, loading modules, and the basic global variables, variables from parsing rancid.types files, and output handling functions that are common to all rancid device modules, all of which are exported (in Perl terms) for use by those that import the module. Specifically, the library is used by <b><a href="/docs/linux/man/1-rancid/">rancid</a></b>(1), but it could be used by any Perl program for site-specific handling or additional automata.</p>
<p>Input handling functions: The <b>rancidcontrib</b> library contains functions for similar purposes, but are not part of the base rancid. Please see the text of the module itself for its documentation.</p>
<dl> 
<dt><b>RunCommand(*INPUT, *OUTPUT, command)</b></dt> 
<dd>Parse a single command that returns no required info; the output is dropped. This could be used as the processing function in a command definition in a rancid.types file.</dd>
</dl>
<p>Output handling functions:</p>

<dl> 
<dt><b>ProcessHistory([tag], [sort_function], [sort_function_argument], string)</b></dt> 
<dd>If the optional tag string and sort_function arguments are omitted, the string is output immediately. Otherwise, the strings are accumulated in a hash, by the hash key sort_function_argument, each time <b>ProcessHistory()</b> is called until the tag or sort_function changes, at which time the queue is flushed and the new string is handled. If sort_function had been supplied, it is called with the hash as its argument. <p>Note that if the hash key sort_function_argument exists, the new strings is appended to the existing hash value.</p> </dd> 
<dt><b>keysort(%hash)</b></dt> 
<dd>A sort routine that will sort on the keys of a hash as if it were a normal array. For example:  <pre>ProcessHistory(&quot;TAG&quot;,&quot;keysort&quot;,&quot;B0&quot;,&quot;!\n&quot;);
ProcessHistory(&quot;TAG&quot;,&quot;keysort&quot;,&quot;D0&quot;,&quot;!\n&quot;);</pre> <p>B0 and D0 are the sort keys.</p> </dd> 
<dt><b>valsort(%hash)</b></dt> 
<dd>A sort routine that will sort on the values of a hash as if it were a normal array.  <pre>ProcessHistory(&quot;TAG&quot;,&quot;valsort&quot;,&quot;&quot;,&quot;!B0\n&quot;);
ProcessHistory(&quot;TAG&quot;,&quot;valsort&quot;,&quot;&quot;,&quot;!D0\n&quot;);</pre> </dd> 
<dt><b>numsort(%hash)</b></dt> 
<dd>A numerical sort routine (ascending).</dd> 
<dt><b>ipsort(IPv4 dotted-quad/v6 address)</b></dt> 
<dd>A sort routine that will sort on the ip address when the IP address is anywhere in the strings.  <pre>ProcessHistory(&quot;TAG&quot;,&quot;ipsort&quot;,&quot;192.168.0.0&quot;,&quot;!B0\n&quot;);
ProcessHistory(&quot;TAG&quot;,&quot;ipsort&quot;,&quot;192.168.1.0&quot;,&quot;!D0\n&quot;);</pre> </dd> 
<dt><b>sortbyipaddr(XXX)</b></dt> 
<dd>A sort routine that will sort based upon IPv4/v6 addresses.</dd>
</dl>
<p>Please see the library code for exported variables.</p>
<p>Please see the <b><a href="/docs/linux/man/1-pydoc/">pydoc</a></b>(1) for documentation on the <b>rancid</b> Python module. It is equivalent to the Perl module, but in a Pythonic manner.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rancid/">rancid</a></b>(1), <b><a href="/docs/linux/man/5-rancid-types-conf/">rancid.types.conf</a></b>(5)</p>
