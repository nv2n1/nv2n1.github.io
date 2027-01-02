---
title: "add_bug_to_estraier(1)"
name: "add_bug_to_estraier"
section: "1"
letter: "a"
url: "/docs/linux/man/1-add_bug_to_estraier/"
description: "add_bug_to_estraier – add a bug log to an estraier database"
---

<p>add_bug_to_estraier -- add a bug log to an estraier database</p> <h2>SYNOPSIS</h2>
<p>add_bug_to_estraier [options] &lt; list_of_bugs_to_add</p><pre><code> Options:
  --url, -u url to estraier node
  --user, -U user to log into the estraier node
  --pass, -P password for the estraier node
  --spool, -s spool location
  --conf, -c addbug configuration file
  --cron add all bugs to estraier
  --timestamp bug timestamp file
  --debug, -d debugging level (Default 0)
  --help, -h display this help
  --man, -m display manual</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--url, -u</b></dt> 
<dd>Url to the estraier node</dd> 
<dt><b>--user,-U</b></dt> 
<dd>User to log onto the estraier node</dd> 
<dt><b>--pass,-P</b></dt> 
<dd>Password to log onto the estraier node</dd> 
<dt><b>--spool,-s</b></dt> 
<dd>Spool location; if not set defaults to /etc/debbugs/config</dd> 
<dt><b>--conf,-C</b></dt> 
<dd>Configuration file; a set of key = value pairs separated by newlines; the long name of any option is the name that the configuration file takes</dd> 
<dt><b>--cron</b></dt> 
<dd>Descend through the spool and add all of the bugs to estraier</dd> 
<dt><b>--timestamp</b></dt> 
<dd>Use the timestamp file to only add new bugs; will lock the timestamp file to avoid racing with other invocations</dd> 
<dt><b>--debug, -d</b></dt> 
<dd>Debug verbosity. (Default 0)</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Display brief useage information.</dd> 
<dt><b>--man, -m</b></dt> 
<dd>Display this manual.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  test_bts --bug 7 --host donbugs.donarmstrong.com
</pre> <h2>DATABASE CREATION</h2>
<p>estcmd create -si -xh3 -attr status str -attr subject str \ <br/> -attr date num -attr submitter str -attr package str \ <br/> -attr severity str -attr tags str bts</p>
