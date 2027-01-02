---
title: "kitten-transfer(1)"
name: "kitten-transfer"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-transfer/"
description: "kitten-transfer – Transfer files easily over the TTY device"
---

<p>kitten-transfer - Transfer files easily over the TTY device</p> <h2>Overview</h2>
<p>Added in version 0.30.0.</p>

<p>Transfer files to and from remote computers over the <b>TTY</b> device itself. This means that file transfer works over nested SSH sessions, serial links, etc. Anywhere you have a terminal device, you can transfer files.</p>
<p>This kitten supports transferring entire directory trees, preserving soft and hard links, file permissions, times, etc. It even supports the rsync &lt;https://en.wikipedia.org/wiki/Rsync&gt; protocol to transfer only changes to large files.</p>
<p><b>See also:</b></p> <p>See the Remote files kitten</p><h2>Basic usage</h2>
<p>Simply ssh into a remote computer using the ssh kitten and run the this kitten (which the ssh kitten makes available for you on the remote computer automatically). Some illustrative examples are below. To copy a file from a remote computer:</p> 
<pre>&lt;local computer&gt;  $ kitten ssh my-remote-computer
&lt;remote computer&gt; $ kitten transfer some-file /path/on/local/computer
</pre>
<p>This, will copy <b>some-file</b> from the computer into which you have SSHed to your local computer at <b>/path/on/local/computer</b>. kitty will ask you for confirmation before allowing the transfer, so that the file transfer protocol cannot be abused to read/write files on your computer.</p>
<p>To copy a file from your local computer to the remote computer:</p> 
<pre>&lt;local computer&gt;  $ kitten ssh my-remote-computer
&lt;remote computer&gt; $ kitten transfer --direction=upload /path/on/local/computer remote-file
</pre>
<p>For more detailed usage examples, see the command line interface section below.</p>
<p><b>Note:</b></p> <p>If you dont want to use the ssh kitten, you can install the kitten binary on the remote machine yourself, it is a standalone, statically compiled binary available from the kitty releases page &lt;https://github.com/kovidgoyal/kitty/releases&gt;. Or you can write your own script/program to use the underlying file transfer protocol.</p><h2>Avoiding the confirmation prompt</h2>
<p>Normally, when you start a file transfer kitty will prompt you for confirmation. This is to ensure that hostile programs running on a remote machine cannot read/write files on your computer without your permission. If the remote machine is trusted, then you can disable the confirmation prompt by:</p> <dl> 
<dt>1.</dt> 
<dd>Setting the <b>file_transfer_confirmation_bypass</b> option to some password.</dd> 
<dt>2.</dt> 
<dd>When invoking the kitten use the <b>--permissions-bypass</b> to supply the password you set in step one.</dd>
</dl><p><b>Warning:</b></p> <p>Using a password to bypass confirmation means any software running on the remote machine could potentially learn that password and use it to gain full access to your computer.</p><h2>Delta transfers</h2>
<p>This kitten has the ability to use the rsync &lt;https://en.wikipedia.org/wiki/Rsync&gt; protocol to only transfer the differences between files. To turn it on use the <b>--transmit-deltas</b> option. Note that this will actually be slower when transferring small files or on a very fast network, because of round trip overhead, so use with care.</p> <h2>Source code for transfer</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/transfer&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten transfer [options] source_files_or_directories destination_path
</pre>
<p>Transfer files over the TTY device. Can be used to send files between any two computers provided there is a TTY connection between them, such as over SSH. Supports copying files, directories (recursively), symlinks and hardlinks. Can even use an rsync like protocol to copy only changes between files. When copying multiple files, use the --confirm-paths option to see what exactly will be copied. The easiest way to use this kitten is to first ssh into the remote computer with the ssh kitten:</p> 
<pre>$ kitten ssh my-remote-computer
</pre>
<p>Then, on the remote computer run the transfer kitten to do your copying. To copy a file from the remote computer to the local computer, run:</p> 
<pre>$ kitten transfer remote-file /path/to/local-file
</pre>
<p>This will copy <b>remote-file</b> from the remote computer to <b>/path/to/local-file</b> on the local computer.</p>
<p>Similarly, to copy a file from the local computer to the remote one, run:</p> 
<pre>$ kitten transfer --direction=upload /path/to/local-file remote-file
</pre>
<p>This will copy <b>/path/to/local-file</b> from the local computer to <b>remote-file</b> on the remote computer.</p>
<p>Multiple files can be copied:</p> 
<pre>$ kitten transfer file1 file2 /path/to/dir/
</pre>
<p>This will put <b>file1</b> and <b>file2</b> into the directory <b>/path/to/dir/</b> on the local computer.</p>
<p>Directories can also be copied, recursively:</p> 
<pre>$ kitten transfer dir1 /path/to/dir/
</pre>
<p>This will put <b>dir1</b> and all its contents into <b>/path/to/dir/</b> on the local computer.</p>
<p>Note that when copying multiple files or directories, the destination must be an existing directory on the receiving computer. Relative file paths are resolved with respect to the current directory on the computer running the kitten and the home directory on the other computer. It is a good idea to use the <b>--confirm-paths</b> command line flag to verify the kitten will copy the files you expect it to.</p> <h3>Options</h3> <dl> 
<dt><b>--direction &lt;DIRECTION&gt;, -d &lt;DIRECTION&gt;</b></dt> 
<dd>Whether to send or receive files. <b>send</b> or <b>download</b> copy files from the computer on which the kitten is running (usually the remote computer) to the local computer. <b>receive</b> or <b>upload</b> copy files from the local computer to the remote computer. Default: <b>download</b> Choices: <b>download</b>, <b>receive</b>, <b>send</b>, <b>upload</b></dd>
</dl><dl> 
<dt><b>--mode &lt;MODE&gt;, -m &lt;MODE&gt;</b></dt> 
<dd>How to interpret command line arguments. In <b>mirror</b> mode all arguments are assumed to be files/dirs on the sending computer and they are mirrored onto the receiving computer. Files under the HOME directory are copied to the HOME directory on the receiving computer even if the HOME directory is different. In <b>normal</b> mode the last argument is assumed to be a destination path on the receiving computer. The last argument must be an existing directory unless copying a single file. When it is a directory it should end with a trailing slash. Default: <b>normal</b> Choices: <b>mirror</b>, <b>normal</b></dd>
</dl><dl> 
<dt><b>--compress &lt;COMPRESS&gt;</b></dt> 
<dd>Whether to compress data being sent. By default compression is enabled based on the type of file being sent. For files recognized as being already compressed, compression is turned off as it just wastes CPU cycles. Default: <b>auto</b> Choices: <b>always</b>, <b>auto</b>, <b>never</b></dd>
</dl><dl> 
<dt><b>--permissions-bypass &lt;PERMISSIONS_BYPASS&gt;, -p &lt;PERMISSIONS_BYPASS&gt;</b></dt> 
<dd>The password to use to skip the transfer confirmation popup in kitty. Must match the password set for the <b>file_transfer_confirmation_bypass</b> option in <b>kitty.conf</b>. Note that leading and trailing whitespace is removed from the password. A password starting with <b>.</b>, <b>/</b> or <b>~</b> characters is assumed to be a file name to read the password from. A value of <b>-</b> means read the password from STDIN. A password that is purely a number less than 256 is assumed to be the number of a file descriptor from which to read the actual password.</dd>
</dl><dl> 
<dt><b>--confirm-paths [=no], -c [=no]</b></dt> 
<dd>Before actually transferring files, show a mapping of local file names to remote file names and ask for confirmation.</dd>
</dl><dl> 
<dt><b>--transmit-deltas [=no], -x [=no]</b></dt> 
<dd>If a file on the receiving side already exists, use the rsync algorithm to update it to match the file on the sending side, potentially saving lots of bandwidth and also automatically resuming partial transfers. Note that this will actually degrade performance on fast links or with small files, so use with care.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
