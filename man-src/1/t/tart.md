---
title: "tart(1)"
name: "tart"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tart/"
description: "LinuxTaRT – generates email signatures"
---

<p>LinuxTaRT – generates email signatures</p> <h2>SYNTAX</h2>
<p>tart [<i>options</i>]</p>
 <h2>DESCRIPTION</h2>
<p>TaRT generates email signatures based on a variety of rules and settings. It can make use of a template to allow the user to produce 100% customized signatures.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --add</b></dt> 
<dd>Prompt for a new tagline and enter it into the tagline database. (requires write permission on database file).</dd> 
<dt><b>-d, --display</b></dt> 
<dd>Display current signature and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-k, --kill</b></dt> 
<dd>Terminate TaRT in daemon mode.</dd> 
<dt><b>-p, --proc</b></dt> 
<dd>Display current status and PID (if applicable).</dd> 
<dt><b>-l, --license</b></dt> 
<dd>Display software license.</dd> 
<dt><b>-s, --setup</b></dt> 
<dd>Run built-in configuration tool.</dd> 
<dt><b>--daemon &lt;seconds&gt;</b></dt> 
<dd>Start in daemon momde and wait &lt;seconds&gt; seconds between updates.</dd> 
<dt><b>--template &lt;filename&gt;</b></dt> 
<dd>Run TaRT with the custom file specified here.</dd> 
<dt><b>--config &lt;filename&gt;</b></dt> 
<dd>Run TaRT with the config file specified here.</dd>
</dl>
<p>The following options may be set in the configuration file. The command line parameters will override other settings.</p>
<dl> 
<dt><b>+/-c</b></dt> 
<dd>Enable/disable signature centering. (disabled)</dd> 
<dt><b>+/-cust</b></dt> 
<dd>Build signature based on template. (enabled)</dd> 
<dt><b>+/-n</b></dt> 
<dd>Enable/disable date in signature. (enabled)</dd> 
<dt><b>+/-q</b></dt> 
<dd>Enable/disable quiet mode. (disabled)</dd> 
<dt><b>+/-sd</b></dt> 
<dd>Enable/disable special dates. (enabled)</dd> 
<dt><b>+/-v</b></dt> 
<dd>Enable/disable TaRT version information in signature. (enabled)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.tartrc</b></dt> 
<dd>Configuration file, the location and name of the following files can be set here.</dd> 
<dt><b>/etc/tart.tags</b></dt> 
<dd>Tagline database. Contains taglines, one per line.</dd> 
<dt><b>~/.signature</b></dt> 
<dd>File where signature is written.</dd> 
<dt><b>~/.tart-tustom</b></dt> 
<dd>Signature template.</dd> 
<dt><b>~/.tartdates</b></dt> 
<dd>List of special dates.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Specifies the users home directory</dd>
</dl> <h2>EXAMPLES</h2>
<p>To run TaRT using default or stored settings:</p>
<p>tart</p>
<p>To run TaRT quietly:</p>
<p>tart +q</p>
<p>To run TaRT as a daemon and generate a new signature every 5 minutes:</p>
<p>tart --daemon 300</p> <h2>VERSION</h2>
<p>This man page was written for LinuxTaRT version 3.08</p> <h2>AUTHORS</h2>
<p>Mark Veinot &lt;mveinot@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>tartrc(5) tartdates(5) tart-custom(5)</p>
