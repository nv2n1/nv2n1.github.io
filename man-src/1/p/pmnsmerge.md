---

title: "pmnsmerge(1)"
name: "pmnsmerge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmnsmerge/"
description: "pmnsmerge – merge multiple versions of a Performance Co-Pilot PMNS"
---

<p><b>pmnsmerge</b> - merge multiple versions of a Performance Co-Pilot PMNS</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmnsmerge [-adfxv] [-D debug] infile [...] outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmnsmerge</b> merges multiple instances of a Performance Metrics Name Space (PMNS), as used by the components of the Performance Co-Pilot (PCP).</p>
<p>Each <i>infile</i> argument names a file that includes the root of a PMNS, of the form</p>

<pre>root {
    /* arbitrary stuff */
}</pre>
<p>The order in which the <i>infile</i> files are processed is determined by the presence or absence of embedded control lines of the form</p>
<p>#define _DATESTAMP <i>YYYYMMDD</i></p>
<p>Files without a control line are processed first and in the order they appear on the command line. The other files are then processed in order of ascending _DATESTAMP.</p>
<p>The <b>-a</b> option suppresses the argument re-ordering and processes all files in the order they appear on the command line.</p>
<p>The merging proceeds by matching names in PMNS, only those <b>new</b> names in each PMNS are considered, and these are added after any existing metrics with the longest possible matching prefix in their names. For example, merging these two input PMNS</p>

<pre>root {                    root {
                              surprise  1:1:3
    mine       1:1:1          mine      1:1:1
    foo                       foo
                              yawn
    yours      1:1:2
}                         }
foo {                     foo {
    fumble     1:2:1
                              mumble    1:2:3
    stumble    1:2:2          stumble   1:2:2
}                         }
                          yawn {
                              sleepy    1:3:1
                          }</pre><p>Produces the resulting PMNS in <i>out</i>.</p>

<pre>root {
    mine      1:1:1
    foo
    yours     1:1:2
    surprise  1:1:3
    yawn
}
foo {
    fumble    1:2:1
    stumble   1:2:2
    mumble    1:2:3
}
yawn {
    sleepy    1:3:1
}</pre>
<p>To avoid accidental over-writing of PMNS files, <i>outfile</i> is expected to not exist when <b>pmnsmerge</b> starts. The <b>-f</b> option allows an existing <i>outfile</i> to be unlinked (if possible) and truncated before writing starts.</p>
<p>Normally duplicate names for the same Performance Metric Identifier (PMID) in a PMNS are allowed. The <b>-d</b> option is the default option and is included for backwards compatibility. The <b>-x</b> option reverses the default and <b>pmnsmerge</b> will report an error and exit with a non-zero status if a duplicate name is found for a PMID in any of the <i>input</i> PMNS files or in the merged <i>output</i> PMNS.</p>
<p>The <b>-v</b> option produces one line of diagnostic output as each <i>infile</i> is processed.</p>
<p>Once all of the merging has been completed, <b>pmnsmerge</b> will attempt to load the resultant namespace using <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) - if this fails for any reason, <i>outfile</i> will still be created, but <b>pmnsmerge</b> will report the problem and exit with non-zero status.</p>
<p>Using <b>pmnsmerge</b> with a single <i>input</i> argument allows that PMNS file to be checked. In addition to syntactic checking, specifying <b>-x</b> will also enable a check for duplicate names for all PMIDs.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Process files in command line order.</dd> 
<dt><b>-d</b>, <b>--dupok</b></dt> 
<dd>Allow duplicate metric names per PMID. This is the default.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite output file if it already exists.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose input processing.</dd> 
<dt><b>-x</b>, <b>--nodups</b></dt> 
<dd>Do not allow duplicate metric names per PMID.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>CAVEATS</h2>
<p>Once the writing of the new <i>outfile</i> file has begun, the signals SIGINT, SIGHUP and SIGTERM will be ignored to protect the integrity of the new file.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmnsadd/">pmnsadd</a></b>(1), <b><a href="/docs/linux/man/1-pmnsdel/">pmnsdel</a></b>(1), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
