---
title: "mdata-list(1)"
name: "mdata-list"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdata-list/"
description: "mdata-list – Fetch the list of available metadata key-value pairs."
---

<p><b>mdata-list</b> -- Fetch the list of available metadata key-value pairs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/mdata-list</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdata-list</b> command allows the user (or a script) to query the metadata for a guest instance running in a <i>SmartDataCenter (SDC)</i> cloud. Metadata values are generally set programmatically via <i>CloudAPI</i>, or during interactive provisioning via a Web Portal. They may also be set from within the instance with the <b>mdata-put</b> command. The value of a key-value pair may be obtained by passing its name to the <b>mdata-get</b> command.</p>

<p>The list of all customer-provided metadata key-value pairs will be printed to <b>stdout</b>. If the metadata service is unavailable at the time of the request, this command will block waiting for it to become available. Non-transient failures will cause the program to exit with a non-zero status. Depending on the nature of the error, some diagnostic output may be printed to <b>stderr</b>.</p>
 <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>

<p><b>0</b></p>
<p>Successful completion.</p><p>The list of key-value pairs was emitted to <b>stdout</b>.</p> 
<p><b>2</b></p>
<p>An error occurred.</p><p>An unexpected error condition occurred, which is believed to be a non-transient condition. Retrying the request is not expected to resolve the error condition; either a software bug or misconfiguration exists.</p> 
<p><b>3</b></p>
<p>A usage error occurred.</p><p>Malformed arguments were passed to the program. Check the usage instructions to ensure valid arguments are supplied.</p>  <h2>SEE ALSO</h2>
<p><b>mdata-delete</b>(1), <b>mdata-get</b>(1), <b>mdata-put</b>(1)</p>
