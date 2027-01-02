---
title: "integrit(1)"
name: "integrit"
section: "1"
letter: "i"
url: "/docs/linux/man/1-integrit/"
description: "integrit – file integrity verification system"
---

<p>integrit – file integrity verification system</p>
<p>This manpage is a brief reference and may be out of date. The definitive texinfo documentation should be viewable by running &quot;info integrit&quot;.</p>
 <h2>SYNOPSIS</h2>
<p>integrit -C conffile OPTIONS</p><p>integrit -V</p><p>integrit -h</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd> <p>Specify <i>conffile</i> as the configuration file for integrit.</p>  </dd> 
<dt><b>-V</b></dt> 
<dd> <p>Show integrit version information and exit.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd> <p>Show brief help.</p>  </dd> 
<dt><b>-x</b></dt> 
<dd> <p>Produce XML output.</p>  </dd> 
<dt><b>-u</b></dt> 
<dd> <p>Do update - create a new database that reflects the current state of the system.</p>  </dd> 
<dt><b>-c</b></dt> 
<dd> <p>Do check - compare the current state of the system to a database containing a snapshot of the system when it was in a known state.</p>  </dd> 
<dt><b>-N</b></dt> 
<dd> <p>Manually override specification of the current (&quot;New&quot;) database. Normally it is set in the configuration file.</p>  </dd> 
<dt><b>-O</b></dt> 
<dd> <p>Manually override specification of the known (&quot;Old&quot;) database. Normally it is set in the configuration file.</p>  </dd> 
<dt><b>-q</b></dt> 
<dd> <p>Lower integrit's level of verbosity.</p>  </dd> 
<dt><b>-v</b></dt> 
<dd> <p>Increase integrit's level of verbosity.</p>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>integrit</i> system detects intrusion by detecting when trusted files have been altered.</p>
<p>By creating an integrit database (update mode) that is a snapshot of a host system in a known state, the host's files can later be verified as unaltered by running integrit in check mode to compare current state to the recorded known state. integrit can do a check and an update simultaneously.</p>
 <h2>AUTHOR</h2>
<p>Ed L Cashin &lt;ecashin@users.sourceforge.net&gt;</p>
<p>See the integrit web site for up to date releases and information at</p>
<p> <br/> http://integrit.sourceforge.net/</p>
 <h2>SEE ALSO</h2>
<p><i>Integrit File Verification System Manual</i> (info), <a href="/docs/linux/man/2-lstat/">lstat</a>(2)</p>
