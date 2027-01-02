---
title: "pipe2tmpfile(1)"
name: "pipe2tmpfile"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pipe2tmpfile/"
description: "pipe2tmpfile – simple tool that allows commands that expect files to work with data coming through a pipe"
---

<p>pipe2tmpfile – simple tool that allows commands that expect files to work with data coming through a pipe</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>echo input | pipe2tmpfile &lt;command&gt; @@keyfile@@ [additional args...]
    </pre> </dd>
</dl><p>The command will run with a temporary file containing the piped content, where @@keyfile@@ is replaced with the temporary file path.</p><h2>DESCRIPTION</h2>
<p>pipe2tmpfile is a utility that bridges the gap between commands that output data to stdout and commands that require file input. It reads data from standard input, writes it to a secure temporary file, and then executes a specified command with the temporary file path substituted for the @@keyfile@@ token.</p>
<p>This tool is particularly useful when working with sensitive data like cryptographic keys or passwords that should not be written to permanent storage. The temporary file is automatically deleted after the command finishes running, ensuring no sensitive data remains on disk.</p> <h2>EXAMPLE</h2>
<p>Sign a file using a minisign key stored in SPHINX:</p>
<dl> 
 
<dd> <pre>getpwd <b>|</b> sphinx get minisig://user1 minisign-test-key <b>|</b> pipe2tmpfile minisign -S -s @@keyfile@@ -m filetosign
    </pre> </dd>
</dl>
<p>This command:</p>
<dl> 
<dt>1.</dt> 
<dd>Prompts for your master password via getpwd</dd> 
<dt>2.</dt> 
<dd>Retrieves the minisign private key from SPHINX</dd> 
<dt>3.</dt> 
<dd>Writes the key to a secure temporary file</dd> 
<dt>4.</dt> 
<dd>Runs minisign to sign filetosign using the temporary key file</dd> 
<dt>5.</dt> 
<dd>Automatically deletes the temporary key file</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>Since the output of SPHINX is generally sensitive, it is advised not to write it to permanent storage. Thus, pipe2tmpfile tries to store it in a temporary file storage. By default, this is stored under /run/user/$(id -u). However, users can provide an alternative path to store these files by setting the environment variable keyroot.</p>
<p>The temporary files are deleted after the execution of the command.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1)</p>
