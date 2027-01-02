---
title: "NoAuth(5)"
name: "noauth"
section: "5"
letter: "n"
url: "/docs/linux/man/5-noauth/"
description: "NoAuth – Disables authorization checking"
---

<p>NoAuth – Disables authorization checking</p> <h2>DESCRIPTION</h2>
<p>The <i>NoAuth</i> file, if present in a server machine's <i>/var/lib/openafs/local</i> directory, indicates to the AFS server processes running on the machine that it is not necessary to perform authorization checking. They perform any action for any user who logs into the machine's local file system or issues a remote command that affects the machine's AFS server functioning, such as commands from the AFS command suites. Because failure to check authorization exposes the machine's AFS server functionality to attack, there are normally only two circumstances in which the file is present:</p>
<ul> <li>During installation of the machine, as instructed in the <i>OpenAFS Quick</i> <i>Start Guide</i>.</li> <li>During correction of a server encryption key emergency, as discussed in the <i>OpenAFS Administration Guide</i>.</li>
</ul>
<p>In all other circumstances, the absence of the file means that the AFS server processes perform authorization checking, verifying that the issuer of a command has the required privilege.</p>
<p>Create the file in one of the following ways:</p>
<ul> <li>By issuing the bosserver initialization command with the <b>-noauth</b> flag, if the Basic OverSeer (BOS) Server is not already running.</li> <li>By issuing the <b>bos setauth</b> command with off as the value for the <b>-authrequired</b> argument, if the BOS Server is already running.</li>
</ul>
<p>To remove the file, issue the <b>bos setauth</b> command with &quot;on&quot; as the value for the <b>-authrequired</b> argument.</p>
<p>The file's contents, if any, are ignored; an empty (zero-length) file is effective.</p> <h2>SEE ALSO</h2>
<p><b>bos_setauth</b>(8), <b>bosserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
