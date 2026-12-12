---

title: "hpiel(1)"
name: "hpiel"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpiel/"
description: "hpiel – An openhpi sample application that displays HPI event log entries."
---

<p> hpiel &#8211; An openhpi sample application that displays HPI event log entries. </p>
<h2>SYNOPSIS</h2>
<pre><code>
hpiel[-D nn][-N host[:port]][-C&lt;cfgfile&gt;][-d][-E entity - path][-c - p - r - X - h] hpiel[--domain = nn][--host = host[:port]][--cfgfile = file]
                                                                                         [--del][--entity - path = "entitypath"][--clear-- resource-- rdr-- debug-- help]
</code></pre>
<h2>DESCRIPTION</h2>
<p> hpiel searches the RPT (Resource Present Table) for resources with SAHPI_CAPABILITY_EVENT_LOG and displays event log entries for resources found. </p>
<p> If no domain is selected, hpiel uses a session with the default domain. The selected domain id must be configured via the openhpidclient.conf file specified in the environment.</p>
<h2>OPTIONS</h2>
<h3>Help Options:</h3>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Show help options</dd></dl>
<h3>Application Options:</h3>
<dl>
<dt><code>-d</code>, <code>--del</code></dt>
<dd> Display domain event log entries</dd>
<dt><code>-c</code>, <code>--clear</code></dt>
<dd> Clear log before reading event log entries</dd>
<dt><code>-p</code>, <code>--resource</code></dt>
<dd> Pull resource info along with log entry</dd>
<dt><code>-r</code>, <code>--rdr</code></dt>
<dd> Pull RDR info along with log entry</dd>
<dt><code>-E</code> <i>&quot;epath&quot;</i>, <code>--entity-path</code>=<i>&quot;epath&quot;</i></dt>
<dd> Use entity path epath and display resource</dd>
<dt><code>-D</code> <i>nn</i>, <code>--domain</code>=<i>nn</i></dt>
<dd> Select domain id <i>nn</i></dd>
<dt><code>-X</code>, <code>--debug</code></dt>
<dd> Display debug messages</dd>
<dt><code>-N</code> <i>&quot;host[:port]&quot;</i>, <code>--host</code>=<i>&quot;host[:port]&quot;</i></dt>
<dd> Open session to the domain served by the daemon at the specified URL (host:port). This option overrides the OPENHPI_DAEMON_HOST and OPENHPI_DAEMON_PORT environment variables. If host contains &#8216;:&#8217; (for example IPv6 address) then enclose it in square brackets. For example: <i>&#8220;[::1]&#8221;</i> or <i>&#8220;[::1]:4743&#8221;</i>.</dd>
<dt><code>-C</code> <i>&quot;file&quot;</i>, <code>--cfgfile</code>=<i>&quot;file&quot;</i></dt>
<dd> Use passed file as client configuration file. This option overrides the OPENHPICLIENT_CONf environment variable.</dd></dl>
<p> If neither <code>-d</code> or <code>-E</code> <i>&#8220;epath&#8221;</i> are specified, event log entries will be shown for all supporting resources by default.</p>
<h2>HPI APIs uniquely used in this application</h2>
<dl>
<dd> SaErrorT SAHPI_API saHpiEventLogInfoGet (<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;SaHpiSessionIdT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SessionId,<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;SaHpiResourceIdT&nbsp;&nbsp;&nbsp;&nbsp;ResourceId,<br/>
&nbsp;SAHPI_OUT&nbsp;SaHpiEventLogInfoT&nbsp;&nbsp;*Info ); </dd>
<p> SaErrorT SAHPI_API saHpiEventLogEntryGet (<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;&nbsp;&nbsp;SaHpiSessionIdT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SessionId,<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;&nbsp;&nbsp;SaHpiResourceIdT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ResourceId,<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;&nbsp;&nbsp;SaHpiEventLogEntryIdT&nbsp;&nbsp;&nbsp;&nbsp;EntryId,<br/>
&nbsp;SAHPI_OUT&nbsp;&nbsp;&nbsp;SaHpiEventLogEntryIdT&nbsp;&nbsp;&nbsp;&nbsp;*PrevEntryId,<br/>
&nbsp;SAHPI_OUT&nbsp;&nbsp;&nbsp;SaHpiEventLogEntryIdT&nbsp;&nbsp;&nbsp;&nbsp;*NextEntryId,<br/>
&nbsp;SAHPI_OUT&nbsp;&nbsp;&nbsp;SaHpiEventLogEntryT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*EventLogEntry,<br/>
&nbsp;SAHPI_INOUT&nbsp;SaHpiRdrT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*Rdr,<br/>
&nbsp;SAHPI_INOUT&nbsp;SaHpiRptEntryT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*RptEntry ); </p>
<p> SaErrorT SAHPI_API saHpiEventLogClear (<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;SaHpiSessionIdT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SessionId,<br/>
&nbsp;SAHPI_IN&nbsp;&nbsp;SaHpiResourceIdT&nbsp;&nbsp;&nbsp;&nbsp;ResourceId );</dl>
<h2>SEE ALSO</h2>
<pre>
         hpi_shell
         hpialarms      hpigensimdata  hpireset       hpitop
         hpidomain      hpiinv         hpisensor      hpitree
         hpievents      hpionIBMblade  hpisettime     hpiwdt
         hpifan         hpipower       hpithres       hpixml
         ohdomainlist   ohhandler      ohparam
</pre>
<h2>AUTHORS</h2>
<p> Authors of this man page: </p>
<pre><code>
Peter D Phan(pdphan[at] users.sourceforge.net)
    Ulrich Kleber(ulikleber[at] users.sourceforge.net)
        Anton Pak(avpak[at] users.sourceforge.net)
</code></pre>
