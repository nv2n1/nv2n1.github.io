---
title: "pmnewcontext(3)"
name: "pmnewcontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnewcontext/"
description: "pmNewContext – establish a new PMAPI context"
---

<p><b>pmNewContext</b> - establish a new PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNewContext(int <i>type</i>, const char *<i>name</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on some host, or a set of archives of performance metrics as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), or a stand-alone connection on the local host that does not involve <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
<p><b>pmNewContext</b> may be used to establish a new context. The source of the metrics is identified by <i>name</i>, and may be either a host name (<i>type</i> is <b>PM_CONTEXT_HOST</b>), or a comma-separated list of names referring to a set of archives (<i>type</i> is <b>PM_CONTEXT_ARCHIVE</b>). Each element of the list may either be the base name common to all of the physical files of an archive or the name of a directory containing archives.</p>
<p>For a <i>type</i> of <b>PM_CONTEXT_HOST</b>, in addition to identifying a host the <i>name</i> may also be used to encode additional optional information in the form of a <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) port number, a <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) hostname and a proxy port number. For example the <i>name</i> &quot;app23:14321,4321@firewall.example.com:11111&quot; specifies a connection on port <i>14321</i> (or port <i>4321</i> if <i>14321</i> is unavailable) to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the host <i>app23</i> via port <i>11111</i> to <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) on the host <i>firewall.example.com</i>.</p>
<p>Alternatively, for a <i>type</i> of <b>PM_CONTEXT_HOST</b>, <i>name</i> may be <b>unix:</b> for an authenticated Unix domain socket connection to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the localhost or <b>local:</b> for an authenticated connection to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the localhost via a Unix domain socket if available, else via an internet socket connection to <b>localhost</b>. <b>local:</b> is the default choice for most applications when calling <b>pmNewContext</b> to establish a context for <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the local host.</p>
<p>For a <i>type</i> of <b>PM_CONTEXT_ARCHIVE</b>, each element of the list of names in <i>name</i> may also be the name of any of the physical files of an archive, e.g. <i>myarchive</i><b>.meta</b> (the metadata file) or <i>myarchive</i><b>.index</b> (the temporal index) or <i>myarchive</i><b>.0</b> (the first data volume of the archive) or <i>myarchive</i><b>.0.bz2</b> or <i>myarchive</i><b>.0.bz</b> (the first data volume compressed with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1)) or <i>myarchive</i><b>.0.gz</b> or <i>myarchive</i><b>.0.Z</b> or <i>myarchive</i><b>.0.z</b> (the first data volume compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1)), <i>myarchive</i><b>.1</b> or <i>myarchive</i><b>.3.bz2</b> or <i>myarchive</i><b>.42.gz</b> etc.</p>
<p>If more than one archive is specified for a <i>type</i> of <b>PM_CONTEXT_ARCHIVE</b>, there are some restrictions on the archives within the set:</p>
<ul> <li>The archives must all have been generated on the same host.</li> <li>The archives must not overlap in time.</li> <li>The archives must all have been created using the same time zone.</li> <li>The <i>PMID</i> of each metric should be the same in all of the archives. Multiple <i>PMID</i>s are currently tolerated by using the first <i>PMID</i> defined for each metric and ignoring subsequent <i>PMID</i>s.</li> <li>The type of each metric must be the same in all of the archives.</li> <li>The semantics of each metric must be the same in all of the archives.</li> <li>The units of each metric must be the same in all of the archives.</li> <li>The instance domain of each metric must be the same in all of the archives.</li>
</ul>
<p>In the case where <i>type</i> is <b>PM_CONTEXT_LOCAL</b>, <i>name</i> is ignored, and the context uses a stand-alone connection to the PMDA methods used by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1). The mechanism in the library uses the same ``plugin'' architecture that operates between <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and DSO PMDAs, so operations involve function calls rather than IPC message passing - for <b>PM_CONTEXT_LOCAL</b> contexts this may mean lower latency for operations like <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), but at the cost of longer initialization time and possible access control differences compared to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1). When this type of context is used, the range of accessible performance metrics is constrained to those from the DSO PMDAs defined in the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) configuration file <b>/etc/pcp/pmcd/pmcd.conf</b>, so those reported by the command</p>
<p> <br/> $ awk '$3 == &quot;dso&quot; {print}' /etc/pcp/pmcd/pmcd.conf <br/> <br/> or alternatively reported by the command</p>
<p> <br/> $ pminfo -f pmcd.agent.type | grep 'value 0' <br/> <br/> This usually means the PMDA exporting metrics from the operating system and the ``pmcd'', ``pmproxy'' and may includes some others like ``mmv''. Alternate DSO PMDAs can be used, refer to <b>pmSpecLocalPMDA</b>(3).</p>
<p>In the case where <i>type</i> is <b>PM_CONTEXT_HOST</b>, additional flags can be added to the <i>type</i> to indicate if the connection to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) should be encrypted (<b>PM_CTXFLAG_SECURE</b>), should be encrypted if possible (<b>PM_CTXFLAG_RELAXED</b>), is deferred (<b>PM_CTXFLAG_SHALLOW</b>), should use authentication (<b>PM_CTXFLAG_AUTH</b>), should be a connection to a container (<b>PM_CTXFLAG_CONTAINER</b>), or if the file descriptor used to communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), should not be shared across contexts (<b>PM_CTXFLAG_EXCLUSIVE</b>). Both the <b>PM_CTXFLAG_SHALLOW</b> and <b>PM_CTXFLAG_EXCLUSIVE</b> flags are now deprecated and ignored.</p>
<p>When <i>type</i> is <b>PM_CONTEXT_ARCHIVE</b>, additional flags can be added to the <i>type</i> for restricted handling of the archive suited to applications that are aware of the structure of PCP archives, namely <b>PM_CTXFLAG_NO_FEATURE_CHECK</b> (do not check feature compatibility for archive label records), <b>PM_CTXFLAG_METADATA_ONLY</b> (open only the metadata, not the data volume(s) nor the index) and <b>PM_CTXFLAG_LAST_VOLUME</b> (open the archive at the start of the <i>last</i> data volume, instead of the default start of the <i>first</i> data volume).</p>
<p>Multiple flags can be specified by bit-wise ``or-ing'' of the <b>PM_CTXFLAG</b> macros, but not all combinations make sense, e.g. if <b>PM_CTXFLAG_METADATA_ONLY</b> and <b>PM_CTXFLAG_LAST_VOLUME</b> are specified, <b>PM_CTXFLAG_METADATA_ONLY</b> takes precedence.</p>
<p>The initial instance profile is set up to select all instances in all instance domains. In the case of a set of archives, the initial collection time is also set to zero, so that an initial <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) will result in the earliest set of metrics being returned from the set of archives.</p>
<p>Once established, the association between a context and a source of metrics is fixed for the life of the context, however routines are provided to independently manipulate both the instance profile (see <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3) and <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3)) and the collection time for archives (see <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3)).</p>
<p><b>pmNewContext</b> returns a handle that may be used with subsequent calls to <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3).</p>
<p>The new context remains the current PMAPI context for all subsequent calls across the PMAPI, until another call to <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) is made, or the context is explicitly changed with a call to <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3) or <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3), or destroyed using <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3).</p>
<p>When attempting to connect to a remote <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on a machine that is booting, <b>pmNewContext</b> could potentially block for a long time until the remote machine finishes its initialization. <b>pmNewContext</b> will abort and return an error if the connection has not been established after some specified interval has elapsed. The default interval is 5 seconds. This may be modified by setting <b>PMCD_CONNECT_TIMEOUT</b> in the environment to a real number of seconds for the desired timeout. This is most useful in cases where the remote host is at the end of a slow network, requiring longer latencies to establish the connection correctly.</p> <h2>CAVEATS</h2>
<p>When using a <i>type</i> of <b>PM_CONTEXT_LOCAL</b>, the operating system PMDA may export data structures directly from the kernel, which means that the <b>pmNewContext</b> caller should be an executable program compiled for the same object code format as the booted kernel.</p>
<p>In addition, applications using a <b>PM_CONTEXT_LOCAL</b> context must be single-threaded because the various DSO PMDAs may not be thread-safe. This restriction is enforced at the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), where routines may return the error code <b>PM_ERR_THREAD</b> if the library detects calls from more than one thread.</p>
<p>Applications that use <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) should exercise caution because the static fields in <i>struct hostent</i> may not be preserved across some <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) calls. In particular, <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmreconnectcontext/">pmReconnectContext</a></b>(3) both may call <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) internally.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_PERMISSION</b></p>
<dl> 
 
<dd>No permission to perform requested operation</dd>
</dl>
<p><b>PM_ERR_CONNLIMIT</b></p>
<dl> 
 
<dd>PMCD connection limit for this host exceeded</dd>
</dl>
<p><b>PM_ERR_NOCONTEXT</b></p>
<dl> 
 
<dd>Requested context type was not <b>PM_CONTEXT_LOCAL</b>, <b>PM_CONTEXT_HOST</b> or <b>PM_CONTEXT_ARCHIVE</b>.</dd>
</dl>
<p><b>PM_ERR_LOGOVERLAP</b></p>
<dl> 
 
<dd>Archives overlap in time</dd>
</dl>
<p><b>PM_ERR_LOGHOST</b></p>
<dl> 
 
<dd>Archives differ by host</dd>
</dl>
<p><b>PM_ERR_LOGCHANGETYPE</b></p>
<dl> 
 
<dd>The type of a metric differs among archives</dd>
</dl>
<p><b>PM_ERR_LOGCHANGESEM</b></p>
<dl> 
 
<dd>The semantics of a metric differs among archives</dd>
</dl>
<p><b>PM_ERR_LOGCHANGEINDOM</b></p>
<dl> 
 
<dd>The instance domain of a metric differs among archives</dd>
</dl>
<p><b>PM_ERR_LOGCHANGEUNITS</b></p>
<dl> 
 
<dd>The units of a metric differs among archives</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PMCD_CONNECT_TIMEOUT</b></dt> 
<dd>Timeout period (in seconds) for <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) connection attempts.</dd> 
<dt><b>PMCD_PORT</b></dt> 
<dd>TCP/IP port(s) for connecting to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), historically was 4321 and more recently the officially registered port 44321; in the current release, <b>pmcd</b> listens on both these ports as a transitional arrangement. If used, should be set to a comma-separated list of numerical port numbers.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmreconnectcontext/">pmReconnectContext</a></b>(3), <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3), <b>pmSpecLocalPMDA</b>(3), <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3), <b><a href="/docs/linux/man/3-pmwhichcontext/">pmWhichContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
