---

title: "boinccmd(1)"
name: "boinccmd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-boinccmd/"
description: "boinccmd – The command line interface to the BOINC client."
---

<p>boinccmd – The command line interface to the BOINC client.</p> <h2>SYNOPSIS</h2>
<p>boinccmd [--host hostname[:port]] [--passwd passwd] {command} boinccmd [-hV]</p><p>Notice that the order of the options is important. The --host and --passwd options must precede any command.</p><h2>DESCRIPTION</h2>
<p>The BOINC command tool (<b>boinccmd</b>) provides a command line interface to control a running BOINC client (<b><a href="/docs/linux/man/1-boinc/">boinc</a></b>(1)). It communicates with a running client using port 31416 over TCP/IP. It can only connect to one client at a time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--host</b> <i>hostname</i>[:<i>port</i>]</dt> 
<dd>Connect to the host <i>hostname</i>. The default host is localhost.</dd> 
<dt><b>--passwd</b> <i>passwd</i></dt> 
<dd>Use <i>passwd</i> as password for RPC authentication. If the current working directory contains a file <i>gui_rpc_auth.cfg</i>, <b>boinccmd</b> will read the password from this file.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and all commands.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version of the program.</dd>
</dl> <h2>COMMANDS</h2> <h3>ACCOUNT QUERY AND ATTACH</h3>
<dl> 
<dt><b>--lookup_account</b> <i>URL</i> <i>email</i> <i>passwd</i></dt> 
<dd>Look up account and print account key.</dd> 
<dt><b>--create_account</b> <i>URL</i> <i>email</i> <i>passwd</i> <i>name</i></dt> 
<dd>Create account with the given email address, password, and user name.</dd> 
<dt><b>--project_attach</b> <i>URL</i> <i>account_key</i></dt> 
<dd>Attach to an account using the project URL and authenticator (sent via email after <b>--create_account</b> was successful).</dd> 
<dt><b>--join_acct_mgr</b> <i>URL</i> <i>name</i> <i>passwd</i></dt> 
<dd>Attach to an account manager (or do RPC if already attached). The account has to be created via the account manager website.</dd> 
<dt><b>--quit_acct_mgr</b></dt> 
<dd>Detach from the current account manager.</dd>
</dl> <h3>STATE QUERIES</h3>
<dl> 
<dt><b>--get_state</b></dt> 
<dd>Show complete client state.</dd> 
<dt><b>--get_cc_status</b></dt> 
<dd>Show only current CPU, GPU and network modes.</dd> 
<dt><b>--get_tasks</b></dt> 
<dd>Show all tasks of the client (in progress, waiting and completed only). Tasks that where reported to the project server are not shown here.</dd> 
<dt><b>--get_simple_gui_info</b></dt> 
<dd>Show status of projects and active tasks.</dd> 
<dt><b>--get_file_transfers</b></dt> 
<dd>Show all current file transfers.</dd> 
<dt><b>--get_project_status</b></dt> 
<dd>Show status of all projects.</dd> 
<dt><b>--get_disk_usage</b></dt> 
<dd>Show disk usage of all projects.</dd> 
<dt><b>--get_proxy_settings</b></dt> 
<dd>Get proxy settings.</dd> 
<dt><b>--get_messages</b> <i>seqno</i></dt> 
<dd>Show messages with sequence numbers beyond <i>seqno</i>.</dd> 
<dt><b>--get_message_count</b></dt> 
<dd>Show largest message sequence number.</dd> 
<dt><b>--get_notices</b> <i>seqno</i></dt> 
<dd>Show project notices with sequence numbers beyond <i>seqno</i>.</dd> 
<dt><b>--get_host_info</b></dt> 
<dd>Show system information about the host where the BOINC client is running.</dd> 
<dt><b>--get_daily_xfer_history</b></dt> 
<dd>Show network traffic history of the BOINC client.</dd>
</dl> <h3>CONTROL OPERATIONS</h3>
<dl> 
<dt><b>--task</b> <i>URL</i> <i>task_name</i> {suspend | resume | abort}</dt> 
<dd>Do operation on a task.</dd>
</dl> <dl> 
<dt><b>suspend</b></dt> 
<dd>Temporarily stop work on task.</dd> 
<dt><b>resume</b></dt> 
<dd>Allow work on task.</dd> 
<dt><b>abort</b></dt> 
<dd>Permanently stop work on task.</dd>
</dl> <dl> 
<dt><b>--project</b> <i>URL</i> {reset | detach | update | suspend | resume | nomorework | allowmorework | detach_when_done | dont_detach_when_done}</dt> 
<dd>Do operation on a project, identified by its master URL.</dd>
</dl> <dl> 
<dt><b>reset</b></dt> 
<dd>Delete current tasks, applications and other files from this project, request new tasks.</dd> 
<dt><b>detach</b></dt> 
<dd>Delete current tasks applications and other files from this project, don't request any new tasks.</dd> 
<dt><b>update</b></dt> 
<dd>Contact project scheduling server.</dd> 
<dt><b>suspend</b></dt> 
<dd>Stop all tasks for project.</dd> 
<dt><b>resume</b></dt> 
<dd>Resume tasks for project.</dd> 
<dt><b>nomorework</b></dt> 
<dd>Finish all downloaded tasks but don't get more.</dd> 
<dt><b>allowmorework</b></dt> 
<dd>Undo <b>nomorework</b>.</dd> 
<dt><b>detach_when_done</b></dt> 
<dd>Detach project after all tasks are finished.</dd> 
<dt><b>dont_detach_when_done</b></dt> 
<dd>Undo <b>detach_when_done</b>.</dd>
</dl> <dl> 
<dt><b>--file_transfer</b> <i>URL</i> <i>filename</i> {retry | abort}</dt> 
<dd>Do operation on a file transfer.</dd>
</dl> <dl> 
<dt><b>retry</b></dt> 
<dd>Retry file transfer.</dd> 
<dt><b>abort</b></dt> 
<dd>Permanently abort file transfer.</dd>
</dl> <dl> 
<dt><b>--set_run_mode</b> {always | auto | never} [<i>duration</i>]</dt> 
<dd>Set run mode (applies to CPU and GPU).</dd>
</dl> <dl> 
<dt><b>always</b></dt> 
<dd>Do work always.</dd> 
<dt><b>auto</b></dt> 
<dd>Do work only when allowed by preferences.</dd> 
<dt><b>never</b></dt> 
<dd>Don't do work.</dd>
</dl> <p>If <i>duration</i> is zero or absent, this mode is permanent. Otherwise, after <i>duration</i> seconds elapse, revert to last permanent mode.</p>
<dl> 
<dt><b>--set_network_mode</b> {always | auto | never} [<i>duration</i>]</dt> 
<dd>Set network mode. Like <b>--set_run_mode</b> but applies to network transfers only.</dd> 
<dt><b>--set_gpu_mode</b> {always | auto | never} [<i>duration</i>]</dt> 
<dd>Set GPU mode. Like <b>--set_run_mode</b> but applies to GPU processing only.</dd> 
<dt><b>--set_proxy_settings</b> <i>http_server_name</i> <i>http_server_port</i> <i>http_user_name</i> <i>http_user_passwd</i> <i>socks_server_name</i> <i>socks_server_port</i> <i>socks5_user_name</i> <i>socks5_user_passwd</i> <i>noproxy_hosts</i></dt> 
<dd>Set proxy settings. All fields are mandatory.</dd> 
<dt><b>--run_benchmarks</b></dt> 
<dd>Run CPU benchmarks.</dd> 
<dt><b>--read_global_prefs_override</b></dt> 
<dd>Tell the client to read the <i>global_prefs_override.xml</i> file and incorporate any global preferences indicated there.</dd> 
<dt><b>--quit</b></dt> 
<dd>Tell the client to quit.</dd> 
<dt><b>--read_cc_config</b></dt> 
<dd>Tell the client to reread the configuration file (<i>cc_config.xml</i>).</dd> 
<dt><b>--get_project_config</b> <i>URL</i></dt> 
<dd>Fetch configuration of project located at <i>URL</i>.</dd> 
<dt><b>--network_available</b></dt> 
<dd>Tell the client to retry deferred network communication.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-boinc/">boinc</a></b>(1), <b><a href="/docs/linux/man/1-boincmgr/">boincmgr</a></b>(1)</p>
<p> <br/> ⟨https://boinc.berkeley.edu/wiki/Boinccmd_tool⟩</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2020 University of California.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.2 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.</p>
