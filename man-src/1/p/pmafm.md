---

title: "pmafm(1)"
name: "pmafm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmafm/"
description: "pmafm – Performance Co-Pilot archive folio manager"
---

<p><b>pmafm</b> - Performance Co-Pilot archive folio manager</p> <h2>SYNOPSIS</h2>
<pre><code>pmafm folioname [command [arg ...]]</code></pre><h2>DESCRIPTION</h2>
<p>A collection of one or more Performance Co-Pilot (PCP) archives may be combined with a control file to produce a PCP archive folio. Archive folios are created using either <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1) or the interactive ``record mode'' services of PCP clients like <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1).</p>
<p><b>pmafm</b> provides a number of services that may be used to process folios. In particular, it provides support for execution of PCP tools using one or more of the component archives within an archive folio.</p>
<p>The target folio is identified by the folio control file <i>folioname</i>. The syntax for a folio control file is described in <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1).</p>
<p>If present, the command and arguments following <i>folioname</i> are interpreted and executed as a single command, otherwise commands are read from standard input.</p>
<p>The following commands are supported.</p>
<dl> 
<dt><b>archives</b></dt> 
<dd>Subsequent commands apply to all archives in the folio.</dd> 
<dt><b>archives</b> <i>N</i>[,...]</dt> 
<dd>Archives within a folio are numbered 1, 2, etc. Subsequent commands are restricted to apply only to the designated archives.</dd> 
<dt><b>archives</b> <i>name</i>[,...]</dt> 
<dd>Archives within a folio have unique names. Subsequent commands are restricted to apply only to the designated archives.</dd> 
<dt><b>check</b></dt> 
<dd>Validate the presence and format of each file in the folio and the component archives.</dd> 
<dt><b>help</b></dt> 
<dd>A brief reminder of the command syntax. <b>?</b> is a synonym for <b>help</b>.</dd> 
<dt><b>hosts</b></dt> 
<dd>Subsequent commands apply to all archives in the folio.</dd> 
<dt><b>hosts</b> <i>hostname</i>[,...]</dt> 
<dd>Subsequent commands are restricted to apply only to those archives that match the designated hostnames.</dd> 
<dt><b>list</b> [<b>verbose</b>]</dt> 
<dd>Display the contents of the folio. By default the control header and the ordinal number, hostname and archive base name for each archive in the folio. The <b>verbose</b> option causes <b>pmafm</b> to dump the label record from each archive using <b>pmlogdump -l</b>.</dd>
<dd>The first named archive in the folio is assumed to be associated with the default host for any tool that tries to replay multiple archives from the folio.</dd></dl>
<dl> 
<dt><b>quit</b></dt> 
<dd>Exit <b>pmafm</b>.</dd> 
<dt><b>remove</b></dt> 
<dd>Echo on standard output the <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) commands required to remove all of the physical files associated with this archive folio.</dd> 
<dt><b>repeat</b> <i>tool</i> [<i>arg</i> ...]</dt> 
<dd>Execute the known PCP <i>tool</i> once per selected archive. For example, the command <br/> repeat pmval -t60 kernel.all.load <br/> would run <b>pmval</b>(1) once per archive, with an appropriate <b>-a</b> argument.</dd> 
<dt><b>replay</b></dt> 
<dd>Some archive folios are created by tools (e.g. <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1)) that provide sufficient information to allow all of the information in all of the archives of a folio to be replayed.</dd> 
<dt>[<b>run</b>] <i>tool</i> [<i>arg</i> ...]</dt> 
<dd>Execute the known PCP <i>tool</i> on the selected archives. Some PCP tools are able to process multiple concurrent archives, and in this case the tool is run once with the list of all selected archives passed via a <b>-a</b> argument. Otherwise, this command is synonymous with <b>repeat</b>.</dd> 
<dt><b>selections</b></dt> 
<dd>Display those archives that would be selected for processing with a <b>repeat</b>, <b>replay</b> or <b>run</b> command.</dd>
</dl>
<p>The restrictions via any <b>hosts</b> and <b>archives</b> commands are conjuncted. These restrictions serve to limit the specific archives processed in the subsequent <b>repeat</b>, <b>replay</b>, <b>run</b> and <b>selections</b> commands. By default, all archives are selected.</p>
<p>Keywords in commands may be abbreviated provided no ambiguity is introduced, e.g. <b>help</b>, <b>hel</b> and <b>he</b> are synonymous, but <b>h</b> is ambiguous.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/config/pmafm/*</i></dt> 
<dd>control files that define the behavior of each PCP tool known to <b>pmafm</b>. This information may be customized or extended, see <i>$PCP_VAR_DIR/config/pmafm/pcp</i> for documentation of the syntax and semantics of these files.</dd> 
<dt><i>$HOME/.pcp/pmafm/*</i></dt> 
<dd>User customization of the control files. All files in this directory are treated in the same manner as control files in the <i>$PCP_VAR_DIR/config/pmafm</i> directory.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1), <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmRecordSetup</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
