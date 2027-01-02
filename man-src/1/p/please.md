---
title: "please(1)"
name: "please"
section: "1"
letter: "p"
url: "/docs/linux/man/1-please/"
description: "please – a tool for access elevation."
---

<p>please – a tool for access elevation.</p> <h2>SYNOPSIS</h2>
<p>please /bin/bash</p><p>pleaseedit /etc/fstab</p><p>pleaseedit [-r/--reason "new fs"] /etc/fstab</p><p>pleaseedit [-g/--group groupname] filename</p><p>pleaseedit [-t/--target username] filename</p><p>pleaseedit [--resume] filename</p><p>please [-a/--allowenv list]</p><p>please [-c/--check] /etc/please.ini</p><p>please [-d/--dir directory] command</p><p>please [-e/--env environment] command</p><p>please [-g/--group groupname] command</p><p>please [-h/--help]</p><p>please [-t/--target username] backup tar -cvf - /home/data | ...</p><p>please [-u/--user username] backup tar -cvf - /home/data | ...</p><p>please [-l/--list]</p><p>please [-l/--list] [-t/--target username]</p><p>please [-l/--list] [-u/--user username]</p><p>please [-n/--noprompt] command</p><p>please [-r/--reason "sshd reconfigured, ticket 24365"] /etc/init.d/ssh restart</p><p>please [-p/--purge]</p><p>please [-w/--warm]</p><h2>DESCRIPTION</h2>
<p><b>please</b> and <b>pleaseedit</b> are sudo alternatives that have regex support and a simple approach to ACL.</p>
<p>The aim is to allow admins to delegate accurate principle of least privilege access with ease. <b>please.ini</b> allows for very specific and flexible regex defined permissions.</p>
<p><b>pleaseedit</b> adds a layer of safety to editing files. The file is copied to /tmp, where it can be updated. When <b>EDITOR</b> exits cleanly the file is copied alongside the target, the file will then be renamed over the original, but if a <b>exitcmd</b> is configured it must exit cleanly first. <b>resume</b> will continue editing when <b>exitcmd</b> fails.</p>
<dl> 
<dt><b>-a</b>/<b>--allowenv list</b></dt> 
<dd>allow environments separated by <b>,</b> to be passed through</dd> 
<dt><b>-c</b>/<b>--check file</b></dt> 
<dd>will check the syntax of a <b>please.ini</b> config file. Exits non-zero on error</dd> 
<dt><b>-d</b>/<b>--dir</b></dt> 
<dd>will change directory to <b>dir</b> prior to executing the command</dd> 
<dt><b>-g</b>/<b>--group groupname</b></dt> 
<dd>run or edit as groupname</dd> 
<dt><b>-h</b>/<b>--help</b></dt> 
<dd>print help and exit</dd> 
<dt><b>-l</b>/<b>--list</b></dt> 
<dd>to list rules</dd> 
<dt><b>-n</b>/<b>--noprompt</b></dt> 
<dd>will not prompt for authentication and exits with a status of 1</dd> 
<dt><b>-p</b>/<b>--purge</b></dt> 
<dd>will purge your current authentication token for the running user</dd> 
<dt><b>-r</b>/<b>--reason</b> <b>[reason]</b></dt> 
<dd>will add <b>reason</b> to the system log</dd> 
<dt><b>-t</b>/<b>--target</b> <b>[username]</b></dt> 
<dd>to execute command, or edit as target <b>username</b></dd> 
<dt><b>-u</b>/<b>--user</b> <b>[username]</b></dt> 
<dd>to execute command, or edit as target <b>username</b></dd> 
<dt><b>-v</b>/<b>--version</b></dt> 
<dd>print version and exit</dd> 
<dt><b>-w</b>/<b>--warm</b></dt> 
<dd>will warm an authentication token and exit</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<dl> 
<dt><b>please -t httpd /bin/bash</b></dt> 
<dd>run a shell as the httpd user</dd> 
<dt><b>please -l</b></dt> 
<dd>to list what you may run</dd> 
<dt><b>please -t &quot;username&quot; -l</b></dt> 
<dd>to show what username may run. <b>username</b> must match the target regex in a <b>type=list</b> rule</dd> 
<dt><b>please -r 'reloading apache2, change #123' systemctl reload apache2</b></dt> 
<dd>to reload apache2 with a reason</dd> 
<dt><b>pleaseedit -r 'adding new storage, ticket #24365' /etc/fstab</b></dt> 
<dd>to use pleaseedit to modify <b>fstab</b></dd>
</dl>
<p>Please see <b>please.ini</b> for configuration examples.</p> <h2>FILES</h2>
<p>/etc/please.ini</p> <h2>CONTRIBUTIONS</h2>
<p>I welcome pull requests with open arms. New features always considered.</p> <h2>BUGS</h2>
<p>Found a bug? Please either open a ticket or send a pull request/patch.</p> <h2>SEE ALSO</h2>
<p><b>please.ini</b>(5)</p> <h2>AUTHORS</h2>
<p>Ed Neville (ed-please@s5h.net).</p>
