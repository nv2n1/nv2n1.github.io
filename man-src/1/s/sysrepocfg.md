---
title: "sysrepocfg(1)"
name: "sysrepocfg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sysrepocfg/"
description: "sysrepocfg – sysrepo configuration manipulation tool"
---

<p>sysrepocfg – sysrepo configuration manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>sysrepocfg OPERATION [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>sysrepocfg</b> is a command-line tool for manipulation of YANG data configuration stored in sysrepo. It can modify it in several ways and also send YANG RPCs and notifications.</p> <h2>OPERATION</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage help.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print only information about sysrepo version.</dd> 
<dt><b>-I, --import[=<i>PATH</i>]</b></dt> 
<dd>Import the configuration from a file or <i>STDIN</i>.</dd> 
<dt><b>-X, --export[=<i>PATH</i>]</b></dt> 
<dd>Export configuration to a file or <i>STDOUT</i>.</dd> 
<dt><b>-E, --edit[=<i>PATH</i>/<i>EDITOR</i>]</b></dt> 
<dd>Edit configuration data by merging (applying) configuration (edit) data from STDIN or file or by editing the current datastore content using a text editor.</dd> 
<dt><b>-R, --rpc[=<i>PATH</i>/<i>EDITOR</i>]</b></dt> 
<dd>Send a RPC/action read from STDIN, file, or using a text editor. Output is printed to STDOUT.</dd> 
<dt><b>-N, --notification[=<i>PATH</i>/<i>EDITOR</i>]</b></dt> 
<dd>Send a notification read from STDIN, file, or using a text editor.</dd> 
<dt><b>-C, --copy-from <i>PATH</i>/<i>SOURCE-DATASTORE</i></b></dt> 
<dd>Perform a copy-config from a file or a datastore.</dd>
</dl>
<p><b>-S, --set <i>XPATH</i></b> Set the value of a node on the XPath. It is read from STDIN unless '--value' parameter is used.</p>
<p><b>-G, --get <i>XPATH</i></b> Get the value of a node on the XPath. It is written to STDOUT unless '--value' parameter is used.</p>
<p>When both a <i>PATH</i> and <i>EDITOR</i>/<i>SOURCE-DATASTORE</i> can be specified, it is always first checked that the file exists. If not, then it is interpreted as the other parameter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --datastore <i>DATASTORE</i></b></dt> 
<dd>Datastore to be operated on. Accepted by <b>import</b>, <b>export</b>, <b>edit</b>, <b>copy-from</b> op. <i>DATASTORE</i> is: <br/> • <b>running</b> (default) <br/> • <b>startup</b> <br/> • <b>candidate</b> <br/> • <b>operational</b> <br/> • <b>factory-default</b></dd> 
<dt><b>-m, --module <i>MODULE</i></b></dt> 
<dd>Module to be operated on, otherwise it is operated on full datastore. Accepted by <b>import</b>, <b>export</b>, <b>edit</b>, <b>copy-from</b> op.</dd> 
<dt><b>-x, --xpath <i>XPATH</i></b></dt> 
<dd>XPath to select. Accepted by <b>export</b> op.</dd> 
<dt><b>-f, --format <i>FORMAT</i></b></dt> 
<dd>Data format to be used, by default based on file extension or <b>xml</b> if not applicable. Accepted by <b>all</b> op. <i>DATASTORE</i> is: <br/> • <b>xml</b> (default) <br/> • <b>json</b> <br/> • <b>lyb</b></dd> 
<dt><b>-l, --lock</b></dt> 
<dd>Lock the specified datastore for the whole operation. Accepted by <b>edit</b> op.</dd> 
<dt><b>-n, --not-strict</b></dt> 
<dd>Silently ignore any unknown data. Accepted by <b>import</b>, <b>edit</b>, <b>rpc</b>, <b>notification</b>, <b>copy-from</b> op.</dd> 
<dt><b>-o, --opaque</b></dt> 
<dd>Parse invalid nodes in the edit into opaque nodes. Accepted by <b>edit</b> op.</dd> 
<dt><b>-p, --depth <i>DEPTH</i></b></dt> 
<dd>Limit the depth of returned subtrees, <b>0</b> (unlimited) by default. Accepted by <b>export</b> op.</dd> 
<dt><b>-t, --timeout <i>SECONDS</i></b></dt> 
<dd>Set the timeout for the operation, otherwise the default one is used. Accepted by <b>all</b> op.</dd> 
<dt><b>-e, --defaults <i>WD-MODE</i></b></dt> 
<dd>Print the default values, which are trimmed by default. Accepted by <b>export</b>, <b>edit</b>, <b>rpc</b> op. <i>WD-MODE</i> is: <br/> • <b>trim</b> (default) <br/> • <b>report-all</b> <br/> • <b>report-all-tagged</b> <br/> • <b>explicit</b> <br/> • <b>implicit-tagged</b></dd> 
<dt><b>-u, --value <i>VALUE/PATH</i></b></dt> 
<dd>Node value to read or the file to write the value into. Accepted by set/get op.</dd> 
<dt><b>-v, --verbosity <i>LEVEL</i></b></dt> 
<dd>Change verbosity to a level. Accepted by <b>all</b> op. <i>LEVEL</i> can be a string or a number: <br/> • <b>none</b>/<b>0</b> <br/> • <b>error</b>/<b>1</b> (default) <br/> • <b>warning</b>/<b>2</b> <br/> • <b>info</b>/<b>3</b> <br/> • <b>debug</b>/<b>4</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>https://www.sysrepo.org (sysrepo home page)</p>
<dl> 
<dt>https://github.com/sysrepo/sysrepo (sysrepo Git repository)</dt> 

</dl> <h2>AUTHORS</h2>
<p>Michal Vasko &lt;mvasko@cesnet.cz&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2023 CESNET, a.l.e.</p>
<dl> 
<dt>Copyright © 2018-2023 Deutsche Telekom AG.</dt> 

</dl>
