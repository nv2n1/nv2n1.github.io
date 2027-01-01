---

title: "ofxdump(1)"
name: "ofxdump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofxdump/"
description: "libofx – Dump content of OFX files as human-readable text"
---

<p>libofx – Dump content of OFX files as human-readable text</p> <h2>SYNOPSIS</h2>
<pre><code>ofxdump [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>ofxdump prints to stdout, in human readable form, everything the library understands about a particular file or response, and sends errors to stderr. To know exactly what the library understands about of a particular ofx response file, just call ofxdump on that file.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-f</b>, <b>--import-format</b>=<i>STRING</i></dt> 
<dd>Force the file format of the file(s) specified (default=`AUTODETECT')</dd> 
<dt><b>--list-import-formats</b></dt> 
<dd>List available import file formats 'import-format' command</dd> 
<dt><b>--msg_parser</b></dt> 
<dd>Output file parsing messages (default=off)</dd> 
<dt><b>--msg_debug</b></dt> 
<dd>Output messages meant for debugging (default=off)</dd> 
<dt><b>--msg_warning</b></dt> 
<dd>Output warning messages about abnormal conditions and unknown constructs (default=on)</dd> 
<dt><b>--msg_error</b></dt> 
<dd>Output error messages (default=on)</dd> 
<dt><b>--msg_info</b></dt> 
<dd>Output informational messages about the progress of the library (default=on)</dd> 
<dt><b>--msg_status</b></dt> 
<dd>Output status messages (default=on)</dd>
</dl>
