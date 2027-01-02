---
title: "tclcurl_share(3)"
name: "tclcurl_share"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclcurl_share/"
description: "TclCurl – Share selected data between multiple easy handles."
---

<p>TclCurl – Share selected data between multiple easy handles.</p> <h2>SYNOPSIS</h2>
<pre><code>curl::shareinit
curl::sharestrerror errorCode
shareHandle share ?data?
shareHandle unshare ?data?
shareHandle cleanup</code></pre><h2>DESCRIPTION</h2>
<p>The share API allows two or more easy handles to share selected kinds of data. At present, TclCurl supports sharing cookie data and DNS cache data.</p> <h2>curl::shareinit</h2>
<p>This procedure must be called first. It returns a shareHandle, which you use to share data between easy handles through the -share option of the configure command. Each call to shareinit MUST have a corresponding call to cleanup when the operation is complete.</p>
<p><b>RETURN VALUE</b></p>
<p>The shareHandle to use.</p> <h2>shareHandle share ?data?</h2>
<p>This parameter specifies the kind of data to be shared. It may be set to one of the values described below:</p>
<dl> 
<dt>cookies</dt> 
<dd>Cookie data is shared between the easy handles associated with this shared object.</dd> 
<dt>dns</dt> 
<dd>Cached DNS entries are shared between the easy handles associated with this shared object.</dd>
<dd>Note that when you use the multi interface, all easy handles added to the same multi handle share DNS cache by default, without requiring this setting.</dd></dl> <h2>shareHandle unshare ?data?</h2>
<p>This command does the opposite of share. The specified data type will no longer be shared. Valid values are the same as for share.</p> <h2>shareHandle cleanup</h2>
<p>Deletes a shared object. After this command has been called, the share handle can no longer be used.</p> <h2>curl::sharestrerror errorCode</h2>
<p>This procedure returns a string describing the error code passed in the argument.</p> <h2>SEE ALSO</h2>
<p>curl, TclCurl</p>
