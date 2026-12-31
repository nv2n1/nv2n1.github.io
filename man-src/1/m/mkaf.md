---

title: "mkaf(1)"
name: "mkaf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkaf/"
description: "mkaf – create a Performance Co-Pilot archive folio"
---

<p><b>mkaf</b> - create a Performance Co-Pilot archive folio</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/mkaf [-?] [findopts] filename ...</code></pre><h2>DESCRIPTION</h2>
<p>A collection of one or more Performance Co-Pilot (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)) archives may be combined with <b>mkaf</b> to produce a PCP archive folio and the associated archive folio control file. Some PCP tools use <b>mkaf</b> to create archive folios, e.g. the ``record'' facility in the <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) and <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) tools, to facilitate playback with <b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1).</p>
<p><b>mkaf</b> processes each <i>filename</i> argument, and if this is a component file from a PCP archive that archive is added to the folio.</p>
<p>If <i>filename</i> is a directory, then this is searched recursively using <b><a href="/docs/linux/man/1-find/">find</a></b>(1). Any <i>filename</i> argument beginning with a ``-'' is assumed to be a <b><a href="/docs/linux/man/1-find/">find</a></b>(1) command line option (<i>findopts</i>); the default is <b>-follow</b> if no <i>findopts</i> are specified.</p>
<p>The first named archive in the folio is assumed to be associated with the default host for any tool that tries to replay multiple archives from the folio.</p>
<p>The folio control file is written to standard output, and has the following format.</p>
<dl> 
<dt>1.</dt> 
<dd>The first line contains the word <b>PCPFolio</b>.</dd> 
<dt>2.</dt> 
<dd>The second line contains the tag <b>Version:</b> followed by the format version number (currently 1).</dd> 
<dt>3.</dt> 
<dd>For subsequent lines, blank lines and lines beginning with ``#'' are ignored.</dd> 
<dt>4.</dt> 
<dd>The line beginning with the tag <b>Created:</b> documents where and when the folio was created.</dd> 
<dt>5.</dt> 
<dd>The line beginning with the tag <b>Creator:</b> identifies the tool which created the folio (and is assumed to know how to replay the archive folio). If present, the second argument is the name of a configuration file that the creator tool could use to replay the archive folio, e.g. with the <b>replay</b> command for <b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1). In the case of <b>mkaf</b> (unlike <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) or <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1)) there is no knowledge of the contents of the archives, so the ``creator'' cannot replay the archive, however <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) is able to replay any archive, and so this tool is identified as the <b>Creator:</b> for archive folios created by <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1).</dd> 
<dt>6.</dt> 
<dd>This is then followed by one or more lines beginning with the tag <b>Archive:</b> followed by the hostname and base name of the archive.</dd>
</dl>
<p>For example $ mkaf mydir/gonzo <br/> might produce the following folio control file.</p>

<pre>PCPFolio
Version: 1
# use pmafm(1) to process this PCP archive folio
#
Created: on gonzo at Tue Jul  2 03:35:54 EST 1996
Creator: pmchart
#               Host                    Basename
#
Archive:        gonzo                   mydir/gonzo/960627
Archive:        gonzo                   mydir/gonzo/960628
Archive:        gonzo                   mydir/gonzo/960629
Archive:        gonzo                   mydir/gonzo/960630
Archive:        gonzo                   mydir/gonzo/960701
Archive:        gonzo                   mydir/gonzo/960701.00.10
Archive:        gonzo                   mydir/gonzo/960701.05.25
Archive:        gonzo                   mydir/gonzo/960702.00.10
</pre> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Display usage message and exit.</dd> 
<dt><i>-findopts</i></dt> 
<dd>Options to be passed to <b><a href="/docs/linux/man/1-find/">find</a></b>(1). The default is <b>-follow</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Some informational messages, warnings and pathological conditions are reported on standard error.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmafm/">pmafm</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
