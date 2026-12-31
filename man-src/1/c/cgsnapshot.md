---

title: "cgsnapshot(1)"
name: "cgsnapshot"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgsnapshot/"
description: "cgsnapshot – generate the configuration file for given controllers"
---

<p>cgsnapshot – generate the configuration file for given controllers</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgsnapshot [-h] [-s] [-t] [-b file] [-w file] [-f output_file] [controller] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cgsnapshot</b> generates the cgconfig compatible configuration file for the given controllers. If no controller is set, then cgsnapshot shows all mounted hierarchies. The output is in the same format as the <b>cgconfig.conf</b> configuration file.</p>

<dl> 
<dt><b>-b file</b></dt> 
<dd>Display only variables from the denylist. The default location of the denylist is <b>/etc/cgsnapshot_denylist.conf.</b> This list contains all variables which should be ignored by the <b>cgsnapshot</b> If the variable is denylisted, it will not be displayed. If it is not present on the denylist, the allowlist is checked.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>display this help and exit  </dd> 
<dt><b>-f, --file</b></dt> 
<dd>Redirect the output to output_file   </dd> 
<dt><b>-s, --silent</b></dt> 
<dd>Ignore all warnings  </dd> 
<dt><b>-t, --strict</b></dt> 
<dd>Do not display the variables which are not on the allowlist   </dd> 
<dt><b>-w file</b></dt> 
<dd>Set the denylist configuration file. This list contains all variables which should be displayed by <b>cgsnapshot</b> If the variable is not denylisted, the allowlist is checked. If the variable is on the allowlist, it is displayed by <b>cgsnapshot</b> If the variable is not on the allowlist, the variable is displayed and a warning message is produced. By default the allowlist is not used. <p>The warning message can be omitted using the <b>-s, --silent</b> flag. If the <b>-t, --strict</b> flag is used, the variable which is not on the allowlist is not displayed.</p>  </dd> 
<dt><b>controller</b></dt> 
<dd>defines the controller whose hierarchies will be output  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/cgsnapshot_denylist.conf</b></dt> 
<dd>default denylist  </dd> 
<dt><b>/etc/cgsnapshot_allowlist.conf</b></dt> 
<dd>default allowlist  </dd> 
<dt><b>/etc/cgconfig.conf</b></dt> 
<dd>default libcgroup configuration file  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgsnapshot -s -f /etc/cgconfig.conf.cgsnapshot</b></dt> 
<dd>create configuration file which contains all mounted controllers and all control groups which are on the actual system  </dd> 
<dt><b>cgsnapshot -s -f /etc/cgconfig.conf.cgsnapshot cpu</b></dt> 
<dd>create configuration file which contains hierarchy containing cpu controller and all its control groups on the actual system    </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgconfig.conf (5)</p>
