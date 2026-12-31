---

title: "fwb_pix(1)"
name: "fwb_pix"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fwb_pix/"
description: "fwb_ipt – Policy compiler for Cisco PIX"
---

<p>fwb_ipt – Policy compiler for Cisco PIX</p> <h2>SYNOPSIS</h2>
<pre><code>fwb_pix -fdata_file.xml [-V] [-dwdir] [-i] [-v] [-xc] [-xt] object_name</code></pre><h2>DESCRIPTION</h2>
<p><b>fwb_pix</b> is firewall policy compiler component of Firewall Builder (see <a href="/docs/linux/man/1-fwbuilder/">fwbuilder</a>(1)). Compiler reads objects definitions and firewall description from the data file specified with &quot;-f&quot; option and generates resultant Cisco PIX configuration file. The configuration is written to the file with the name the same as the name of the firewall object, plus extension &quot;.fw&quot;.</p>
<p>The data file and the name of the firewall objects must be specified on the command line. Other command line parameters are optional.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-f FILE</dt> 
<dd>Specify the name of the data file to be processed.  </dd> 
<dt>-d wdir</dt> 
<dd>Specify working directory. Compiler creates file with PIX configuration in this directory. If this parameter is missing, then PIX configuration will be placed in the current working directory.  </dd> 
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
</dl> <h2>URL</h2>
<p>Firewall Builder home page is located at the following URL: <b>http://www.fwbuilder.org/</b></p>
 <h2>BUGS</h2>
<p>Please report bugs using bug tracking system on SourceForge:</p>
<p><b>http://sourceforge.net/tracker/?group_id=5314&amp;atid=105314</b></p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fwbuilder/">fwbuilder</a>(1),</b> <b><a href="/docs/linux/man/1-fwb_ipf/">fwb_ipf</a>(1),</b> <b><a href="/docs/linux/man/1-fwb_ipt/">fwb_ipt</a>(1)</b> <b><a href="/docs/linux/man/1-fwb_pf/">fwb_pf</a>(1)</b></p>
