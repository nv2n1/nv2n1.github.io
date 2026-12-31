---

title: "boinc(1)"
name: "boinc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-boinc/"
description: "boinc – The BOINC client program."
---

<p>boinc – The BOINC client program.</p> <h2>SYNOPSIS</h2>
<pre><code>boinc
[options]</code></pre><h2>DESCRIPTION</h2>
<p>The BOINC &quot;client&quot;, <b>boinc</b>, is the heart of BOINC. It controls which project applications are run on your computer, downloading &quot;Tasks&quot; and uploading the resulting files from completed tasks. <b>boinc</b> is usually run in the background, ideally as a daemon. It can then be controlled either by a graphical tool called the BOINC Manager, <b><a href="/docs/linux/man/1-boincmgr/">boincmgr</a></b>(1), or a command-line tool called <b><a href="/docs/linux/man/1-boinccmd/">boinccmd</a></b>(1), by means of Remote Procedure Calls (RPCs) over port 31416.</p>
<p>The BOINC client can be controlled by command-line options, configuration files, and environment variables. Standard usage is simply to start the client running in the background.</p> <h2>OPTIONS</h2>
<p>These command-line options for <b>boinc</b> can be used to control how BOINC is started. Once the client has started, you should use a separate program, (<b><a href="/docs/linux/man/1-boincmgr/">boincmgr</a></b>(1) or <b><a href="/docs/linux/man/1-boinccmd/">boinccmd</a></b>(1)) which communicates with it by means of Remote Procedure Calls (RPCs).</p> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info.</dd> 
<dt><b>--run_cpu_benchmarks</b></dt> 
<dd>Run the CPU benchmarks.</dd> 
<dt><b>--check_all_logins</b></dt> 
<dd>For idle detection, check remote logins too.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run as daemon. Will redirect stderr and stdout to syslog.</dd> 
<dt><b>--dir </b><i>path</i></dt> 
<dd>Use given dir as the client working directory.</dd> 
<dt><b>--no_gpus</b></dt> 
<dd>Don't check for GPUs.</dd> 
<dt><b>--no_info_fetch</b></dt> 
<dd>Don't fetch project list or client version info from boinc.berkeley.edu.</dd> 
<dt><b>--skip_cpu_benchmarks</b></dt> 
<dd>Don't run CPU benchmarks.</dd> 
<dt><b>--start_delay </b><i>X</i></dt> 
<dd>Delay starting apps for X secs.</dd>
</dl> <h3>PROJECT OPTIONS</h3>
<dl> 
<dt><b>--attach_project </b><i>URL</i><b> </b><i>key</i></dt> 
<dd>Attach to a project using URL and authenticator.</dd> 
<dt><b>--show_projects</b></dt> 
<dd>Show attached projects.</dd> 
<dt><b>--detach_project </b><i>URL</i></dt> 
<dd>Detach from project specified by URL.</dd> 
<dt><b>--reset_project </b><i>URL</i></dt> 
<dd>Reset (clear) the projectspecified by URL.</dd> 
<dt><b>--update_prefs </b><i>URL</i></dt> 
<dd>Contact the project specified by URL to update preferences</dd>
</dl> <h3>COMMUNICATION OPTIONS</h3>
<dl> 
<dt><b>--allow_remote_gui_rpc</b></dt> 
<dd>Allow RPC connections from remote hosts.</dd> 
<dt><b>--gui_rpc_port </b><i>port</i></dt> 
<dd>Port for RPCs.</dd> 
<dt><b>--no_gui_rpc</b></dt> 
<dd>Omits creation of a socket as required for the remote control of the client. Consequently the client cannot be controlled by external tools like GUIs (<b>boincmgr</b> etc.) or the console command tool (<b>boinccmd</b>).</dd>
</dl> <h3>DEBUGGING OPTIONS</h3>
<dl> 
<dt><b>--abort_jobs_on_exit</b></dt> 
<dd>When client exits, abort and report tasks.</dd> 
<dt><b>--allow_multiple_clients</b></dt> 
<dd>Allow more than one client instance per host.</dd> 
<dt><b>--exit_after_app_start </b><i>N</i></dt> 
<dd>Exit N seconds after an app starts. Useful to look at the files in the slot directory.</dd> 
<dt><b>--exit_after_finish</b></dt> 
<dd>Exit right after finishing a task. Useful to look at the files in the slot directory.</dd> 
<dt><b>--exit_before_start</b></dt> 
<dd>Exit right before starting a task. Useful to look at the files in the slot directory.</dd> 
<dt><b>--exit_before_upload</b></dt> 
<dd>Exit right before starting an upload.</dd> 
<dt><b>--exit_when_idle</b></dt> 
<dd>Exit when there are no more tasks to work on.</dd> 
<dt><b>--fetch_minimal_work</b></dt> 
<dd>Fetch only 1 task per device.</dd> 
<dt><b>--file_xfer_giveup_period </b><i>N</i></dt> 
<dd>Give up on file transfers after N sec.</dd> 
<dt><b>--master_fetch_interval </b><i>N</i></dt> 
<dd>Limiting the period of project master file dowload retries.</dd> 
<dt><b>--master_fetch_period </b><i>N</i></dt> 
<dd>Reload a project's master file after N RPC failures.</dd> 
<dt><b>--master_fetch_retry_cap </b><i>N</i></dt> 
<dd>Exponential backoff limit for downloading project master files.</dd> 
<dt><b>--no_priority_change</b></dt> 
<dd>Run applications at same priority as client.</dd> 
<dt><b>--pers_giveup </b><i>N</i></dt> 
<dd>Giveup time for persistent file transfer errors.</dd> 
<dt><b>--pers_retry_delay_max </b><i>N</i></dt> 
<dd>Maximum time (sec) for file transfer exponential backoff.</dd> 
<dt><b>--pers_retry_delay_min </b><i>N</i></dt> 
<dd>Minimum time (sec) for file transfer exponential backoff.</dd> 
<dt><b>--redirectio</b></dt> 
<dd>Redirect stdout and stderr to log files (<i>stdoutdae.txt</i> and <i>stderrdae.txt</i>).</dd> 
<dt><b>--retry_cap </b><i>N</i></dt> 
<dd>Limit the maximum exponential backoff time.</dd> 
<dt><b>--sched_retry_delay_max </b><i>N</i></dt> 
<dd>Maximum time (sec) for project RPC exponential backoff.</dd> 
<dt><b>--sched_retry_delay_min </b><i>N</i></dt> 
<dd>Minimum time (sec) for project RPC exponential backoff.</dd> 
<dt><b>--unsigned_apps_ok</b></dt> 
<dd>Allow unsigned apps (for testing).</dd>
</dl> <h2>ACCESS CONTROL FOR GUI RPC</h2>
<p>By default the client accepts GUI RPC connections only from programs on the same host, which means that any user on this host can control the client.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-boinccmd/">boinccmd</a></b>(1), <b><a href="/docs/linux/man/1-boincmgr/">boincmgr</a></b>(1)</p>
<p> <br/> ⟨https://boinc.berkeley.edu/wiki/Client_configuration#Command-line_options⟩</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2020 University of California.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.2 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.</p>
