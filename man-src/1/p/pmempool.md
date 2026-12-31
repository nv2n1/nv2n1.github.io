---

title: "pmempool(1)"
name: "pmempool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool/"
description: "pmempool – Persistent Memory Pool Management Tool"
---

<p><b>pmempool</b> - Persistent Memory Pool Management Tool</p> <p>NOTE: Support for Windows and FreeBSD deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool [--help] [--version] &lt;command&gt; [&lt;args&gt;]
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool</b> is a management tool for <i>Persistent</i> <i>Memory</i> pool files created by <b>PMDK</b> libraries.</p>
<p>The main purpose of <b>pmempool</b> is to provide a user with a set of utilities for off-line analysis and manipulation of pools created by pmem libraries. The pmempool is a generic command which consists of subcommands for specific purposes. Some of subcommands are required to work <i>without</i> any impact on processed pool, but some of them <i>may</i> create a new or modify an existing one.</p>
<p>The <b>pmempool</b> may be useful for troubleshooting by system administrators and for software developers who work on applications based on <b>PMDK</b>. The latter may find these tools useful for testing and debugging purposes also.</p> <h2>OPTIONS</h2>
<p>-V, --version</p>
<p>Prints the version of <b>pmempool</b>.</p>
<p>-h, --help</p>
<p>Prints synopsis and list of commands.</p> <h2>COMMANDS</h2>
<p>Currently there is a following set of commands available:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-info/">pmempool-info</a></b>(1) - Prints information and statistics in human-readable format about specified pool.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-check/">pmempool-check</a></b>(1) - Checks pool’s consistency and repairs pool if it is not consistent.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-create/">pmempool-create</a></b>(1) - Creates a pool of specified type with additional properties specific for this type of pool.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-dump/">pmempool-dump</a></b>(1) - Dumps usable data from pool in hexadecimal or binary format.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-rm/">pmempool-rm</a></b>(1) - Removes pool file or all pool files listed in pool set configuration file.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/1-pmempool-convert/">pmempool-convert</a></b>(1) - Updates the pool to the latest available layout version.</dd> 
<dt>•</dt> 
<dd><b>pmempool-sync</b>(1) - Synchronizes replicas within a poolset.</dd> 
<dt>•</dt> 
<dd><b>pmempool-transform</b>(1) - Modifies internal structure of a poolset.</dd> 
<dt>•</dt> 
<dd><b>pmempool-feature</b>(1) - Toggle or query a poolset features.</dd>
</dl>
<p>In order to get more information about specific <i>command</i> you can use <b>pmempool help .</b></p> <h2>DEBUGGING</h2>
<p>The debug logs are available only in the debug version of the tool, which is not provided by binary packages, but can be built from sources. The <b>pmempool.static-debug</b> binary blob can be found in the `src/tools/pmempool/' subdirectory.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_TOOL_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEMPOOL_TOOL_LOG_LEVEL</b> enables trace points in the debug version of the tool, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEMPOOL_TOOL_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged (in addition to returning the <i>errno</i>-based errors as usual).</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the tool.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>pmempool</b> developers.</dd>
</dl>
<p>Unless <b>PMEMPOOL_TOOL_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_TOOL_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEMPOOL_TOOL_LOG_FILE</b> is not set, output is written to <i>stderr</i>.</p> <h2>SEE ALSO</h2>
<p><b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
