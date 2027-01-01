---
title: "Mon::SNMP(3)"
name: "mon-snmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mon-snmp/"
description: "Mon::SNMP – decode SNMP trap"
---

<p>Mon::SNMP – decode SNMP trap</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mon::SNMP;
    $trap = new Mon::SNMP;
    $trap-&gt;buffer($snmptrap);
    %traphash = $trap-&gt;decode;
    $error = $trap-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Mon::SNMP provides methods to decode SNMP trap PDUs. It is based on Graham Barr's Convert::BER module, and its purpose is to provide SNMP trap handling to &quot;mon&quot;.</p>
<p>It is not complete, so don't bother trying to use it unless you are ready to debug and write some code.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>creates a new Mon::SNMP object.</dd> 
<dt><b>buffer</b> ( buffer )</dt> 
<dd>Assigns a raw SNMP trap message to the object.</dd> 
<dt><b>decode</b></dt> 
<dd>Decodes a SNMP trap message, and returns a hash of the variable assignments for the SNMP header and trap protocol data unit of the associated message. The hash consists of the following members:  <pre>        version         =&gt;      SNMP version (1)
        community       =&gt;      community string
        ent_OID         =&gt;      enterprise OID of originating agent
        agentaddr       =&gt;      IP address of originating agent
        generic_trap    =&gt;      /COLDSTART|WARMSTART|LINKDOWN|LINKUP|AUTHFAIL|EGPNEIGHBORLOSS|ENTERPRISESPECIFIC/
        specific_trap   =&gt;      specific trap type (integer)
        timeticks       =&gt;      timeticks (integer)
        varbindlist     =&gt;      { oid1 =&gt; value, oid2 =&gt; value, ... }
    </pre> </dd>
</dl> <h2>ERRORS</h2>
<p>All methods return a hash with no elements upon errors which they detect, and the detail of the error is available from the</p> <h2>EXAMPLES</h2>
<pre>    use Mon::SNMP;
    $trap = new Mon::SNMP;
    $trap-&gt;buffer($snmptrap);
    %traphash = $trap-&gt;decode;
    foreach $oid (keys $traphash{&quot;varbindlist&quot;}) {
        $val = $traphash{&quot;varbindlist&quot;}{$oid};
        print &quot;oid($oid) = val($val)\n&quot;;
    }
</pre> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>Graham Barr's Convert::BER module.</p>  <h2>CAVEATS</h2>
<p>Mon::SNMP depends upon Convert::BER to do the real work.</p>
