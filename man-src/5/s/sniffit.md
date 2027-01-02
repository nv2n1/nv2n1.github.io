---
title: "sniffit(5)"
name: "sniffit"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sniffit/"
description: "sniffit – configuration file for sniffit (name arbitrary)"
---

<p>sniffit – configuration file for sniffit (name arbitrary)</p>
 <h2>DESCRIPTION</h2>
<p>This page describes the format for the config file for <b>sniffit</b> (see <b>sniffit</b>(8) ). This file allows you to specify in great detail witch packets should be processed by <b>sniffit.</b> This file also controls (or will control) some functions for the continuous logging ('-L' option).</p>
<p>A <b>sniffit</b> config file might look like (Be sure to end it with a BLANK line):</p>
<dl> 
 
<dd> <pre># Sniffit Sample Config file -- Brecht Claerhout
logfile /var/log/sniffit.today.log
# First select all packets!
select both mhosts 1
select both mhosts 2
# Now deselect all packets from/to those damn 'surfers'
deselect both port 80
deselect both port 8001</pre> </dd>
</dl>
<p>This file will tell <b>sniffit</b> to process all packets on the subnet except those FROM/TO ports 80 and 8001 (thus we don't want logs of those mass WWW connections witch turn our logs unreadable).</p>
 <h2>GLOBAL FORMAT</h2>
<p>The file consists of lines, lines are formed by fields, fields are separated with SPACES (NO TABS). Unix comment lines (starting with '#' are allowed). So this gives us:</p>
<dl> 
 
<dd>&lt;field1&gt; &lt;field2&gt; &lt;field3&gt; &lt;field4&gt; &lt;field5&gt;  </dd>
</dl> <h2>FIELD FORMAT</h2>
<dl> 
<dt>&lt;field1&gt;</dt> 
<dd><b>select</b> - <b>Sniffit</b> will look for packets that match the following description (other fields)</dd> 
 
<dd><b>deselect</b> - <b>Sniffit</b> will ignore packets that match the description</dd> 
 
<dd><b>logfile</b> - change the logfile name to &lt;field2&gt; instead of the default 'sniffit.log'  </dd> 
<dt>&lt;field2&gt;</dt> 
<dd><b>from</b> - Packets FROM the host matching the following desc. are considered.</dd> 
 
<dd><b>to</b> - similar, Packets TO the....</dd> 
 
<dd><b>both</b> - similar, Packets FROM or TO the....</dd> 
 
<dd><b>a filename</b> - as an argument of 'logfile' in &lt;field1&gt;  </dd> 
<dt>&lt;field3&gt;</dt> 
<dd><b>host</b> - The (de)selection criteria involves a hostname.</dd> 
 
<dd><b>port</b> - similar, ... a portnumber</dd> 
 
<dd><b>mhosts</b> - The (de)selection criteria involves multiple-hosts, like with the wildcards in 0.3.0, but without the 'x'  </dd> 
<dt>&lt;field4&gt;</dt> 
<dd>Either a hostname, a portnumber, a service name or a number-dot partial notation indicating multiple hosts depending on &lt;field3&gt; (service names like 'ftp' are resolved as the services available present on the host that runs Sniffit, and translated into a port nr)  </dd> 
<dt>&lt;field5&gt;</dt> 
<dd>A portnumber, if &lt;field3&gt; was 'host' or 'mhosts' (optional, if not filled in, all ports are going to be (de)selected)  </dd>
</dl> <h2>FILE INTERPRETING</h2>
<p>The config file is interpreted SEQUENTIAL, so watch it, don't mix lines in a file. Example:</p>
<dl> 
 
<dd> <pre>      select both mhosts 100.100.12.
      deselect both port 80
      select both host 100.100.12.2
This file will get you the packets:
      a) Send by hosts '100.100.12.*'
      b) EXCEPT the WWW packets
      c) BUT showing the WWW packets concerning
         100.100.12.2</pre> </dd> 
 
<dd> <pre>      select both mhosts 100.100.12.
      select both host 100.100.12.2
      deselect both port 80
Will give you the packets (probably unwanted result):
      a) Send by hosts '100.100.12.*'
      b) Send from/to 100.100.12.2 (useless line)
      c) deselecting all WWW packets on the subnet
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Brecht Claerhout &lt;coder@reptile.rug.ac.be&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>sniffit</b>(8)</p>
