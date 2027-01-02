---
title: "asused(3)"
name: "asused"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asused/"
description: "asused – summaries address space used and according to the RIPE DB and REG."
---

<p>asused – summaries address space used and according to the RIPE DB and REG.</p> <h2>SYNOPSIS</h2>
<p>asused [--all] [--aw | --approval] [--overlap] [--status | --assign[--pipa] ] regid</p><pre><code>asused [--all] [--aw | [--approval] [--overlap] [--status | --assign [--pipa] ] [--regid regid] (prefix ...)</code></pre><p>asused [--&lt;options&gt;] regid | prefix</p><h2>DESCRIPTION</h2>
<p><b>asused</b> is a tool to summaries address space is registered in the RIPE database. For each allocated inetnum object a summary of used and free address space is printed. A grant total summary for all prefixes is also provided. If there are no errors in locating allocations and and assignments under an allocation. In in the total % are calculated on total allocations.</p>
<p>where:</p>
<p><i>regid</i> is name of registry as in registry database.</p>
<p><i>prefix</i> is allocation as in whois database. e.g. a.b.c/16 . Prefix is queried whois DB to find all Less specific matches inetnum with <i>na</i> as netname is interpreted as allocation and summerize the allocation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--assign</b> print all assignments under allocations, size, date and net name . Summary of assignments. And free address space. Summary of status attribute.</dt> 
 
<dt><b>--all</b> this same as three options <b>--overlap</b> <b>--status</b> <b>--aw</b>.</dt> 
 
<dt><b>--approval</b> Check the all networks in allocations are valid or not. Print valid and invalid networks. <b>--aw</b> only print invalid networks.</dt> 
 
<dt><b>--aw</b> Check the all networks in allocations are valid or not. Print only Invalid networks. <b>--approval</b> will print valid and invalid.</dt> 
 
<dt><b>--contacts</b> print admin-c/tech-c for all inetnums</dt> 
 
<dt><b>--help</b> Shows the usage of <b>asused</b>.</dt> 
 
<dt><b>--overlap</b> print the details of overlapping assignments. Summary of overlap per assignment is printed at the end.</dt> 
 
<dt><b>--reg</b> <i>regid</i>. regid to locate the allocation. Netname of allocation is same as regid, translating the first '.' to '-' IN upper case. If not specified uses i2r to get regid.</dt> 
 
<dt><b>--status</b> show assignments under allocations with wrong status attribute other than ASSIGNED PA or PI. <b>MISSING</b> for missing status. size and net name. Summary of assignments. No of Assignment(s) , No Assignments with status ASSIGNED PA or ASSIGNED PI, No Assignments with status <b>ASSIGNED PI</b>,No Assignments, No Assignments with Missing status attribute,No Assignments with other values status attribute, none of other . Warnings on assignments.</dt> 

</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>as3-option</b></dt> 

</dl> <dl> 
<dt><b>--port</b> <i>port</i> query another whois server on the <i>port</i>. Default is 43.</dt> 
 
<dt><b>--host</b> <i>whoishost</i> query another whois server. Default is whois.ripe.net. Can query only to RIPE whois server. Server version tested '2.1'</dt> 
 
<dt><b>--na</b> <i>netname</i> show event table for approval of <i>netname</i>. Used with <b>--aw</b> or <b>--approval</b></dt> 
 
<dt><b>-pipa</b> additional flag to the <b>--assign</b> option to print allocation status in output. PA is for ALLOCATED PA, PI - ALLOCATED PI, UN for UNSPECIFED, <b>--</b> is for missed <b>status</b> field.</dt> 
 
<dt><b>--version</b> print version of asused.</dt> 

</dl>  <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>No allocations from reg</b> Could not locate any allocations in use from registry.</dt> 
 
<dt><b>No allocations from DB</b> No inetnum object was recognized as allocation in the RIPE Database.</dt> 
 
<dt><b> % No entries found for the selected source(s).</b> No assignment(s) found under the allocation. May be a new allocation or allocation which has no objects in RIPE DB. Not sure to treat as 100 % free.</dt> 
 
<dt><b>ERROR MISMATCH Netname regid</b> RIPE DB <b>Netame</b> attribute has mismatch with <i>na</i> or regid.</dt> 
 
<dt><b>ERROR STATUS</b> May be incorrect status attribute in the RIPE DB, Valid status ALLOCATED (PA|PI|UNSPECIFIED)</dt> 
 
<dt><b>ERROR mnt-by</b>Invalid &lt;mnt-by&gt; attribute in RIPE DB expecting RIPE-NCC-MNT|RIPE-NCC-HM-MNT|RIPE-NCC-HM-PI-MNT</dt> 
 
<dt><b>Inconsistent with </b><b><i>inetnum</i></b> Encountered two inetnum objects with same logical start and end. Logical interpretation of inetnum a.b.c.0 =&gt; a.b.c.0 - a.b.c.255; a.b.c.0 - a.b.d.0 =&gt; a.b.c.0 - a.b.d.255</dt> 
 
<dt><b>Classfull notation</b> Intrepreted as class full object. Check if no of address are counted correctly.</dt> 
 
<dt><b>Multiple inetnum</b> When tried to locate an allocation inetnum object for <i>regid</i> <i>prefix</i> from RIPE DB with option -L -F -T <i>prefix</i> returned multiple objects. Every prefix can have only one allocation object.</dt> 
 
<dt><b>NOT Counted Assignment</b> If the assignment is outside the boundaries of allocation. It was returned by -M query RIPE whois server.</dt> 
 
<dt><b>Invalid inetnum</b> Logical interpretation of inetnum fails. Probably can not identify start, end of end &lt; start.</dt> 
 
<dt><b>Assignments has Invalid Date</b> one of the dates of inetnum in the changed attribute is invalid.</dt> 

</dl> <h2>REQUIRES</h2>
<p>Perl 5.00404 or later. Connection to RIPE whois server V 2.1, Perl Modules Socket Getopt::Long, regread, ipv4pack</p> <h2>BUGS</h2>
<p>Could give incorrect summary if logical interpretation of Inetnum is not exact a.b.c.0 - a.b.c.0 is intended to be an assignment of size 1 IP No.</p>
<p><b>Out of memory!</b> Noticed that when the no of assignments are very large, like 5000+ per allocation default data segment size of BSDI 3.1 is not enough. Increasing to 64 M Bytes may help. in bash shell <b>ulimit -d 65536</b> eg. de.schlund</p>
<p><b>IANA Delegated blocks smaller than /8</b> If the allocations are outside 192,193,194,195,212 /8 and LIR allocation is same inetnum as in /ncc/ip-reg/delegations asused2 will return <i>No allocations in RIPE DB</i>. eg. de.callisto</p> <h2>SEE ALSO</h2>
<p>whois reg i2r regread Reg::Asused Reg::Approved Net::RIPEWhois</p> <h2>AUTHOR</h2>
<p>Antony Antony &lt;antony@ripe.net&gt; . RIPE NCC software group. &lt;softies@ripe.net&gt;</p>
