---

title: "fwb_ipt(1)"
name: "fwb_ipt"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwb_ipt/"
description: "fwb_ipt – Policy compiler for iptables"
---

<p>fwb_ipt – Policy compiler for iptables</p> <h2>SYNOPSIS</h2>
<pre><code>fwb_ipt -fdata_file.xml [-4] [-6] [-V] [-dwdir] [-i] [-ooutput.fw] [-Ofw1_id,fw1_output.fw[,fw2_id,fw2_output.fw]] [-v] [-xc] [-xnN] [-xpN] [-xt] object_name</code></pre><h2>DESCRIPTION</h2>
<p><b>fwb_ipt</b> is a firewall policy compiler component of Firewall Builder (see <a href="/docs/linux/man/1-fwbuilder/">fwbuilder</a>(1)). Compiler reads objects definitions and firewall description from the data file specified with &quot;-f&quot; option and generates resultant iptables script. The script is written to the file with the name the same as the name of the firewall object, plus extension &quot;.fw&quot;.</p>
<p>The data file and the name of the firewall objects must be specified on the command line. Other command line parameters are optional.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-4</dt> 
<dd>Generate iptables script for IPv4 part of the policy. If any rules of the firewall refer to IPv6 addresses, compiler will skip these rules. Options &quot;-4&quot; and &quot;-6&quot; are exclusive. If neither option is used, compiler tries to generate both parts of the script, although generation of the IPv6 part is controlled by the option &quot;Enable IPv6 support&quot; in the &quot;IPv6&quot; tab of the firewall object advanced settings dialog. This option is off by default.  </dd> 
<dt>-6</dt> 
<dd>Generate iptables script for IPv6 part of the policy. If any rules of the firewall refer to IPv6 addresses, compiler will skip these rules.  </dd> 
<dt>-f FILE</dt> 
<dd>Specify the name of the data file to be processed.  </dd> 
<dt>-o output.fw</dt> 
<dd>Specify output file name  </dd> 
<dt>-O fw1_id,fw1_output.fw[,fw2_id,fw2_output.fw]</dt> 
<dd>The argument is a comma separated list of firewall object IDs and corresponding output file names. This option is used by fwbuilder GUI while compiling firewall clusters.  </dd> 
<dt>-d wdir</dt> 
<dd>Specify working directory. Compiler creates file with iptables script in this directory. If this parameter is missing, then iptables script will be placed in the current working directory.  </dd> 
<dt>-v</dt> 
<dd>Be verbose: compiler prints diagnostic messages when it works.  </dd> 
<dt>-V</dt> 
<dd>Print version number and quit.  </dd> 
<dt>-i</dt> 
<dd>When this option is present, the last argument on the command line is supposed to be firewall object ID rather than its name  </dd> 
<dt>-xc</dt> 
<dd>When output file name is determined automatically (i.e. flags -o or -O are not present), the file name is composed of the cluster name and member firewall name rather than just member firewall name. This is used mostly for testing when the same member firewall object can be a part of different clusters with different configurations.  </dd> 
<dt>-xt</dt> 
<dd>This flag makes compiler treat all fatal errors as warnings and continue processing rules. Generated configuration script most likely will be incorrect but will include error message as a comment; this flag is used for testing and debugging.  </dd> 
<dt>-xp N</dt> 
<dd>Debugging flag: this causes compiler to print detailed description of the policy rule number &quot;N&quot; as it precesses it, step by step.  </dd> 
<dt>-xn N</dt> 
<dd>Debugging flag: this causes compiler to print detailed description of the NAT rule number &quot;N&quot; as it precesses it, step by step.  </dd>
</dl> <h2>URL</h2>
<p>Firewall Builder home page is located at the following URL: <b>http://www.fwbuilder.org/</b></p>
 <h2>BUGS</h2>
<p>Please report bugs using bug tracking system on SourceForge:</p>
<p><b>http://sourceforge.net/tracker/?group_id=5314&amp;atid=105314</b></p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fwbuilder/">fwbuilder</a>(1),</b> <b><a href="/docs/linux/man/1-fwb_ipf/">fwb_ipf</a>(1),</b> <b><a href="/docs/linux/man/1-fwb_pf/">fwb_pf</a>(1)</b></p>
