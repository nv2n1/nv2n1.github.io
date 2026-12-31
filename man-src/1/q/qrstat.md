---

title: "qrstat(1)"
name: "qrstat"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrstat/"
description: "qrstat – show the status of Grid Engine Advance Reservations (AR)"
---

<p>qrstat – show the status of Grid Engine Advance Reservations (AR)</p> <h2>SYNTAX</h2>
<p><b>qrstat</b> [<b>-ar</b> <i>ar_id</i>,...] [<b>-help</b>] [<b>-u</b> <i>user</i>,...] [<b>-explain</b>]</p> <h2>DESCRIPTION</h2>
<p><i>qrstat</i> shows the current status of the available Grid Engine ARs. The selection option <b>-ar</b> allows you to get information about specific AR.</p>
<p>The administrator and the user may define files which can contain any of the options described below. A cluster-wide sge_qrstat file may be placed under $SGE_ROOT/$SGE_CELL/common/sge_qrstat The user private file is searched at the location $HOME/.sge_qrstat. The home directory request file has the highest precedence over the cluster global file. Command line can be used to override the flags contained in the files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ar</b> <i>ar_id</i>,...</dt> 
<dd>Prints various information about the ARs identified by the given <i>ar_id</i> list.</dd> 
<dt><b>-explain</b></dt> 
<dd>Displays the reason for the error state of an AR. Possible reasons are the unknown state of a host or queue instance. <p>The output format for the alarm reasons is one line per reason.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd> 
<dt><b>-u</b> <i>user</i>,...</dt> 
<dd>Display information only for those ARs created by the users from the given user list. <p>The string <b> $user</b> is a placeholder for the current username. An asterisk &quot;<b>*</b><b>&quot; can be used</b> <b>as a username wildcard to request that all users' ARs be displayed. The</b> <b>default value for this switch is &quot;</b><b>-u $user</b><b>&quot;.</b></p> </dd> 
<dt><b>-xml</b></dt> 
<dd>This option can be used with all other options and changes the output to XML. The schemas used are referenced in the XML output. The output is printed to stdout.</dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>Depending on the presence or absence of the <b>-ar</b> option there are two output formats need to be differentiated.</p> <h3><b>Advance Reservation Summary (without -ar)</b></h3>
<p>Following the header line, a section for each AR is provided. The columns contain information for</p>
<ul> <li>the AR id;</li> <li>the name of the AR;</li> <li>the current state of the AR. One of the following letters with the given meaning:  <pre><b>w</b> - waiting without error
<b>W</b> - warning (effective - waiting with error)
<b>r</b> - running
<b>E</b> - error (effective - running with error)
<b>d</b> - deleted</pre> </li> <li>the start time of the AR;</li> <li>the end time of the AR;</li> <li>the duration of the AR.</li>
</ul> <h3><b>Detailed Format (with -ar)</b></h3>
<p>The output contains two columns. The first one contains all AR attributes. The second one the corresponding value.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qrstat</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/sge_qrstat</i>
	cluster qrstat default options
<i>$HOME/.sge_qrstat</i>	
	user qrstat default options</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qrsub/">qrsub</a></i>(1), <i><a href="/docs/linux/man/1-qrdel/">qrdel</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1),</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
