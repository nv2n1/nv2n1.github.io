---
title: "pmlogger_rewrite(1)"
name: "pmlogger_rewrite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogger_rewrite/"
description: "pmlogger_rewrite – helper script to rewrite Performance Co-Pilot archives"
---

<p><b>pmlogger_rewrite</b> - helper script to rewrite Performance Co-Pilot archives</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlogger_rewrite [-dNsVvw?] [-c config] archive ...</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogger_rewrite</b> is a helper script that is used by <b>pmlogger_daily</b>(1) when rewriting Performance Co-Pilot (PCP) archives. Rewriting is usually required to accommodate evolutionary changes in metadata so old archives can be updated and then merged with current archives.</p>
<p><b>pmlogger_rewrite</b> is a wrapper script for <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) that will potentially rewrite all of the archives matching the <i>archive</i> arguments. Each <i>archive</i> argument may be a PCP archive file name, the basename for the files in a PCP archive, or a directory (in which case all subordinate PCP archives are found by recursive descent).</p>
<p><b>pmlogrewrite</b> is run with the <b>-i</b> option so rewriting is done ``in place''. The <b>-q</b> option is also used, so if no rewriting is required then no changes are made to the archive files.</p> <h2>OPTIONS</h2>
<p>The following options are passed through to <b>pmlogrewrite</b>: <b>-c</b> (or <b>--config</b>), <b>-d</b> (or <b>--desperate</b>), <b>-s</b> (or <b>--scale</b>), <b>-v</b> (or <b>--verbose)</b> and <b>-w</b> (or <b>--warnings</b>). Refer to <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) for the meaning of these options. <br/>
</p>
<p>The remaining options are:</p>
<dl> 
<dt><b>-N</b>, <b>--showme</b></dt> 
<dd>Runs <b>pmlogger_rewrite</b> in a ``show me'' or ``dry run'' mode where the tasks that would be performed are reported, but no changes are made. This is typically used for debugging in combination with one (verbose) or two (very verbose) <b>-V</b> options.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase script output verbosity.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmlogger_daily</b>(1) and <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1).</p>
