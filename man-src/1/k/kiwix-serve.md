---
title: "kiwix-serve(1)"
name: "kiwix-serve"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kiwix-serve/"
description: "kiwix-serve – Kiwix HTTP Server"
---

<p>kiwix-serve – Kiwix HTTP Server</p>
 <h2>SYNOPSIS</h2>
<pre><code>kiwix-serve --library [OPTIONS] LIBRARY_FILE_PATH
kiwix-serve [OPTIONS] ZIM_FILE_PATH ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kiwix-serve</b> command is used to run a stand-alone HTTP server for serving ZIM contents over the network.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>LIBRARY_FILE_PATH</b></dt> 
<dd>Path of an XML library file listing ZIM files to serve. To be used only with the --library option. Multiple library files can be provided as a semicolon (;) separated list.  </dd> 
<dt><b>ZIM_FILE_PATH ...</b></dt> 
<dd>ZIM file path(s). Multiple arguments are allowed.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--library</b></dt> 
<dd>By default, kiwix-serve expects a list of ZIM files as command line arguments. Providing the --library option tells kiwix-serve that the command line argument is rather a library XML file.  </dd> 
<dt><b>-i ADDR, --address=ADDR</b></dt> 
<dd>Listen only on this IP address. By default, the server listens on all available IP addresses.  </dd> 
<dt><b>-p PORT, --port=PORT</b></dt> 
<dd>TCP port on which to listen for HTTP requests (default: 80).  </dd> 
<dt><b>-r ROOT, --urlRootLocation=ROOT</b></dt> 
<dd>URL prefix on which the content should be made available (default: empty).  </dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Detach the HTTP server daemon from the main process.  </dd> 
<dt><b>-a PID, --attachToProcess=PID</b></dt> 
<dd>Exit when the process with id PID stops running.  </dd> 
<dt><b>-M, --monitorLibrary</b></dt> 
<dd>Monitor the XML library file and reload it automatically when it changes. <p>Library reloading can be forced anytime by sending a SIGHUP signal to the “kiwix-serve” process (this works regardless of the presence of the “--monitorLibrary”/“-M” option).</p>  </dd> 
<dt><b>-m, --nolibrarybutton</b></dt> 
<dd>Disable the library home button in the ZIM viewer toolbar.  </dd> 
<dt><b>-n, --nosearchbar</b></dt> 
<dd>Disable the search box in the ZIM viewer toolbar.  </dd> 
<dt><b>-b, --blockexternal</b></dt> 
<dd>Prevent users from directly navigating to external resources via links in ZIM content.  </dd> 
<dt><b>-t N, --threads=N</b></dt> 
<dd>Number of threads to run in parallel (default: 4).  </dd> 
<dt><b>-s N, --searchLimit=N</b></dt> 
<dd>Maximum number of ZIM files in a fulltext multizim search (default: No limit).  </dd> 
<dt><b>-z, --nodatealiases</b></dt> 
<dd>Create URL aliases for each content by removing the date embedded in the file name. <p>The expected format of the date in the filename is “_YYYY-MM”. For example, a ZIM file named “wikipedia_en_all_2020-08.zim” will be accessible both as “wikipedia_en_all_2020-08” and “wikipedia_en_all”.</p>  </dd> 
<dt><b>-c PATH, --customIndex=PATH</b></dt> 
<dd>Override the welcome page with a custom HTML file.  </dd> 
<dt><b>-L N, --ipConnectionLimit=N</b></dt> 
<dd>Max number of (concurrent) connections per IP (default: infinite, recommended: &gt;= 6).  </dd> 
<dt><b>-k, --skipInvalid</b></dt> 
<dd>Startup even when ZIM files are invalid (those will be skipped)  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print debug log to STDOUT.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the software version.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Serve a single ZIM file:</p>

<pre><b>kiwix-serve myzim.zim</b></pre>
<p>Serve multiple ZIM files:</p>

<pre><b>kiwix-serve zim1.zim zim2.zim zim3.zim</b></pre>
<p>Serve ZIM files from a library:</p>

<pre><b>kiwix-serve --library library.xml</b></pre>
 <h2>DOCUMENTATION</h2>
<p>Online documentation: https://kiwix-tools.readthedocs.io/en/latest/kiwix-serve.html <br/> Source code: https://github.com/kiwix/kiwix-tools <br/> More info: https://wiki.kiwix.org/wiki/Kiwix-serve</p>
 <h2>AUTHORS</h2>
<p>Emmanuel Engelhart &lt;kelson@kiwix.org&gt; <br/> Vasudev Kamath &lt;kamathvasudev@gmail.com&gt;</p>
