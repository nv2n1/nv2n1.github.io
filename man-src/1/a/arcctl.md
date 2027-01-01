---
title: "arcctl(1)"
name: "arcctl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcctl/"
description: "arcctl – Nordugrid ARC Computing Element Control Tool"
---

<p>arcctl – Nordugrid ARC Computing Element Control Tool</p> <h2>SYNOPSIS</h2>
<pre><code>arcctl [-d, --debug LEVEL] [-c, --config CONFIG] [-h, --help] COMPONENT ACTION [...]</code></pre><h2>DESCRIPTION</h2>
<p>This man page is not the ultimate source of information about <b>arcctl</b>. Please use <b>--help</b> to see all options available for each component!</p>
<p>The <b>arcctl</b>(1) utility is aimed to automate ARC CE operations, like controlling Services, Jobs, RunTime Environments, Accounting, etc.</p>
<p>The main goal is to provide a single point of control for different ARC CE subsystems to the system administrator.</p>
<p><b>arcctl</b> designed with bash-completion in mind, so make sure you have <b>python-argcomplete</b> installed and enabled to use all features.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b> <i>LEVEL</i></dt> 
<dd>Choose the verbosity level from CRITICAL, ERROR, WARNING, INFO, DEBUG (default is ERROR).</dd> 
<dt><b>-c</b>, <b>--config </b><i>FILE</i></dt> 
<dd>Specifies the configuration file to be used. By default the <b><a href="/docs/linux/man/5-arc-conf/">arc.conf</a></b>(5) is used.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help messages  </dd>
</dl> <h2>COMPONENTS</h2>
<p>The following components can be controlled by arcctl at the time of writing:</p>
<dl> 
<dt><i>services</i></dt> 
<dd>Controlling ARC CE services.</dd> 
<dt><i>rte</i></dt> 
<dd>Controlling RunTime Envronents available on the ARC CE.</dd> 
<dt><i>job</i></dt> 
<dd>A-REX Jobs control (actions, information, logs).</dd> 
<dt><i>accounting</i></dt> 
<dd>Accounting records operations (republishing, stats).</dd> 
<dt><i>config</i></dt> 
<dd>ARC configuration control: get/set/dump configuration values, inline options help.</dd> 
<dt><i>test-ca</i></dt> 
<dd>Self-signed CA for test certificates deployment for both hosts and users.</dd> 
<dt><i>deploy</i></dt> 
<dd>Third party components deployment (IGTF CA, VOMS LSC, Firewall configuration).</dd>
</dl>
<p>Use <b>--help</b> argument to list all available actions for each component.</p>
 <h2>EXAMPLES</h2>
<p>Enable ENV/PROXY RunTime Environment</p>
<dl> 
 
<dd># arcctl rte enable ENV/PROXY</dd>
</dl>
<p>Configure ENV/PROXY RunTime Environment to disable CA certificates copying</p>
<dl> 
 
<dd># arcctl rte params-set ENV/PROXY COPY_CACERT_DIR No</dd>
</dl>
<p>Use ENV/RTE RunTime Environment by default for every job (even if not explicitly requested in job description)</p>
<dl> 
 
<dd># arcctl rte default ENV/RTE</dd>
</dl>
<p>Clean all jobs in DELETED state</p>
<dl> 
 
<dd># arcctl job cleanall -s DELETED</dd>
</dl>
<p>Get job submission interface</p>
<dl> 
 
<dd># arcctl job attr 21PKDmF0Aasnfk581mkC9sunABFKDmABFKDmDgFKDmUzFKDmqfGG0n interface</dd>
</dl>
<p>Enable and start all ARC CE services as configured in <b><a href="/docs/linux/man/5-arc-conf/">arc.conf</a></b>(5)</p>
<dl> 
 
<dd># arcctl service enable --as-configured --now </dd>
</dl>
<p>Get inline help for <b>sessiondir</b> option of <b>[arex]</b> block</p>
<dl> 
 
<dd># arcctl config describe arex sessiondir</dd>
</dl>
<p>Get the brief summary of configured storage areas for ARC services</p>
<dl> 
 
<dd># arcctl config brief --type storage</dd>
</dl>
<p>Generate tarball with test user certificate to transfer to another machine</p>
<dl> 
 
<dd># arcctl test-ca usercert --export-tar</dd>
</dl>
<p>Deploy VOMS LSC files for atlas VO from EGI VO Database</p>
<dl> 
 
<dd># arcctl deploy voms-lsc atlas --egi-vo</dd>
</dl>
<p>Show archived APEL accounting records statistics</p>
<dl> 
 
<dd># arcctl accounting stats -t apel  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugzilla.nordugrid.org/</p>
 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-arc-conf/">arc.conf</a></b>(5)</p>
