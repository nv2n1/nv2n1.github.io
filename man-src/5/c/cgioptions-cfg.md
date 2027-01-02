---
title: "cgioptions.cfg(5)"
name: "cgioptions-cfg"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cgioptions-cfg/"
description: "cgioptions.cfg – Command-line parameters for the Xymon CGI tools"
---

<p>cgioptions.cfg – Command-line parameters for the Xymon CGI tools</p>
 <h2>SYNOPSIS</h2>
<pre><code>$XYMONHOME/etc/cgioptions.cfg</code></pre><h2>DESCRIPTION</h2>
<p><i>cgioptions.cfg(1)</i> controls the command-line options passed to all of the Xymon CGI tools through their respective shell-script wrappers. Typically the options listed here are used for system-wide configuration of the CGI utilities, e.g. to define where they read configuration files.</p>
<p>The exact set of command-line options available are described in the man-page for each of the CGI utilities.</p>
<p>The file is &quot;sourced&quot; into the shell script wrapper, so assignments to the CGI-specific variables must follow standard shell-script syntax.</p>
 <h2>SETTINGS</h2>
<dl> 
<dt>CGI_ACKINFO_OPTS</dt> 
<dd>Options for the <i>ackinfo.cgi(1)</i> utility.  </dd> 
<dt>CGI_ACK_OPTS</dt> 
<dd>Options for the <i>acknowledge.cgi(1)</i> utility.  </dd> 
<dt>CGI_CSVINFO_OPTS</dt> 
<dd>Options for the <i>csvinfo.cgi(1)</i> utility.  </dd> 
<dt>CGI_DATEPAGE_OPTS</dt> 
<dd>Options for the <i>datepage.cgi(1)</i> utility.  </dd> 
<dt>CGI_ENADIS_OPTS</dt> 
<dd>Options for the <i>enadis.cgi(8)</i> utility.  </dd> 
<dt>CGI_EVENTLOG_OPTS</dt> 
<dd>Options for the <i>eventlog.cgi(1)</i> utility.  </dd> 
<dt>CGI_FINDHOST_OPTS</dt> 
<dd>Options for the <i>findhost.cgi(1)</i> utility.  </dd> 
<dt>CGI_HIST_OPTS</dt> 
<dd>Options for the <i>history.cgi(1)</i> utility.  </dd> 
<dt>CGI_COLUMNDOC_OPTS</dt> 
<dd>Xymon-specific options for column documentation. This uses the <i>csvinfo.cgi(1)</i> utility with the <b>server/etc/columndoc.cfg</b> configuration file.  </dd> 
<dt>CGI_CONFREPORT_OPTS</dt> 
<dd>Options for the <i>confreport.cgi(1)</i> utility.  </dd> 
<dt>CGI_SHOWGRAPH_OPTS</dt> 
<dd>Options for the <i>showgraph.cgi(1)</i> utility.  </dd> 
<dt>CGI_HOSTGRAPHS_OPTS</dt> 
<dd>Options for the <i>hostgraphs.cgi(1)</i> utility.  </dd> 
<dt>CGI_CRITEDIT_OPTS</dt> 
<dd>Options for the <i>criticaleditor.cgi(1)</i> utility.  </dd> 
<dt>CGI_CRITVIEW_OPTS</dt> 
<dd>Options for the <i>criticalview.cgi(1)</i> utility.  </dd> 
<dt>CGI_REPLOG_OPTS</dt> 
<dd>Options for the <i>reportlog.cgi(1)</i> utility.  </dd> 
<dt>CGI_REP_OPTS</dt> 
<dd>Options for the <i>report.cgi(1)</i> utility.  </dd> 
<dt>CGI_SNAPSHOT_OPTS</dt> 
<dd>Options for the <i>snapshot.cgi(1)</i> utility.  </dd> 
<dt>CGI_SVCHIST_OPTS</dt> 
<dd>Options for the <i>svcstatus.cgi(1)</i> utility when used to view historical logs. Note that the &quot;--historical&quot; option must be included in this setting.  </dd> 
<dt>CGI_SVC_OPTS</dt> 
<dd>Options for the <i>svcstatus.cgi(1)</i> utility.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(7), the individual CGI utility man-pages.</p>
