---
title: "afszcm.cat(5)"
name: "afszcm-cat"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afszcm-cat/"
description: "afszcm.cat – Error message catalog for debugging the Cache Manager"
---

<p>afszcm.cat – Error message catalog for debugging the Cache Manager</p> <h2>DESCRIPTION</h2>
<p>The <i>afszcm.cat</i> file is a message catalog for the Cache Manager. The <b>fstrace dump</b> command interpreter uses it in conjunction with the standard UNIX catalog utilities to translate Cache Manager operation codes into character strings as it writes traces in the <b>fstrace</b> trace log, which makes the log more readable.</p>
<p>The conventional location for the file is the <i>/etc/openafs/C/</i> directory. It can be placed in another directory if the NLSPATH and LANG environment variables are set appropriately.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>fstrace_dump</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
