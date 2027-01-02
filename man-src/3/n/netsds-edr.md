---
title: "NetSDS::EDR(3)"
name: "netsds-edr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-edr/"
description: "NetSDS::EDR – read/write Event Details Records"
---

<p>NetSDS::EDR – read/write Event Details Records</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::EDR;
        my $edr = NetSDS::EDR-&gt;new(
                filename =&gt; '/mnt/billing/call-stats.dat',
        );
        ...
        $edr-&gt;write(
                {
                callerid =&gt; '80441234567',
                clip =&gt; '89001234567',
                start_time =&gt; '2006-12-55 12:21:46',
                end_time =&gt; '2008-12-55 12:33:22'
                }
        );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::EDR&quot; module implements API for writing EDR (Event Details Record) files form applications.</p>
<p>EDR itself is set of structured data describing details of some event. Exact structure depends on event type and so hasn't fixed structure.</p>
<p>In NetSDS EDR data is written to plain text files as JSON structures one row per record.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd>Parameters: <p>* filename - EDR file name</p> <p>Example:</p>  <pre>    my $edr = NetSDS::EDR-&gt;new(
                filename =&gt; '/mnt/stat/ivr.dat',
        );
    </pre> </dd> 
<dt><b>write($rec1 [,$rec2 [...,$recN]])</b> - write EDR to file</dt> 
<dd>This methods converts records to JSON and write to file. Each record writing to one separate string. <p>Example:</p>  <pre>        $edr-&gt;write({from =&gt; '380441234567', to =&gt; '5552222', status =&gt; 'busy'});
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See &quot;samples&quot; directory.</p> <h2>TODO</h2>
<p>* Handle I/O errors when write EDR data.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
