---
title: "zxcvbn-password-strength(1)"
name: "zxcvbn-password-strength"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zxcvbn-password-strength/"
description: "zxcvbn-password-strength – evaluate password strength"
---

<p>zxcvbn-password-strength – evaluate password strength</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>SYNOPSIS</h2>
<pre><code>  zxcvbn-password-strength [options] [password...]</code></pre><p>Options:</p><dl> 
<dt>&quot;--input &lt;field&gt;=&lt;value&gt;&quot;</dt> 
 
<dt>&quot;-i &lt;field&gt;=&lt;value&gt;&quot;</dt> 
<dd>provides names and values that should be considered &quot;obvious guesses&quot;, e.g. account name, user's real name, company name</dd> 
<dt>&quot;--json&quot;</dt> 
 
<dt>&quot;-j&quot;</dt> 
<dd>output a stream of JSON objects with full details for each password; without this option, only the password and its score will be printed</dd> 
<dt>&quot;--from &lt;file&gt;&quot;</dt> 
 
<dt>&quot;-f &lt;file&gt;&quot;</dt> 
<dd>opens the given &quot;file&quot; and treats each line as a password to evaluate; can be given more than once</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>prints this help message and exits</dd> 
<dt>&quot;--version&quot;</dt> 
<dd>prints the script version and exits</dd>
</dl><h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
