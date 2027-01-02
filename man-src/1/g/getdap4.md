---
title: "getdap4(1)"
name: "getdap4"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getdap4/"
description: "4mGETDAP424m(1) User Manuals 4mGETDAP424m(1)"
---

<p>4mGETDAP424m(1) User Manuals 4mGETDAP424m(1)</p><p>1mNAME0m <br/> getdap4 - test driver for the libdap library DAP4 protocol</p>
<p>1mSYNOPSIS0m <br/> 1mgetdap4 [dD vVikmzst] [-c 4m22mexpr24m 1m] [-m 4m22mnum24m 1m] 4m22murl24m 1m...0m</p>
<p> <br/> 1mgetdap4 [-VvksM] 4m22mfile24m 1m...0m</p>
<p>1mDESCRIPTION0m <br/> 1mgetdap4 22mA command line interface for DAP4, the follow-on to DAP2. While <br/> getdap can be used to access DAP2 response objects and process those re- <br/> sponses with the libdap client-side software, getdap4 fills the same role <br/> for DAP4.</p>
<p> <br/> In the first form of the command, dereference the URL and perform the re- <br/> quested operations. This includes routing the returned information through <br/> the DAP processing library (parsing the returned objects, et c.). If nei- <br/> ther of d or D are used with a URL, then the DAP library routines are NOT <br/> used and the URLs contents are dumped to standard output.</p>
<p> <br/> In the second form of the command, assume the files are DAP4 Data objects <br/> (stored in files or read from pipes) and process them as if -D were given. <br/> In this case the information must contain valid MIME header in order to be <br/> processed or -M should be used.</p>
<p>1mOPTIONS0m <br/> -i For each URL, get the server version.</p>
<p> <br/> -d For each URL, get the the DAP4 DMR response.</p>
<p> <br/> -D For each URL, get the the DAP4 Data response.</p>
<p> <br/> -v Verbose output.</p>
<p> <br/> -V Version of this client; see 'i' for server version.</p>
<p> <br/> -c expr4mexpr24m is a constraint expression. Used with -D/X. You can use a `?' <br/> for the CE also.</p>
<p> <br/> -k Keep temporary files created by libdap.</p>
<p> <br/> -m num Request the same URL 4mnum24m times</p>
<p> <br/> -z Ask the server to compress data.</p>
<p> <br/> -s Print Sequences using numbered rows.</p>
<p> <br/> -M Assume data read from a file has no MIME headers (the default is to <br/> assume the headers are present).</p>
<p>1mFILES0m <br/> 4m~/.dodsrc0m <br/> The 4m.dodsrc24m file contains various parameters that affect the runtime <br/> behavior for DAP clients. See 1mdodsrc22m(5) for further details.</p>
<p>1mENVIRONMENT0m <br/> DODS_CONF <br/> Specifies an alternate file or directory for the 4m.dodsrc24m file.</p>
<p>1mDIAGNOSTICS0m <br/> Various self-explanatory messages may be issued on stderr.</p>

<p>1mBUGS0m <br/> The command name should have been chosen more carefully to reflect its pur- <br/> pose.</p>
<p> <br/> The dodsrc man page needs to be written.</p>
<p>1mAUTHOR0m <br/> James Gallagher &lt;jgallagher at opendap.org&gt;</p>
<p>1mSEE ALSO0m <br/> 1mdodsrc22m(5)</p>
<p>Linux October 2013 4mGETDAP424m(1)</p>
