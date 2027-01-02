---
title: "mdata-put(1)"
name: "mdata-put"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdata-put/"
description: "mdata-put – Set the value of a metadata key-value pair."
---

<p><b>mdata-put</b> -- Set the value of a metadata key-value pair.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/mdata-put keyname [ value ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdata-put</b> command allows the user (or a script) to modify the metadata for a guest instance running in a <i>SmartDataCenter (SDC)</i> cloud. Metadata values are generally set programmatically via <i>CloudAPI</i>, or during interactive provisioning via a Web Portal. The value of a key-value pair may be obtained by passing its name to the <b>mdata-get</b> command.</p>

<p>The key-value pair named <i>keyname</i> will be updated in the metadata store for this instance. If a <i>value</i> argument is provided on the command-line, then that value will be used. Otherwise, if <i>stdin</i> is not a tty, the value will be read from <i>stdin</i>.</p>

<p>If the metadata service is unavailable at the time of the request, this command will block waiting for it to become available. Non-transient failures, such as the non-existence of the requested <i>keyname</i>, will cause the program to exit with a non-zero status. Depending on the nature of the error, some diagnostic output may be printed to <b>stderr</b>.</p>
 <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>

<p><b>0</b></p>
<p>Successful completion.</p><p>The requested <i>keyname</i> was valid, and its value was updated.</p> 
<p><b>2</b></p>
<p>An error occurred.</p><p>An unexpected error condition occurred, which is believed to be a non-transient condition. Retrying the request is not expected to resolve the error condition; either a software bug or misconfiguration exists.</p> 
<p><b>3</b></p>
<p>A usage error occurred.</p><p>Malformed arguments were passed to the program. Check the usage instructions to ensure valid arguments are supplied.</p>  <h2>SEE ALSO</h2>
<p><b>mdata-delete</b>(1), <b>mdata-get</b>(1), <b>mdata-list</b>(1)</p>
