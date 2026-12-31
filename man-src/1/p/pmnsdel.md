---

title: "pmnsdel(1)"
name: "pmnsdel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmnsdel/"
description: "pmnsdel – delete a subtree of names from the Performance Co-Pilot PMNS"
---

<p><b>pmnsdel</b> - delete a subtree of names from the Performance Co-Pilot PMNS</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmnsdel [-?] [-D debug] [-n namespace] metricpath [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmnsdel</b> removes subtrees of names from a Performance Metrics Name Space (PMNS), as used by the components of the Performance Co-Pilot (PCP).</p>
<p>Normally <b>pmnsdel</b> operates on the default Performance Metrics Name Space (PMNS), however if the <b>-n</b> option is specified an alternative namespace is used from the file <i>namespace</i>.</p>
<p>The default PMNS is found in the file <i>$PCP_VAR_DIR/pmns/root</i> unless the environment variable <b>PMNS_DEFAULT</b> is set, in which case the value is assumed to be the pathname to the file containing the default PMNS.</p>
<p>The metric names to be deleted are all those for which one of the <i>metricpath</i> arguments is a prefix in the PMNS, see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
<p>All of the files defining the PMNS must be located within the directory that contains the root of the PMNS, and this would typically be <b>$PCP_VAR_DIR/pmns</b> for the default PMNS, and this would typically imply running <b>pmnsdel</b> as root.</p>
<p>Provided some initial integrity checks are satisfied, <b>pmnsdel</b> will update the necessary PMNS files. Should an error be encountered the original namespace is restored. Note that any PMNS files that are no longer referenced by the modified namespace will not be removed, even though their contents are not part of the new namespace.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>CAVEATS</h2>
<p>Once the writing of the new <i>namespace</i> file has begun, the signals SIGINT, SIGHUP and SIGTERM will be ignored to protect the integrity of the new files.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/root</i></dt> 
<dd>the default PMNS, when the environment variable <b>PMNS_DEFAULT</b> is unset</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmnsadd/">pmnsadd</a></b>(1), <b><a href="/docs/linux/man/1-pmnsmerge/">pmnsmerge</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
