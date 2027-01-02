---
title: "authtest(1)"
name: "authtest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-authtest/"
description: "authtest – Test the Courier Authentication Library"
---

<p>authtest – Test the Courier Authentication Library</p> <h2>SYNOPSIS</h2>
<pre><code>authtest {loginid} [password] [newpassword]</code></pre><h2>DESCRIPTION</h2>
<p><b>authtest</b> is a command-line diagnostic utility for the Courier Authentication Library. <b>authtest</b> requires at least one argument: <i>loginid</i>. <b>authtest</b> sends the authentication request to the Courier Authentication Library, then displays the results. Only root may use <b>authtest</b> utility, and the Courier Authentication Library daemon (<b>authdaemond</b>) must already be started.</p>
<p>If only one argument is provided, the authentication request displays the account information for <i>loginid</i>, if found.</p>
<p>If two arguments are provided, <i>password</i> must match <i>loginid</i>'s existing password.</p>
<p>If three arguments are provided, <i>loginid</i>'s password is changed to <i>newpassword</i>, but only if <i>password</i> matches the existing password.</p>
<p>These three basic authentication requests can be used to troubleshoot the authentication library's configuration.</p>
