---
title: "recap.conf(5)"
name: "recap-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-recap-conf/"
description: "recap.conf – recap configuration file"
---

<p>recap.conf – recap configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>/etc/recap.conf</i> file contains configuration information for recap. It stores the default values that determine which reports get generated and how many reports are generated.</p>
<p>The output files from the script are written to <i>BASEDIR</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>BASEDIR</b></dt> 
<dd>Directory where recap logs will be written, if defined is used by recaplog and recaptool. (default: /var/log/recap)  </dd> 
<dt><b>MAILTO</b></dt> 
<dd>Define this variable if you would like the reports to be sent via email  </dd> 
<dt><b>MIN_FREE_SPACE</b></dt> 
<dd>The minimum free disk space (in MB) required in ${BASEDIR} to run recap. (Disabled by default) (default: 0)  </dd>
</dl>
<p>REPORTS</p> <dl> 
<dt><b>USEFDISK</b></dt> 
<dd>Can be set to yes or no to enable or not &quot;fdisk ${OPTS_FDISK}. This output is written in <i>${BASEDIR}/fdisk.log</i> (default: no)  </dd> 
<dt><b>USEPS</b></dt> 
<dd>Can be set to yes or no to enable or disable the ps.log. (default: yes)  </dd> 
<dt><b>USERESOURCES</b></dt> 
<dd>Can be set to yes or no to enable or disable the resources.log. (default: yes)  </dd> 
<dt><b>USEDF</b></dt> 
<dd>Can be set to yes or no depending on whether or not &quot;df ${OPTS_DF}&quot; output should be stored in the report output. This requires that USERESOURCES be set to yes. (default: yes)  </dd> 
<dt><b>USESLAB</b></dt> 
<dd>Can be set to yes or no depending on whether or not the slab counters should be stored in the report output. This requires that USERESOURCES be set to yes. (default: no)  </dd> 
<dt><b>USESAR</b></dt> 
<dd>Can be set to yes or no depending on whether or not &quot;sar&quot; output should be stored in the report output. This requires that USERESOURCES be set to yes. (default: yes)  </dd> 
<dt><b>USESARQ</b></dt> 
<dd>Can be set to yes or no depending on whether or not &quot;sar -q&quot;(Queue length, load) output should be stored in the report output. This requires that USERESOURCES be set to yes. (default: no)  </dd> 
<dt><b>USESARR</b></dt> 
<dd>Can be set to yes or no depending on whether or not &quot;sar -r&quot;(memory data) output should be stored in the report output. This requires that USERESOURCES be set to yes. (default: no)  </dd> 
<dt><b>USEFULLSTATUS</b></dt> 
<dd>Can be set to yes or no depending on whether or not a http request(GET) to OPTS_STATUSURL is required, it requires that the webserver url(OPTS_STATUSURL) is configured to respond to this request. Nginx(nginx_status) and Apache HTTPD(server-status) offer a functionality to provide the status of the webserver via URL. This requires that USERESOURCES be set to yes. (default: no)  </dd> 
<dt><b>USEPSTREE</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of the &quot;pstree&quot; command should be recorded. Makes use of OPTS_PSTREE to modify its options. Please note that this output is written to a separate file in <i>${BASEDIR}/pstree.log</i> (default: no)  </dd> 
<dt><b>USENETSTAT</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of &quot;ss ${OPTS_NETSTAT}&quot; command should be recorded. Please note that this output is written to a separate file in <i>${BASEDIR}/netstat.log</i> is required by USENETSTATSUM. (default: yes)  </dd> 
<dt><b>USENETSTATSUM</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of &quot;nstat ${OPTS_NETSTAT_SUM}&quot; command should be recorded. This report requires that USENETSTAT be set to &quot;yes&quot;. This output is written in <i>${BASEDIR}/netstat.log</i> (default: no)  </dd> 
<dt><b>USEMYSQL</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of &quot;mysqladmin status&quot; command should be recorded. Before enabling this option, please make sure that DOTMYDOTCNF points to the file that has appropriate credentials for accessing MySQL. Please note that this output is written to a separate file in <i>${BASEDIR}/mysql.log</i> (default: no)  </dd> 
<dt><b>USEMYSQLPROCESSLIST</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of &quot;mysqladmin processlist&quot; command should be recorded. This report requires that USEMYSQL be set to &quot;yes&quot;. This option makes use of MYSQL_PROCESS_LIST, to produce the output vertical or in a table. This output is written in <i>${BASEDIR}/mysql.log</i> (default: no)  </dd> 
<dt><b>USEINNODB</b></dt> 
<dd>Can be set to yes or no depending on whether or not the output of &quot;mysql show engine innodb status&quot; and other variables(pid_files, tmpdir) command should be recorded. This report requires that USEMYSQL be set to &quot;yes&quot;. This output is written in <i>${BASEDIR}/mysql.log</i> (default: no)  </dd>
</dl>
<p>COMMAND OPTIONS</p>
<p>Options used by the tools generating the reports</p>
<dl> 
<dt><b>DOTMYDOTCNF</b></dt> 
<dd>Option required by USEMYSQL, USEMYSQLPROCESSLIST, USEINNODB, defines the path to the mysql client configuration file. (default: &quot;/root/.my.cnf&quot;)  </dd> 
<dt><b>MYSQL_PROCESS_LIST</b></dt> 
<dd>Format to display MySQL process list, options are &quot;table&quot; or &quot;vertical&quot;. This requires that USEMYSQLPROCESSLIST be set &quot;yes&quot;. (default: table).  </dd> 
<dt><b>OPTS_LINKS</b></dt> 
<dd>Options used by links, when using USEFULLSTATUS (default: '-dump')  </dd> 
<dt><b>OPTS_DF</b></dt> 
<dd>df options (default: '-x nfs')  </dd> 
<dt><b>OPTS_FDISK</b></dt> 
<dd>Option used by USEFDISK. (default: &quot;-l&quot;)  </dd> 
<dt><b>OPTS_FREE</b></dt> 
<dd>free options (default: &quot;&quot;)  </dd> 
<dt><b>OPTS_IOSTAT</b></dt> 
<dd>iostat options (default: &quot;-t -x 1 3&quot; )  </dd> 
<dt><b>OPTS_IOTOP</b></dt> 
<dd>iotop options (default: &quot;-b -o -t -n 3&quot;)  </dd> 
<dt><b>OPTS_NETSTAT</b></dt> 
<dd>ss options (default: &quot;-atunp&quot;)  </dd> 
<dt><b>OPTS_NETSTAT_SUM</b></dt> 
<dd>nstat statistics options (default: &quot;-a&quot;)  </dd> 
<dt><b>OPTS_PS</b></dt> 
<dd>ps options (default: &quot;auxfww&quot;)  </dd> 
<dt><b>OPTS_PSTREE</b></dt> 
<dd>pstree options (default: &quot;-p&quot;)  </dd> 
<dt><b>OPTS_STATUSURL</b></dt> 
<dd>URL to perform the http request when USEFULLSTATUS is enabled. (default: &quot;http://localhost:80/server-status&quot;)  </dd> 
<dt><b>OPTS_VMSTAT</b></dt> 
<dd>vmstat options (default: &quot;-S M 1 3&quot;)  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Bugs and issues to be submitted via github &lt;https://github.com/rackerlabs/recap/issues&gt;.</p>
 <h2>AUTHOR</h2>
<p>The recap scripts are maintained by Rackspace, the list of contributors is available at https://github.com/rackerlabs/recap/blob/master/CHANGELOG.md#contributors.</p> <h2>SEE ALSO</h2>
<p><b>recap</b>(8), <b>recaplog</b>(8), <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5) <b><a href="/docs/linux/man/5-systemd-timer/">systemd.timer</a></b>(5)</p>
