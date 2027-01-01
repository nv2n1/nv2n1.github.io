---

title: "keyring(1)"
name: "keyring"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keyring/"
description: "keyring – Python-Keyring command-line utility"
---

<p>keyring – Python-Keyring command-line utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>keyring [OPTIONS] [get|set|del|diagnose] SERVICE USERNAME</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help message and exit.</dd> 
<dt><b>-p</b> KEYRING_PATH, <b>--keyring-path</b>=<i>KEYRING_PATH</i></dt> 
<dd>Specify path to the keyring backend to use.</dd> 
<dt><b>-b</b> KEYRING_BACKEND, <b>--keyring-backend</b>=<i>KEYRING_BACKEND</i></dt> 
<dd>Specify name of the keyring backend to use.</dd> 
<dt><b>--list-backends</b></dt> 
<dd>List the available keyring backends and exit.</dd> 
<dt><b>--disable</b></dt> 
<dd>Create a configuration file disabling keyring and exit.</dd> 
<dt><b>--mode</b> {password,creds}</dt> 
<dd>Specify mode for <b>get</b> operation. <b>password</b> requires a username and will return only the password. <b>creds</b> does not require a username and will return both the username and password separated by a newline. Default is <b>password</b>.</dd> 
<dt><b>--output</b> {plain,json}</dt> 
<dd>Specify output format for <b>get</b> operation. Default is <b>plain</b>.</dd> 
<dt><b>--print-completion</b> {bash,zsh,tcsh}</dt> 
<dd>Print shell completion script.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>keyring</b> provides a way to store, lookup and delete passwords in various backends supported by Python-Keyring.</p>
<p>Usage example:</p>

<pre>$ keyring set service username
Password for 'username' in 'service':
$ keyring get service username
password
</pre>
<p>How the <i>SERVICE</i> and <i>USERNAME</i> parameters are handled depends on the backend, with the default Secret Service backend they are stored as item lookup attributes.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-secret-tool/">secret-tool</a></b>(1)</p>
