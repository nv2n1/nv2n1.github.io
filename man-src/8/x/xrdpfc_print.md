---
title: "xrdpfc_print(8)"
name: "xrdpfc_print"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdpfc_print/"
description: "xrdpfc_print – print content of XRootd ProxyFileCache meta data"
---

<p>xrdpfc_print – print content of XRootd ProxyFileCache meta data</p> <h2>SYNOPSIS</h2>
<pre><code>xrdpfc_print [options] path ...
options: [-config file] [-unit B|kB|MB] [-json] [-indent chars] [-verbose] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xrdpfc_print</b> prints status of downloaded file blocks and access statistics of cached files.</p> <h2>OPTIONS</h2>
<p><b>-c</b> | <b>-config &lt;file-name&gt;</b></p>
<p>Xrootd configuration file. Used to load non-default file system (directive ofs.osslib) and prefix for the location of cached files (directive oss.localroot).</p><p><b>-v</b> | <b>-verbose</b></p><p>Prints state bit for each file block.</p><p><b>-u</b> | <b>-unit &lt;B|kB|MB&gt;</b></p><p>Specify unit for file-size and access byte-counts; buffer/block size is printed at most as kB. Downward rounding occurs for kB and MB. kB is the default.
<br/>
This option does NOT apply to JSON output format, there the unit is always B.</p><p><b>-j</b> | <b>-json</b></p><p>Prints output in JSON format.</p><p><b>-i</b> | <b>-indent &lt;int&gt;</b></p><p>Specify alignment for JSON format. Default is -1: single line without any white-space.</p><p><b>-h</b> | <b>-help</b></p><p>Displays usage information.</p> 
 <h2>OPERANDS</h2>
<p>path</p>
<p>Path to a cinfo file or directory for which the information is to be printed. Path can be relative or absolute. If the path begins with root:/ the path is assumed to be a LFN and gets translated via the standard OSS rules (in the least, it gets prefixed by the oss.localroot). In this case -config option is mandatory.</p>  <h2>NOTES</h2>
<p>Documentation for all components associated with <b>xrdpfc_print</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>xrootd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>xrdpfc_print</b> command is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
