---
title: "NET_RefAddress(3)"
name: "net_refaddress"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_refaddress/"
description: "NET_RefAddress – Add a reference to an NET_Address."
---

<p>NET_RefAddress – Add a reference to an <b>NET_Address</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Address* NET_RefAddress(NET_Address *address);</code></pre><h2>DESCRIPTION</h2>
<p>Since several pieces of the library might share a single <b>NET_Address</b>, including a background thread that's working on resolving, these objects are referenced counted. This allows everything that's using it to declare they still want it, and drop their reference to the address when they are done with it. The object's resources are freed when the last reference is dropped.</p>
<p>This function adds a reference to an <b>NET_Address</b>, increasing its reference count by one.</p>
<p>The documentation will tell you when the app has to explicitly unref an address. For example, <b>NET_ResolveHostname</b>() creates addresses that are already referenced, so the caller needs to unref it when done.</p>
<p>Generally you only have to explicit ref an address when you have different parts of your own app that will be sharing an address. In normal usage, you only have to unref things you've created once (like you might free() something), but you are free to add extra refs if it makes sense.</p>
<p>This returns the same address passed as a parameter, which makes it easy to ref and assign in one step:</p>

<dl> 
 
<dd> <pre>myAddr = NET_RefAddress(yourAddr);
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> to add a reference to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the same address that was passed as a parameter.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
