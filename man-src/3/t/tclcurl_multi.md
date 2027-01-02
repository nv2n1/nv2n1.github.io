---
title: "tclcurl_multi(3)"
name: "tclcurl_multi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclcurl_multi/"
description: "TclCurl – Perform multiple simultaneous URL transfers with the TclCurl multi interface."
---

<p>TclCurl – Perform multiple simultaneous URL transfers with the TclCurl multi interface.</p> <h2>SYNOPSIS</h2>
<pre><code>curl::multiinit
curl::multistrerror errorCode
multiHandle addhandle
multiHandle removehandle
multiHandle configure
multiHandle perform
multiHandle active
multiHandle getinfo
multiHandle cleanup
multiHandle auto ?-command command?</code></pre><h2>DESCRIPTION</h2>
<p>TclCurl’s multi interface provides capabilities that are distinct from those of the easy interface. In particular, it is designed to:</p>
<ul> <li>Provide a “pull” interface, in which the application decides when and how data transfers are driven.  </li> <li>Support multiple simultaneous transfers within the same thread.  </li> <li>Allow Tk applications to remain responsive while transfers are in progress.</li>
</ul> <h2>BLOCKING</h2>
<p>Some operations still use blocking code even when the multi interface is used. You should be aware of the following current limitations:</p>
<ul> <li>Name resolution on non-Windows systems unless c-ares is used.  </li> <li>GnuTLS SSL connections.  </li> <li>Active FTP connections.  </li> <li>HTTP proxy CONNECT operations.  </li> <li>SOCKS proxy handshakes.  </li> <li>file:// transfers.  </li> <li>TELNET transfers.</li>
</ul> <h2>curl::multiinit</h2>
<p>This procedure must be called first. It returns a multiHandle, which you use to invoke the TclCurl multi-interface procedures. Each call to multiinit MUST have a corresponding call to cleanup when the operation is complete.</p>
<p><b>RETURN VALUE</b></p>
<p>The multiHandle to use.</p> <h2>multiHandle addhandle ?easyHandle?</h2>
<p>Each individual transfer is represented by an easy handle. You must create the easy handle, configure it with the appropriate options, and then add it to the multi stack with the addhandle command.</p>
<p>If the easy handle is not configured to use a shared or global DNS cache, it will use the DNS cache shared by all easy handles associated with the same multi handle.</p>
<p>After an easy handle has been added to a multi stack, you must not call perform on that easy handle directly.</p>
<p>multiHandle is the value returned by the curl::multiinit call.</p>
<p><b>RETURN VALUE</b></p>
<p>Possible return values are:</p>
<dl> 
<dt>-1</dt> 
<dd>The handle was added to the multi stack. Call perform soon.</dd> 
<dt>0</dt> 
<dd>The handle was added successfully.</dd> 
<dt>1</dt> 
<dd>Invalid multi handle.</dd> 
<dt>2</dt> 
<dd>Invalid easy handle. This may mean that it is not an easy handle, or that it is already in use by this or by another multi handle.</dd> 
<dt>3</dt> 
<dd>Out of memory.</dd> 
<dt>4</dt> 
<dd>You found a bug in TclCurl.</dd>
</dl> <h2>multiHandle removehandle ?easyHandle?</h2>
<p>When a transfer is complete, or when you want to stop a transfer before it is complete, you can use the removehandle command. Once removed from the multi handle, the easy handle can again be used with other easy-interface operations.</p>
<p>Note that when a transfer completes, the easy handle remains associated with the multi stack. You must remove it explicitly before cleaning it up or reconfiguring it and adding it again to the multi handle for another transfer.</p>
<p><b>RETURN VALUE</b></p>
<p>Possible return values are:</p>
<dl> 
<dt>0</dt> 
<dd>The handle was removed successfully.</dd> 
<dt>1</dt> 
<dd>Invalid multi handle.</dd> 
<dt>2</dt> 
<dd>Invalid easy handle.</dd> 
<dt>3</dt> 
<dd>Out of memory.</dd> 
<dt>4</dt> 
<dd>You found a bug in TclCurl.</dd>
</dl> <h2>multiHandle configure</h2>
<p>So far the only options are:</p>
<dl> 
<dt><b>-pipelining</b></dt> 
<dd>Pass 1 to enable this option or 0 to disable it. When enabled, TclCurl will attempt to use HTTP pipelining where possible for transfers associated with this multi handle.</dd>
<dd>In practice, if you add a second request that can reuse an existing connection, that request may be sent on the same connection instead of being executed in parallel on a separate one.</dd></dl>
<dl> 
<dt><b>-maxconnects</b></dt> 
<dd>Pass a number which will be used as the maximum amount of simultaneously open connections that TclCurl may cache. The default is 10. TclCurl may enlarge the cache so that it can hold up to four times the number of easy handles added to the multi handle.</dd>
<dd>By setting this option, you can prevent the cache size from growing beyond the limit set by you. When the cache is full, curl closes the oldest one in the cache to prevent the number of open connections from increasing.</dd> 
 
<dd>This option applies only to multi handles. When using the easy interface, use the easy handle’s own maxconnects option instead.</dd></dl> <h2>multiHandle perform</h2>
<p>Adding easy handles to the multi stack does not start any transfer. One of the main purposes of the multi interface is to let the application drive the transfers explicitly. You do this by invoking perform.</p>
<p>When perform is called, TclCurl advances the transfers for the easy handles in the multi stack that are currently ready for I/O. As data is sent or received, TclCurl may invoke the callbacks configured on the individual easy handles, such as read, write, progress, header, or debug callbacks, according to the state of each transfer. Depending on the state of the transfers, this may involve all handles, some of them, or none.</p>
<p>If, after a call to perform, the number of running handles has changed from the previous call, or is lower than the number of easy handles added to the multi handle, one or more transfers are no longer running. In that case, you can call getinfo to obtain information about each completed transfer. If an added handle fails very quickly, it may never be counted as running.</p>
<p><b>RETURN VALUE</b></p>
<p>If everything goes well, this command returns the number of running handles, or 0 if all transfers are complete. In case of error, it returns the error code.</p>
<p>This command reports only errors related to the multi stack as a whole. Individual transfers may still have failed even when perform itself returns successfully.</p> <h2>multiHandle active</h2>
<p>Use the active command to determine whether any of the easy handles are currently ready to transfer data before invoking perform. It returns the number of transfers that are currently active.</p>
<p><b>RETURN VALUE</b></p>
<p>The number of active transfers, or -1 in case of error.</p> <h2>multiHandle getinfo</h2>
<p>This procedure returns a small amount of information about transfers in the multi stack. For more detailed information, use the getinfo command on the individual easy handles.</p>
<p><b>RETURN VALUE</b></p>
<p>A list with the following elements:</p>
<ul> <li>the easyHandle to which the information applies  </li> <li>the state of the transfer, 1 if it is complete  </li> <li>the transfer exit code, 0 if no error occurred  </li> <li>the number of messages still in the info queue</li>
</ul>
<p>If there are no messages in the queue, this command returns {&quot;&quot; 0 0 0}.</p> <h2>multiHandle cleanup</h2>
<p>This procedure must be the last one called for a multi stack. It is the counterpart of curl::multiinit and must be called with the same multiHandle that curl::multiinit returned.</p> <h2>multiHandle auto ?-command command?</h2>
<p>With this command, Tcl’s event loop takes care of periodically invoking perform for you. Before using it, you must already have added at least one easy handle to the multi handle.</p>
<p>The -command option lets you specify a command to invoke after all easy handles have finished their transfers. In practice, you should use this command to perform the necessary cleanup of the handles. Otherwise, the transferred files may not be complete.</p>
<p>This support is still experimental and may change without warning.</p>
<p>You can find a couple of examples at tests/multi.</p> <h2>curl::multistrerror errorCode</h2>
<p>This procedure returns a string describing the error code passed in the argument.</p> <h2>SEE ALSO</h2>
<p>TclCurl, curl</p>
