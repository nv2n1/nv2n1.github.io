---
title: "getdap(1)"
name: "getdap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getdap/"
description: "4mGETDAP24m(1) User Manuals 4mGETDAP24m(1)"
---

<p>4mGETDAP24m(1) User Manuals 4mGETDAP24m(1)</p><p>1mNAME0m <br/> getdap - test driver for the libdap library</p>
<p>1mSYNOPSIS0m <br/> 1mgetdap [-idaDxXBvVkzsM] [-c 4m22mexpr24m 1m] [-m 4m22mnum24m 1m] [-p 4m22mx.y24m 1m] 4m22murl24m 1m...0m</p>
<p> <br/> 1mgetdap [-VvksM] 4m22mfile24m 1m...0m</p>
<p>1mDESCRIPTION0m <br/> 1mgetdap 22mIn the first form of the command, dereference the URL and perform <br/> the requested operations. This includes routing the returned information <br/> through the DAP processing library (parsing the returned objects, et c.). <br/> If none of a, d, or D are used with a URL, then the DAP library routines <br/> are NOT used and the URLs contents are dumped to standard output.</p>
<p> <br/> In the second form of the command, assume the files are DataDDS objects <br/> (stored in files or read from pipes) and process them as if -D were given. <br/> In this case the information *must* contain valid MIME header in order to <br/> be processed.</p>
<p>1mOPTIONS0m <br/> -i For each URL, get the server version.</p>
<p> <br/> -d For each URL, get the the DDS.</p>
<p> <br/> -a For each URL, get the the DAS.</p>
<p> <br/> -D For each URL, get the the DataDDS.</p>
<p> <br/> -x For each URL, get the DDX object. Does not get data.</p>
<p> <br/> -X Request a DataDDX from the server (the DAP4 data response).</p>
<p> <br/> -B Build a DDX in getdap using the DDS and DAS.</p>
<p> <br/> -v Verbose output.</p>
<p> <br/> -V Version of this client; see 'i' for server version.</p>
<p> <br/> -c expr4mexpr24m is a constraint expression. Used with -D/X. You can use a `?' <br/> for the CE also.</p>
<p> <br/> -k Keep temporary files created by libdap.</p>
<p> <br/> -m num Request the same URL 4mnum24m times</p>
<p> <br/> -z Ask the server to compress data.</p>
<p> <br/> -s Print Sequences using numbered rows.</p>
<p> <br/> -M Assume data read from a file has no MIME headers (the default is to <br/> assume the headers are present).</p>
<p> <br/> -p x.y Set DAP protocol to 4mx.y0m</p>
<p>1mFILES0m <br/> 4m~/.dodsrc0m <br/> The 4m.dodsrc24m file contains various parameters that affect the runtime <br/> behavior for DAP clients. See 1mdodsrc22m(5) for further details.</p>
<p>1mENVIRONMENT0m <br/> DODS_CONF <br/> Specifies an alternate file or directory for the 4m.dodsrc24m file.</p>
<p>1mDIAGNOSTICS0m <br/> Various self-explanitory messages may be issued on stderr.</p>

<p>1mBUGS0m <br/> The command name should have been chosen more carefully to reflect its pur- <br/> pose.</p>
<p> <br/> The dodsrc man page needs to be written.</p>
<p>1mAUTHOR0m <br/> James Gallagher &lt;jgallagher at opendap.org&gt;</p>
<p>1mSEE ALSO0m <br/> 1mdodsrc22m(5)</p>
<p>Linux December 2011 4mGETDAP24m(1)</p>
