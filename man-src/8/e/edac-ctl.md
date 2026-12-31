---
title: "edac-ctl(8)"
name: "edac-ctl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-edac-ctl/"
description: "edac-ctl – EDAC admin utility"
---

<p>edac-ctl – EDAC admin utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>edac-ctl [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>edac-ctl</b> program is a <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) script which performs some useful administration tasks for EDAC (Error Detection and Correction) drivers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display a brief usage message.</dd> 
<dt><b>--mainboard</b></dt> 
<dd>Print mainboard vendor and model for this hardware, if available. The method used by <b>edac-ctl</b> to obtain the mainboard vendor and model information for the current system is described below in the <i>MAINBOARD CONFIGURATION</i> section.</dd> 
<dt><b>--status</b></dt> 
<dd>Print the status of EDAC drivers (loaded or unloaded).</dd> 
<dt><b>--register-labels</b></dt> 
<dd>Register motherboard DIMM labels into EDAC driver sysfs files. This option uses the detected mainboard manufacturer and model number in combination with a &quot;labels database&quot; found in any of the files under /etc/edac/labels.d/* or in the labels.db file at /etc/edac/labels.db. An entry for the current hardware must exist in the labels database for this option to do anything.</dd> 
<dt><b>--print-labels</b></dt> 
<dd>Display the configured labels for the current hardware, as well as the current labels registered with EDAC.</dd> 
<dt><b>--labeldb=</b><i>DB</i></dt> 
<dd>Specify an alternate location for the labels database.  </dd>
</dl> <h2>MAINBOARD CONFIGURATION</h2>
<p>The <b>edac-ctl</b> script uses the following method to determine the current system's mainboard vendor and model information:</p>

<dl> 
<dt>1.</dt> 
<dd>If the config file /etc/edac/mainboard exists, then it is parsed by <b>edac-ctl</b>. The mainboard config file has the following simple syntax: <pre>       vendor = &lt;mainboard vendor string&gt;
       model =  &lt;mainboard model string&gt;
       script = &lt;script to gather mainboard information&gt;
    </pre> Where anything after a '#' character on a line is considered a comment. If the keyword <b>script</b> is specified, then that script or executable is run by <b>edac-ctl</b> to gather the mainboard vendor and model information. The script should write the resulting information on stdout in the same format as the mainboard config file.  </dd> 
<dt>2.</dt> 
<dd>If no mainboard config file exists, then <b>edac-ctl</b> will attempt to read DMI information from the sysfs files <pre>     /sys/class/dmi/id/board_vendor
     /sys/class/dmi/id/board_name
    </pre>  </dd> 
<dt>3.</dt> 
<dd>If the sysfs files above do not exist, then <b>edac-ctl</b> will fall back to parsing output of the <b><a href="/docs/linux/man/8-dmidecode/">dmidecode</a></b>(8) utility. Use of this utility will most often require that <b>edac-ctl</b> be run as root.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-edac/">edac</a></b>(3), <b><a href="/docs/linux/man/1-edac-util/">edac-util</a></b>(1)</p>
