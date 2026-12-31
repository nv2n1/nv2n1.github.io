---
title: "crm_diff(8)"
name: "crm_diff"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_diff/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_diff original_xml operation [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compare two Pacemaker configurations (in XML format) to produce a custom diff-like output, or apply such an output as a patch</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-xml</b></dt> 
<dd>Show original XML options</dd> 
<dt><b>--help-operation</b></dt> 
<dd>Show operation options</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Original XML:</h3>
<dl> 
<dt><b>-o</b>, <b>--original</b>=<i>FILE</i></dt> 
<dd>XML is contained in the named file</dd> 
<dt><b>-O</b>, <b>--original-string</b>=<i>STRING</i></dt> 
<dd>XML is contained in the supplied string</dd>
</dl> <h3>Operation:</h3>
<dl> 
<dt><b>-n</b>, <b>--new</b>=<i>FILE</i></dt> 
<dd>Compare the original XML to the contents of the named file</dd> 
<dt><b>-N</b>, <b>--new-string</b>=<i>STRING</i></dt> 
<dd>Compare the original XML with the contents of the supplied string</dd> 
<dt><b>-p</b>, <b>--patch</b>=<i>FILE</i></dt> 
<dd>Patch the original XML with the contents of the named file</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-c</b>, <b>--cib</b></dt> 
<dd>Compare/patch the inputs as a CIB (includes versions details)</dd>
</dl>
<p><b>-s</b>, <b>--stdin</b></p>
<dl> 
<dt><b>-u</b>, <b>--no-version</b></dt> 
<dd>Generate the difference without versions details</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Obtain the two different configuration files by running cibadmin on the two cluster setups to compare:</p>
<dl> 
 
<dd># cibadmin --query &gt; cib-old.xml</dd> 
 
<dd># cibadmin --query &gt; cib-new.xml</dd>
</dl>
<p>Calculate and save the difference between the two files:</p>
<dl> 
 
<dd># crm_diff --original cib-old.xml --new cib-new.xml &gt; patch.xml</dd>
</dl>
<p>Apply the patch to the original file:</p>
<dl> 
 
<dd># crm_diff --original cib-old.xml --patch patch.xml &gt; updated.xml</dd>
</dl>
<p>Apply the patch to the running cluster:</p>
<dl> 
 
<dd># cibadmin --patch -x patch.xml</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
