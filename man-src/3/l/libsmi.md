---
title: "libsmi(3)"
name: "libsmi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsmi/"
description: "libsmi – library to access SMI management information"
---

<p>libsmi – library to access SMI management information</p> <h2>DESCRIPTION</h2>
<p>This library contains functions that allow access to SMI management information stored in repositories that are managed by <b>libsmi</b>, currently directories containing SMIv1/v2 and SMIng MIB module files.</p>
<p>The libsmi API is defined in <b>smi.h</b>. Functions are documented in <b>smi_config</b>(3), <b>smi_module</b>(3), <b>smi_node</b>(3), <b>smi_type</b>(3), and <b>smi_macro</b>(3).</p>
<p>The purpose of libsmi is to separate the weird parsing and handling of MIB modules from management applications. MIB modules conforming to SMIv1, SMIv2 and SMIng - a new language for management information, developed at the Technical University of Braunschweig, Germany - can be handled by libsmi.</p>
<p>NOTE: SMIng support in the current release of libsmi is neither stable nor representing the work done in the IETF SMING working group. It is based research efforts at TU Braunschweig and within the IRTF in 1999-2000.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;smi.h&gt;
 
int main(int argc, char *argv[])
{
    SmiNode *smiNode;
    int oidlen, first = 1;
    
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: smisubtree oid\n&quot;);
        exit(1);
    }
 
    smiInit(NULL);
 
    for((smiNode = smiGetNode(NULL, argv[1])) &amp;&amp;
            (oidlen = smiNode-&gt;oidlen);
        smiNode &amp;&amp; (first || smiNode-&gt;oidlen &gt; oidlen);
        smiNode = smiGetNextNode(smiNode, SMI_NODEKIND_ANY),
            first = 0) {
 
        printf(&quot;%*s%-32s\n&quot;,
               (smiNode-&gt;oidlen - oidlen + 1) * 2, &quot; &quot;,
               smiNode-&gt;name);
        
    };
    
    exit(0);
}</pre> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>RFCs 2578-2580</b> specify the SMIv2 standard [STD 58]. The (obsolete) SMIng specification has been a working document of the IRTF Network Management Working Group (NMRG) (draft-irtf-nmrg-sming-02).</p>
<p><b>smi.h</b>, <b>smi_config</b>(3), <b>smi_module</b>(3), <b>smi_node</b>(3), <b>smi_type</b>(3), <b>smi_macro</b>(3), </p> <h2>AUTHOR</h2>
<p>(C) 1999-2001 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
