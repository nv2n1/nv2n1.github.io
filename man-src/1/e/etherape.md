---

title: "etherape(1)"
name: "etherape"
section: "1"
letter: "e"
url: "/docs/linux/man/1-etherape/"
description: "etherape – graphical network traffic browser"
---

<p>etherape – graphical network traffic browser</p> <h2>SYNOPSIS</h2>
<pre><code>etherape [ -d ] [ -f filter ] [ --final-export outfile ] [ --glade-file interfacefile ] [ -i interface ] [ -l maxnodes ] [ -m operating mode ] [ --max-delay delay ] [ --min-delay delay ] [ -n ] [ -P column file ] [ -q ] [ -r inputfile ] [ -s ] [ --signal-export outfile ] [ -Z user ]</code></pre><h2>DESCRIPTION</h2>
<p><b>EtherApe</b> is a network traffic browser. It displays network activity graphically. It uses GNOME libraries as its user interface, and libpcap, a packet capture and filtering library.</p> <h2>OPTIONS</h2>
<p>These options can be supplied to the command:</p>
<dl> 
<dt><b>-d, --diagram-only</b></dt> 
<dd>don't display any node text identification</dd> 
<dt><b>-f, --filter </b>&lt;capture filter&gt;</dt> 
<dd>set capture filter</dd> 
<dt><b>--final-export </b>&lt;export file name&gt;</dt> 
<dd>when replaying, export to named file at end of replay</dd> 
<dt><b>--glade-file </b>&lt;file name&gt;</dt> 
<dd>loads interface definitions from the specified GtkBuilder file instead of the default one.</dd> 
<dt><b>-i, --interface </b>&lt;interface name&gt;</dt> 
<dd>set interface to listen to</dd> 
<dt><b>-l, --node-limit </b>&lt;number&gt;</dt> 
<dd>sets the maximum number of node visible</dd> 
<dt><b>-m, --mode </b>&lt;link|ip|tcp&gt;</dt> 
<dd>set mode of operation (default is ip)</dd> 
<dt><b>--max-delay </b>&lt;delay in ms&gt;</dt> 
<dd>caps timestamps to the provided delay when replaying a capture file.</dd> 
<dt><b>--min-delay </b>&lt;delay in ms&gt;</dt> 
<dd>provides a minimum to inter-packet delay when replaying a capture file.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>don't convert addresses to names, disables name resolution.</dd> 
<dt><b>--no-display</b></dt> 
<dd>calculate statistics, but don't display nodes. If replaying, exit at end. It's a quick way to calculate statistics, export data or generate a report.</dd> 
<dt><b>-P, --position </b>&lt;file name with list of nodes and columns&gt;</dt> 
<dd>Activate column positioning with the named file. Manually position nodes in virtual columns using the named file content. See <b>Column Positioning.</b></dd> 
<dt><b>-q</b>,<b>--quiet</b></dt> 
<dd>disables informational messages.</dd> 
<dt><b>-r, --replay-file </b>&lt;file name&gt;</dt> 
<dd>sets input file to replay</dd> 
<dt><b>-s</b></dt> 
<dd>Don't move nodes around. Doesn't work very well with changing nodes, so it will be removed in a future release. <b>Deprecated.</b></dd> 
<dt><b>--signal-export </b>&lt;export file name&gt;</dt> 
<dd>if specified, enables signal USR1 handling. On receiving USR1, EtherApe will dump its state to the named XML or JSON file. The Export file format is selected in the Preferences dialog. <p>Beware! the file will be overwritten without asking!</p> </dd> 
<dt><b>-Z, --relinquish-privileges &lt;user&gt;</b></dt> 
<dd>run everything but privileged packet-capture operations under the user ID and group ID of the given user.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>show a brief help message</dd>
</dl> <h2>COLUMN POSITIONING</h2>
<p>With option <b>-P|--position</b> EtherApe reads a file specifying positions of some nodes. The input file takes the format of: <br/> node.mydomain.com 1 <br/> router1.mydomain.com 2 <br/> router2.mydomain.com 2 <br/> 172.16.2.[0-9]* 1 <br/> .*.mydomain.com 1 <br/> ff02:.* 2 <br/> fe80:.* 1</p>
<p>The first column is a regex of either the FQDN or the IP address.</p>
<p>The second column is a number indicating the &quot;column&quot; that the node will be positioned in the display with column 1 being on the far left. Up to 1000 columns are permitted.</p>
<p>Instead of being arranged in a circle the nodes are displayed in columns. This is quite useful for arranging nodes so that you can see nodes on the &quot;inside&quot; of your network on the left and the public internet nodes (anything not specified in the config file) on the right.</p>
<p>The input file above will cause 3 columns to display. Nodes with FQDN containing mydomain.com, those in the 172.16.2.0/24 subnet, and link local IPv6 addresses will be in the left column. 2 &quot;routers&quot;, and IPv6 multicast will be in the center column and everything else will be in the right column.</p>
<p>Column locations are determined by the first match while searching from the top of the input. Overlapping regex's can be used with the understanding that the first match will determine the location. The broadest regex's should be near the bottom of the position specification.</p> <h2>SIGNALS</h2>
<dl> 
<dt><b>USR1</b></dt> 
<dd>on receipt of signal USR1, and if enabled with --signal-export, EtherApe will dump its state to the chosen XML or JSON file. <p>Beware! the file will be overwritten without asking!</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>APE_DEBUG=</b>normal|info|debug</dt> 
<dd>controls debug output verbosity. Debug information are printed on standard output.</dd>
</dl> <h2>FILES</h2>
<p>Etherape will use <i>/etc/ethers</i> if there is one to convert MAC addresses to names and <i>/etc/services</i> to associate TCP/UDP port numbers to protocol names.</p>

 <h2>SEE ALSO</h2>
<p>The EtherApe webpage at http://etherape.sourceforge.io/</p>
 <h2>AUTHORS</h2>
<p>Juan Toledo &lt;toledo@users.sourceforge.net&gt;</p>
<p>Riccardo Ghetta &lt;bchiara@users.sourceforge.net&gt;</p>
