---
title: "drs_tool(1)"
name: "drs_tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drs_tool/"
description: "drs_tool – Command-line interface to DRSLIB"
---

<p>drs_tool – Command-line interface to DRSLIB</p>
   <h2>USAGE</h2>
<p>Usage</p>
<p>Usage: drs_tool [command] [options] [drs-pattern]</p>
<p>command: list 	list publication-level datasets todo 	show file operations pending for the next version upgrade 	make changes to the selected datasets to upgrade to the next version mapfile 	make a mapfile of the selected dataset history 	list all versions of the selected dataset init initialise CMIP5 product detection data</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help message and exit  </dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit  <p> <br/> -h, --help 	show this help message and exit <br/> -R ROOT, --root=ROOT <br/> Root directory of the DRS tree <br/> -I INCOMING, --incoming=INCOMING <br/> Incoming directory for DRS files. Defaults to &lt;root&gt;/output <br/> -a ACTIVITY, --activity=ACTIVITY <br/> Set DRS attribute activity for dataset discovery <br/> -p PRODUCT, --product=PRODUCT <br/> Set DRS attribute product for dataset discovery <br/> -i INSTITUTE, --institute=INSTITUTE <br/> Set DRS attribute institute for dataset discovery <br/> -m MODEL, --model=MODEL <br/> Set DRS attribute model for dataset discovery <br/> -e EXPERIMENT, --experiment=EXPERIMENT <br/> Set DRS attribute experiment for dataset discovery <br/> -f FREQUENCY, --frequency=FREQUENCY <br/> Set DRS attribute frequency for dataset discovery <br/> -r REALM, --realm=REALM <br/> Set DRS attribute realm for dataset discovery <br/> -v VERSION, --version=VERSION <br/> Force version upgrades to this version <br/> -P FILE, --profile=FILE <br/> Profile the script exectuion into FILE <br/> --detect-product <br/> Automatically detect the DRS product of incoming data</p>  </dd>
</dl>  <h2>FILES</h2>
<p><i>drs_tool</i> uses <i>metaconfig</i> to configure and store configuration information. Its configuration may be found then in a <i>metaconfig.conf</i> file, in <b>/etc/metaconfig/metaconfig.conf</b> on Debian systems, which may be overriden by <b>$HOME/.metaconfig.conf</b> or <b>./metaconfig.conf</b></p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>The variable <b>METACONF_CONF</b></p>
 <h2>VERSION</h2>
<p>0.3.0a3</p> <h2>BUGS</h2>
<p>To query and report bugs in drs_tool, please use <i>reportbug</i> on Debian systems.</p> <h2>SEE ALSO</h2>
<p>http://esgf.org/esgf-drslib-site/index.html</p>
 <h2>AUTHOR</h2>
<p>DRSLIB was written by Stephen Pascoe, STFC.SC.UK. This manual page was written by Alastair McKinstry.</p>
