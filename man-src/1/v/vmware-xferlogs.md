---
title: "vmware-xferlogs(1)"
name: "vmware-xferlogs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmware-xferlogs/"
description: "vmware-xferlogs – dump vm-support output to vmx logfile"
---

<p>vmware-xferlogs – dump vm-support output to vmx logfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>vmware-xferlogs OPTIONS FILE</code></pre><h2>DESCRIPTION</h2>
<p>vmware-xferlogs is a simple console application and can be run as any user. It is based on rpctool to dump the vm-support output to the vmx log file base64 encoded. It can dump any file supplied on the commandline to the vmx log. It also does the decoding part of it. It can read the vmware.log file decode and write the encoded files in the directory it was invoked.</p>
<p>Example of a transfer found in the vmx log file:</p>
<p>	Aug 24 18:48:09: vcpu-0| Guest: &gt;Logfile Begins : /root/install.log: ver - 1 	Aug 24 18:48:09: vcpu-0| Guest: &gt;SW5zdGFsbGluZyA0NDEgcGFja2FnZXMKCkluc3RhbGxpbmcgZ2xpYmMtY29tbW9uLTIuMi41LTM0 Aug 24 18:48:09: vcpu-0| Guest: &gt;LgpJbnN0YWxsaW5nIGh3ZGF0YS0wLjE0LTEuCkluc3RhbGxpbmcgaW5kZXhodG1sLTcuMy0zLgpJ Aug 24 18:48:09: vcpu-0| Guest: &gt;bnN0YWxsaW5nIG1haWxjYXAtMi4xLjktMi4KSW5zdGFsbGluZyBtYW4tcGFnZXMtMS40OC0yLgpJ .... 	.... 	Aug 24 18:48:10: vcpu-0| Guest: &gt;Mi4K 	Aug 24 18:48:10: vcpu-0| Guest: &gt;Logfile Ends</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>enc</dt> 
 
<dt>dec</dt> 

</dl> <h2>SEE ALSO</h2>
<p><i>vmware-checkvm</i>(1) <br/> <i>vmware-toolbox-cmd</i>(1) <br/> <i>libguestlib</i>(3) <br/> <i>libvmtools</i>(3) <br/> <i>vmware-user-suid-wrapper</i>(1)</p>
 <h2>HOMEPAGE</h2>
<p>More information about vmware-xferlogs and the Open VM Tools can be found at &lt;<i>http://open-vm-tools.sourceforge.net/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>Open VM Tools were written by VMware, Inc. &lt;<i>http://www.vmware.com/</i>&gt;.</p>
<p>This manual page was put together from homepage materials by Daniel Baumann &lt;<i>mail@daniel-baumann.ch</i>&gt;, for the Debian project (but may be used by others).</p>
