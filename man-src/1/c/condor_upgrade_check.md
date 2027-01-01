---
title: "condor_upgrade_check(1)"
name: "condor_upgrade_check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_upgrade_check/"
description: "condor_upgrade_check – HTCondor Manual"
---

<p>condor_upgrade_check – HTCondor Manual</p>
<p>Check a current install of HTCondor for incompatibilites that may cause issues when upgrading to a new major version.</p>

 <h2>SYNOPSIS</h2>
<p>condor_upgrade_check [--help]</p><p>condor_upgrade_check [--CE] [--all] [--ignore TAG {TAG...}] [--only TAG {TAG...}] [--tags] [--warnings] [--no-warnings] [--dump] [--verbose]</p><h2>DESCRIPTION</h2>
<p><b>condor_upgrade_check</b> is a tool intended to be used by administrators before upgrading an HTCondor install to a new major version. This tool will perform various checks for the current installation against known incompatibilities introduced in the Feature series of HTCondor for a given major version. If a check fails, indicating the current install will have issues with an upgrade, then the tool will do its best to suggest a course of action to take.</p>
<p><b>condor_upgrade_check</b> is intended to be ran on a per-host basis for upgrading a system. Since the CHTC recommends upgrading between major versions in steps (i.e. V23 -&gt; V24 -&gt; V25), the available checks change between major versions. New ones will be added and old ones removed.</p>
<p>Some checks ran by <b>condor_upgrade_check</b> are classified as warnings. These checks output warnings about incompatibilites that the tool is not capable of testing and thus give accurrate feedback. Warnings tend to unconditionally output information.</p>
<p><b>Note:</b></p> <p>Some checks ran by this tool require the tool to be ran as <b>root</b>. If this tool is executed with out <b>root</b> privileges or on a Windows host then any checks that require <b>root</b> will be skipped.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-h/--help</b></dt> 
<dd>Display <b>condor_upgrade_checks</b> usage to the terminal</dd> 
<dt><b>--CE</b></dt> 
<dd>Run available checks for installed HTCondor-CE on host</dd> 
<dt><b>-a/--all</b></dt> 
<dd>Run all available checks ignoring the version check to run</dd> 
<dt><b>-i/--ignore</b> <i>TAG [TAG ...]</i></dt> 
<dd>Ignore checks with a matching <i>TAG</i>. Takes precendence over <b>-only</b></dd> 
<dt><b>-o/--only</b> <i>TAG [TAG ...]</i></dt> 
<dd>Only run checks with a matching <i>TAG</i>. If given the <i>TAG</i> <b>WARNINGS</b> then only checks classified as warnings will be ran.</dd> 
<dt><b>-w/--warnings/--no-warnings</b></dt> 
<dd>Enable/disable output of checks classified as warnings. Default is enabled.</dd> 
<dt><b>-t/--tags</b></dt> 
<dd>Display all available check <i>TAGS</i> to be used by <b>--only</b> and <b>--ignore</b></dd> 
<dt><b>-d/--dump</b></dt> 
<dd>Display information about all available checks.</dd> 
<dt><b>-v/--verbose</b></dt> 
<dd>Increase tool verbosity</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Check hosts installed HTCondor for potential issues caused by incompatibilities when upgrading between major versions.</p> 
<pre>condor_upgrade_check
</pre>
<p>Check hosts installed HTCondor-CE for potential issues caused by incompatibilites when upgrading between major versions.</p> 
<pre>condor_upgrade_check -ce
</pre>
<p>List all available check <i>TAGS</i></p> 
<pre>condor_upgrade_check --tags
</pre>
<p>List information about all available checks</p> 
<pre>condor_upgrade_check --dump
</pre>
<p>Run checks while ignoring specific checks for a host installed HTCondor</p> 
<pre>condor_upgrade_check --ignore BAR BAZ
</pre>
<p>Run only checks classified as warnings for a host installed HTCondor</p> 
<pre>condor_upgrade_check --only warnings
</pre>
<h2>EXIT STATUS</h2>
<p>Returns <b>0</b> when tool is finished running. Returns <b>1</b> for fatal internal errors.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
