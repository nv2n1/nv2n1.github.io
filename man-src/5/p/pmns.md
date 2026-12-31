---
title: "pmns(5)"
name: "pmns"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmns/"
description: "PMNS – the performance metrics name space"
---

<p><b>PMNS</b> - the performance metrics name space</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_VAR_DIR/pmns</code></pre><h2>DESCRIPTION</h2>
<p>When using the Performance Metrics Programming Interface (PMAPI) of the Performance Co-Pilot (PCP), performance metrics are identified by an external name in a hierarchic Performance Metrics Name Space (PMNS), and an internal identifier, the Performance Metric Identifier (PMID).</p>
<p>A PMNS specifies the association between a metric's name and its PMID.</p>
<p>A PMNS is defined on one or more ASCII source files.</p>
<p>Loading of a PMNS is done by calling <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3).</p>
<p>As of Version 3.10.3 of PCP, by default duplicate names for the same PMID <b>are</b> allowed in the PMNS, although <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) provides an alternative interface with user-defined control over the processing of duplicate names in the PMNS. The external format for a PMNS conforms to the syntax and semantics described in the following sections.</p>
<p>There is one default PMNS in the files below <i>$PCP_VAR_DIR/pmns</i>, although users and application developers are free to create and use alternate PMNS's. For an example of this, see the PCP Tutorial in <i>$PCP_DEMOS_DIR/Tutorial</i>.</p>
<p>Although an application can call <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), normally this is only done directly for the <b>-n</b> command line option where an explicit root PMNS file is specified. Since PCP version 2 uses a distributed PMNS (see below), an application can extract PMNS information from a host's PMCD or an archive. If the PMNS source is a version 1 archive (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)), however, then the local PMNS will be loaded using the path specified by the environment variable <b>PMNS_DEFAULT</b>.</p> <h2>DISTRIBUTED PMNS</h2>
<p>In PCP version 1, the PMNS functions in the API all operated on a PMNS loaded locally from a file. Since PCP version 2, however, PMNS functions may get the PMNS information remotely from a PMCD or directly from the meta data of an archive.</p> <h2>PROCESSING FRAMEWORK</h2>
<p>The PMNS specification is initially passed through <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1). This means the following facilities may be used in the specification</p>
<dl> 
<dt>+</dt> 
<dd>C-style comments</dd> 
<dt>+</dt> 
<dd><i>#include</i> directives</dd> 
<dt>+</dt> 
<dd><i>#define</i> directives and macro substitution</dd> 
<dt>+</dt> 
<dd>conditional processing via <i>#ifdef</i> ... <i>#endif</i>, etc.</dd>
</dl>
<p>When <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1) is executed, the ``standard'' include directories are the current directory and <i>$PCP_VAR_DIR/pmns</i>.</p>
<p>The preprocessing with <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1) may be omitted in some cases where the PMNS is known to <b>not</b> contain any C-style comments, preprocessor directives or macros. Refer to the descriptions of <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) and <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) for details.</p> <h2>SYNTAX</h2>
<p>The general syntax for a non-leaf node in the PMNS is as follows</p>

<pre>pathname {
        name      [pmid]
        ...
}</pre>
<p>Where <i>pathname</i> is the full pathname from the root of the PMNS to this non-leaf node, with each component in the pathname separated by a ``.''. The root node for the PMNS must have the special name ``root'', but the common prefix ``root.'' must be omitted from all pathnames. Each component in the pathname is drawn from the <b><a href="/docs/linux/man/7-ascii/">ASCII</a></b>(7) character set, beginning with an alphabetic character, and followed by zero or more characters drawn from the alphabetics, the digits and the underscore ``_'') character. For alphabetic characters in a pathname component, upper and lower case are distinguished.</p>
<p>Non-leaf nodes in the PMNS may be defined in any order.</p>
<p>The descendent nodes are defined by the set of <i>names</i>, relative to the <i>pathname</i> of their parent non-leaf node. For the descendent nodes, leaf nodes have a <i>pmid</i> specification, non-leaf nodes do not. The syntax for the <i>pmid</i> specification has been chosen to help manage the allocation of PMIDs across disjoint and autonomous domains of administration and implementation. Each <i>pmid</i> consists of 3 integer parts, separated by colons, e.g. 14:27:11. This hierarchic numbering scheme is intended to mirror the implementation hierarchy of performance metric domain, metrics cluster (data structure or operational similarity) and individual metric. In practice, the two leading components are likely to be macros in the PMNS specification source, and <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1) will convert the macros to integers. These macros for the initial components of the <i>pmid</i> are likely to be defined either in a standard include file, e.g. <i>$PCP_VAR_DIR/pmns/stdpmid</i>, or in the current source file.</p>
<p>To support dynamic metrics, where the existence of a metric is known to a PMDA, but not visible in the PMNS, a variant syntax for the <i>pmid</i> is supported, namely a domain number followed by asterisks for the other components of the <i>pmid</i>, e.g. 14:*:*. The corresponding metric name forms the root of a subtree of dynamic metric names defined in the corresponding PMDA as identified by the domain number.</p>
<p>The current allocation of the high-order (PMD or domain) component of PMIDs is as follows.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Range</td> <td style="text-align: center;">Allocation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right; border-right-style: solid;">0</td> <td>reserved</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right; border-right-style: solid;">1-384</td> <td>production PMDAs from PCP packages</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right; border-right-style: solid;">385-510</td> <td>end-user PMDAs (allocate from high to low)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">511</td> <td>reserved for dynamic PMNS entries</td> </tr>
</table> <h2>EXAMPLE</h2>
<pre>#define KERNEL 1
#define FOO 387
root {
    network
    cpu
    dynamic     FOO:*:*
}
#define NETWORK 26
network {
    intrate     KERNEL:NETWORK:1
    packetrate
}
network.packetrate {
    in          KERNEL:NETWORK:35
    out         KERNEL:NETWORK:36
}
#define CPU 10
cpu {
    syscallrate KERNEL:CPU:10
    util
}
#define USER 20
#define SYSTEM 21
#define IDLE 22
cpu.util {
    user        KERNEL:CPU:USER
    sys         KERNEL:CPU:SYSTEM
    idle        KERNEL:CPU:IDLE
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1), <b><a href="/docs/linux/man/3-pcpintro/">PCPIntro</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
