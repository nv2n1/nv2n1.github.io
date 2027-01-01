---
title: "pam_chatty(8)"
name: "pam_chatty"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_chatty/"
description: "pam_chatty – A PAM test module that generates PAM info and error messages."
---

<p>pam_chatty – A PAM test module that generates PAM info and error messages.</p> <h2>SYNOPSIS</h2>
<pre><code>pam_chatty.so [...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_chatty</b> module makes it easy to replicate the behaviour of PAM modules that generate a lot of output, in order to ensure that PAM clients react as expected.</p> <h2>IMPORTANT</h2>
<p>pam_chatty is a <b>test tool</b>. It should be considered completely insecure and never used outside test environments! As you’ll see when reading description of the options, many of them don’t make any sense in the real world and were added just to make tests possible.</p>
<p>The pam_chatty module generates a lot of PAM info and error output, when its authentication method is called, and then returns success.</p> <h2>OPTIONS</h2>
<p>•<b>num_lines=NUMBER</b> - the number of lines of messages to output, for each one of the enabled types of messages selected.</p>

<p>•<b>error</b> - whether to output error level messages.</p>

<p>•<b>info</b> - whether to output info level messages.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>Only the <b>auth</b> module type is supported.</p> <h2>EXAMPLE</h2> <pre>auth            required        pam_chatty.so num_lines=16 info error</pre>
