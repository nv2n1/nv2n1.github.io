---

title: "snmptable(1)"
name: "snmptable"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmptable/"
description: "snmptable – retrieve an SNMP table and display it in tabular form"
---

<p>snmptable – retrieve an SNMP table and display it in tabular form</p> <h2>SYNOPSIS</h2>
<pre><code>snmptable [COMMON OPTIONS] [-Cb] [-CB] [-Ch] [-CH] [-Ci] [-Cf STRING] [-Cw WIDTH] AGENT TABLE-OID</code></pre><h2>DESCRIPTION</h2>
<p><b>snmptable</b> is an SNMP application that repeatedly uses the SNMP GETNEXT or GETBULK requests to query for information on a network entity. The parameter TABLE-OID must specify an SNMP table.</p>
<p>AGENT identifies a target SNMP agent, which is instrumented to monitor the given objects. At its simplest, the AGENT specification will consist of a hostname or an IPv4 address. In this situation, the command will attempt communication with the agent, using UDP/IPv4 to port 161 of the given target host. See <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for a full list of the possible formats for AGENT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>COMMON OPTIONS</b></dt> 
<dd>Please see <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for a list of possible values for COMMON OPTIONS as well as their descriptions.</dd> 
<dt><b>-Cb</b></dt> 
<dd>Display only a brief heading. Any common prefix of the table field names will be deleted.</dd> 
<dt><b>-CB</b></dt> 
<dd>Do not use GETBULK requests to retrieve data, only GETNEXT.</dd> 
<dt><b>-Cc</b><i> CHARS</i></dt> 
<dd>Print table in columns of <i>CHARS</i> characters width.</dd> 
<dt><b>-Cf</b><i> STRING</i></dt> 
<dd>The string <i>STRING</i> is used to separate table columns. With this option, each table entry will be printed in compact form, just with the string given to separate the columns (useful if you want to import it into a database). Otherwise it is printed in nicely aligned columns.</dd> 
<dt><b>-Ch</b></dt> 
<dd>Display <i>only</i> the column headings.</dd> 
<dt><b>-CH</b></dt> 
<dd>Do not display the column headings.</dd> 
<dt><b>-Ci</b></dt> 
<dd>This option prepends the index of the entry to all printed lines.</dd> 
<dt><b>-Cl</b></dt> 
<dd>Left justify the data in each column.</dd> 
<dt><b>-Cr</b><i> REPEATERS</i></dt> 
<dd>For GETBULK requests, <i>REPEATERS</i> specifies the max-repeaters value to use. For GETNEXT requests, <i>REPEATERS</i> specifies the number of entries to retrieve at a time.</dd> 
<dt><b>-Cw</b><i> WIDTH</i></dt> 
<dd>Specifies the width of the lines when the table is printed. If the lines will be longer, the table will be printed in sections of at most <i>WIDTH</i> characters. If <i>WIDTH</i> is less than the length of the contents of a single column, then that single column will still be printed.</dd>
</dl>
<p>Note that <b>snmptable</b> REQUIRES an argument specifying the agent to query and exactly one OID argument, as described in the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page. This OID <b>must</b> be that of a MIB table object.</p> <h2>EXAMPLES</h2>
<p>$ snmptable -v 2c -c public localhost at.atTable</p>
<p>SNMP table: at.atTable RFC1213-MIB::atTable</p>
<p>atIfIndex atPhysAddress atNetAddress <br/> 1 8:0:20:20:0:ab 130.225.243.33</p>
<p>$ snmptable -v 2c -c public -Cf + localhost at.atTable</p>
<p>SNMP table: at.atTable</p>
<p>atIfIndex+atPhysAddress+atNetAddress 1+8:0:20:20:0:ab+130.225.243.33</p>

<pre>$ snmptable localhost -Cl -CB -Ci -OX -Cb -Cc 16 -Cw 64 ifTable
SNMP table: ifTable
Index           Descr           Type            Mtu             
Speed           PhysAddress     AdminStatus     OperStatus      
LastChange      InOctets        InUcastPkts     InNUcastPkts    
InDiscards      InErrors        InUnknownProtos OutOctets       
OutUcastPkts    OutNUcastPkts   OutDiscards     OutErrors       
OutQLen         Specific        
index: [1]
1               lo              softwareLoopbac 16436           
10000000                        up              up              
?               2837283786      3052466         ?               
0               0               ?               2837283786      
3052466         ?               0               0               
0               zeroDotZero     
index: [2]
2               eth0            ethernetCsmacd  1500            
10000000        0:5:5d:d1:f7:cf up              up              
?               2052604234      44252973        ?               
0               0               ?               149778187       
65897282        ?               0               0               
0               zeroDotZero     </pre> <h2>BUGS</h2>
<p>The test for <i>TABLE-OID</i> actually specifying a table is rather heuristic. Note also that the test requires the defining MIB file to be loaded.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5).</p>
