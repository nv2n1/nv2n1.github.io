---
title: "pmlogger_merge(1)"
name: "pmlogger_merge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogger_merge/"
description: "pmlogger_merge – helper script to merge Performance Co-Pilot archives"
---

<p><b>pmlogger_merge</b> - helper script to merge Performance Co-Pilot archives</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlogger_merge [-fNVE?] [input-basename ... output-name]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogger_merge</b> is a helper script that is used by <b>pmlogger_daily</b>(1) when merging all of the Performance Co-Pilot (PCP) archives for a single host on a single day into a combined PCP archive.</p>
<p><b>pmlogger_merge</b> is a wrapper script for <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1) that merges all of the archives matching the <i>input-basename</i> arguments and creates a new archive using <i>output-name</i> as the base name for the physical files that constitute an archive. The <i>input-basename</i> arguments may contain meta characters in the style of <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).</p>
<p>If any of the files that are components of the <i>input-basename</i> archives has been compressed then on success <b>pmlogger_merge</b> will compress <i>output-name</i> using <b>pmlogcompress</b>(1).</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This option causes all of the input files to be removed once the output archive has been created.</dd> 
<dt><b>-N</b>, <b>--showme</b></dt> 
<dd>Runs <b>pmlogger_merge</b> in a ``show me'' or ``dry run'' mode where the tasks that would be performed are reported, but no changes are made. This is typically used for debugging in combination with one (verbose) or two (very verbose) <b>-V</b> options.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity in the output progress report.</dd> 
<dt><b>-E</b>, <b>--expunge</b></dt> 
<dd>When metric metadata differences are encountered between archives to be merged, the default behaviour is for <b>pmlogger_merge</b> to fail with a fatal error and the <i>output-name</i> archive is not created. The <b>-E</b> flag instead issues a warning and excludes the affected metrics from the merged output archive. This is intended for automated daily archive rotation where it is highly desirable for unattended daily archive merging, rewriting and compression to succeed. See also <b>pmlogger_daily</b>(1) and the <b>-x</b> flag to <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmlogcompress</b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmlogger_daily</b>(1).</p>
