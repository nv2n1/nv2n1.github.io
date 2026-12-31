---

title: "condor_rmdir(1)"
name: "condor_rmdir"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_rmdir/"
description: "Windows-only no-fail deletion of directories"
---

<p>condor_rmdir – HTCondor Manual</p>
<p>Windows-only no-fail deletion of directories</p>
 <h2>SYNOPSIS</h2>
<p>condor_rmdir [/HELP | /? ]</p><p>condor_rmdir @filename</p><p>condor_rmdir [/VERBOSE ] [/DIAGNOSTIC ] [/PATH:&lt;path&gt; ] [/S ] [/C ] [/Q ] [/NODEL ] directory</p><h2>DESCRIPTION</h2>
<p><i>condor_rmdir</i> can delete a specified <i>directory</i>, and will not fail if the directory contains files that have ACLs that deny the SYSTEM process delete access, unlike the built-in Windows <i>rmdir</i> command.</p>
<p>The directory to be removed together with other command line arguments may be specified within a file named <i>filename</i>, prefixing this argument with an <b>@</b> character.</p>
<p>The <i>condor_rmdir.exe</i> executable is intended to be used by HTCondor with the <b>/S</b> <b>/C</b> options, which cause it to recurse into subdirectories and continue on errors.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>/HELP</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>/?</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>/VERBOSE</b></dt> 
<dd>Print detailed output.</dd> 
<dt><b>/DIAGNOSTIC</b></dt> 
<dd>Print out the internal flow of control information.</dd> 
<dt><b>/PATH:&lt;path&gt;</b></dt> 
<dd>Remove the directory given by <b>&lt;path&gt;</b>.</dd> 
<dt><b>/S</b></dt> 
<dd>Include subdirectories in those removed.</dd> 
<dt><b>/C</b></dt> 
<dd>Continue even if access is denied.</dd> 
<dt><b>/Q</b></dt> 
<dd>Print error output only.</dd> 
<dt><b>/NODEL</b></dt> 
<dd>Do not remove directories. ACLs may still be changed.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_rmdir</i> will exit with a status value of 0 (zero) upon success, and it will exit with the standard HRESULT error code upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
