---
title: "f2fscrypt(8)"
name: "f2fscrypt"
section: "8"
letter: "f"
url: "/docs/linux/man/8-f2fscrypt/"
description: "f2fscrypt – f2fs filesystem encryption utility"
---

<p>f2fscrypt – f2fs filesystem encryption utility</p> <h2>SYNOPSIS</h2>
<pre><code>f2fscrypt add_key -S [ -k keyring ] [-v]
    [-q] [  path ... ]
  
  f2fscrypt new_session
  
  f2fscrypt get_policy path ...
  
  f2fscrypt set_policy policy path ...</code></pre><h2>DESCRIPTION</h2>
<p><b>f2fscrypt</b> performs encryption management for f2fs file systems.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>f2fscrypt add_key -S [<b> -k </b><i>keyring</i> ] [<b>-v</b>] [<b>-q</b>] [ <i> path</i> ... ]</b></dt> 
<dd>Prompts the user for a passphrase and inserts it into the specified keyring. If no keyring is specified, f2fscrypt will use the session keyring if it exists or the user session keyring if it does not.</dd>
<dd>If one or more directory paths are specified, f2fscrypt will try to set the policy of those directories to use the key just entered by the user.</dd></dl>
<dl> 
<dt><b>f2fscrypt get_policy <i>path</i> ...</b></dt> 
<dd>Print the policy for the directories specified on the command line.</dd> 
<dt><b>f2fscrypt new_session</b></dt> 
<dd>Give the invoking process (typically a shell) a new session keyring, discarding its old session keyring.</dd> 
<dt><b>f2fscrypt set_policy <i>policy path</i> ...</b></dt> 
<dd>Sets the policy for the directories specified on the command line. All directories must be empty to set the policy; if the directory already has a policy established, f2fscrypt will validate that the policy matches what was specified. A policy is an encryption key identifier consisting of 16 hexadecimal characters.</dd>
</dl> <h2>NOTES</h2>
<p>The target directory must be empty.</p> <h2>EXAMPLE</h2>
<pre>Formats a f2fs filesystem that supports encrypt.
# mkfs.f2fs -O encrypt /dev/sdxx
# mount /dev/sdxx /encrypted/
# mkdir /encrypted/dir
First create the key in the keyring use an simple salt
(or generate a random salt).
Then use it to set the policy for the directory to be encrypted.
# f2fscrypt add_key -S 0x1234
  Enter passphrase (echo disabled):
  Added key with descriptor [28e21cc0c4393da1]
# f2fscrypt set_policy 28e21cc0c4393da1 /encrypted/dir
  Key with descriptor [28e21cc0c4393da1] applied to /encrypted/dir.
# touch /encrypted/dir/test.txt
# ls -l /encrypted/dir/
  -rw-r--r--. 1 root root 0 Mar  5 21:41 test.txt
After each reboot, the same command can be used set the key for
decryption of the directory and its descendants.
# ls -l /encrypted/dir/
  -rw-r--r--. 1 root root 0 Mar  5 21:41 zbx7tsUEMLzh+AUVMkQcnB
# f2fscrypt get_policy /encrypted/dir/
  /encrypted/dir/: 28e21cc0c4393da1
# f2fscrypt add_key -S 0x1234
  Enter passphrase (echo disabled):
  Added key with descriptor [28e21cc0c4393da1]
# ls -l /encrypted/dir/
  -rw-r--r--. 1 root root 0 Mar  5 21:41 test.txt
Show process keyrings.
# keyctl show
  Session Keyring
    84022412 --alswrv      0     0  keyring: _ses
   204615789 --alswrv      0 65534   \_ keyring: _uid.0
   529474961 --alsw-v      0     0   \_ logon: f2fs:28e21cc0c4393da1
</pre> <h2>AUTHOR</h2>
<p>Written by Kinglong Mee &lt;kinglongmee@gmail.com&gt;, Migrated from e4crypt that Written by Michael Halcrow &lt;mhalcrow@google.com&gt;, Ildar Muslukhov &lt;muslukhovi@gmail.com&gt;, and Theodore Ts'o &lt;tytso@mit.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b>mkfs.f2fs</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
