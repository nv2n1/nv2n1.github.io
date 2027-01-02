---
title: "mdata-get(1)"
name: "mdata-get"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdata-get/"
description: "mdata-get – Fetch the value of a metadata key-value pair."
---

<p><b>mdata-get</b> -- Fetch the value of a metadata key-value pair.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/mdata-get keyname</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdata-get</b> command allows the user (or a script) to query the metadata for a guest instance running in a <i>SmartDataCenter (SDC)</i> cloud. Metadata values are generally set programmatically via <i>CloudAPI</i>, or during interactive provisioning via a Web Portal. They may also be set from within the instance with the <b>mdata-put</b> command.</p>

<p>The value of the requested <i>keyname</i> will be printed to <b>stdout</b>. If the metadata service is unavailable at the time of the request, this command will block waiting for it to become available. Non-transient failures, such as the non-existence of the requested <i>keyname</i>, will cause the program to exit with a non-zero status. Depending on the nature of the error, some diagnostic output may be printed to <b>stderr</b>.</p>
 <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>

<p><b>0</b></p>
<p>Successful completion.</p><p>The requested <i>keyname</i> was available, and its value was emitted to <b>stdout</b>.</p> 
<p><b>1</b></p>
<p>Metadata value not found.</p><p>The requested <i>keyname</i> was not found in the metadata.</p> 
<p><b>2</b></p>
<p>An error occurred.</p><p>An unexpected error condition occurred, which is believed to be a non-transient condition. Retrying the request is not expected to resolve the error condition; either a software bug or misconfiguration exists.</p> 
<p><b>3</b></p>
<p>A usage error occurred.</p><p>Malformed arguments were passed to the program. Check the usage instructions to ensure valid arguments are supplied.</p>  <h2>SEE ALSO</h2>
<p><b>mdata-delete</b>(1), <b>mdata-list</b>(1), <b>mdata-put</b>(1)</p>
