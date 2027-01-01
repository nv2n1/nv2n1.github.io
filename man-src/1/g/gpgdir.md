---
title: "gpgdir(1)"
name: "gpgdir"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgdir/"
description: "gpgdir – recursive directory encryption with GnuPG"
---

<p><b>gpgdir</b> - recursive directory encryption with GnuPG</p> <h2>SYNOPSIS</h2>
<pre><code>gpgdir -e|-d &lt;directory&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgdir</b> is a perl script that uses the CPAN GnuPG::Interface perl module to recursively encrypt and decrypt directories using gpg. <b>gpgdir</b> recursively descends through a directory in order to make sure it encrypts or decrypts every file in a directory and all of its subdirectories. By default the mtime and atime values of all files will be preserved upon encryption and decryption (this can be disabled with the <b>--no-preserve-times</b> option). Note that in <b>--encrypt</b> mode, gpgdir will delete the original files that it successfully encrypts (unless the <b>--no-delete</b> option is given). However, upon startup gpgdir first asks for a the decryption password to be sure that a dummy file can successfully be encrypted and decrypted. The initial test can be disabled with the <b>--skip-test</b> option so that a directory can easily be encrypted without having to also specify a password (this is consistent with <b>gpg</b> behavior). Also, note that gpgdir is careful not encrypt hidden files and directories. After all, you probably don't want your ~/.gnupg directory or ~/.bashrc file to be encrypted. The key <b>gpgdir</b> uses to encrypt/decrypt a directory is specified in ~/.gpgdirrc.</p>
<p>Finally, <b>gpgdir</b> can use the <b>wipe</b> program with the <b>--Wipe</b> command line option to securely delete the original unencrypted files after they have been successfully encrypted. This elevates the security stance of gpgdir since it is more difficult to recover the unencrypted data associated with files from the filesystem after they are encrypted (unlink() does not erase data blocks even though a file is removed).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--encrypt &lt;directory&gt;</b></dt> 
<dd>Recursively encrypt all files in the directory specified on the command line. All original files will be deleted (a password check is performed first to make sure that the correct password to unlock the private GnuPG key is known to the user).</dd> 
<dt><b>-d</b>, <b>--decrypt &lt;directory&gt;</b></dt> 
<dd>Recursively decrypt all files in the directory specified on the command line. The encrypted .gpg version of each file will be deleted.</dd> 
<dt><b>--sign &lt;directory&gt;</b></dt> 
<dd>Recursively sign all files in the directory specified on the command line. For each file, a detached .asc signature will be created.</dd> 
<dt><b>--verify &lt;directory&gt;</b></dt> 
<dd>Recursively verify all .asc signatures for files in the directory specified on the command line.</dd> 
<dt><b>-g</b>, <b>--gnupg-dir &lt;directory&gt;</b></dt> 
<dd>Specify which .gnupg directory will be used to find GnuPG keys. The default is ~/.gnupg if this option is not used. This option allows gpgdir to be run as one user but use the keys of another user (assuming permissions are setup correctly, etc.).</dd> 
<dt><b>-p</b>, <b>--pw-file &lt;pw-file&gt;</b></dt> 
<dd>Read decryption password from <b>pw-file</b> instead of typing it on the command line.</dd> 
<dt><b>-t</b>, <b>--test-mode</b></dt> 
<dd>Run an encryption and decryption test against a dummy file and exit. This test is always run by default in both <b>--encrypt</b> and <b>--decrypt</b> mode.</dd> 
<dt><b>-S</b>, <b>--Symmetric</b></dt> 
<dd>Instruct <b>gpgdir</b> to encrypt to decrypt files using a symmetric cipher supported by GnuPG (CAST5 is commonly used). This results in a significant speed up for the encryption/decryption process.</dd> 
<dt><b>-T</b>, <b>--Trial-run</b></dt> 
<dd>Show what encrypt/decrypt actions would take place without actually doing them. The filesystem is not changed in any way in this mode.</dd> 
<dt><b>-I</b>, <b>--Interactive</b></dt> 
<dd>Prompt the user before actually encrypting or decrypting each file. This is useful to have fine-grained control over <b>gpgdir</b> operations as it recurses through a directory structure.</dd> 
<dt><b>-F</b>, <b>--Force</b></dt> 
<dd>Tell <b>gpgdir</b> to ignore non-fatal error conditions, such as the inability to encrypt or decrypt individual files because of permissions errors.</dd> 
<dt><b>--Exclude &lt;pattern&gt;</b></dt> 
<dd>Instruct gpgdir to skip all files that match <b>pattern</b> as a regex match against each filename. This is similar to the <b>--exclude</b> option in the standard GNU tar command.</dd> 
<dt><b>--Exclude-from &lt;file&gt;</b></dt> 
<dd>Instruct gpgdir to exclude all files matched by patterns listed in <b>file.</b> This is similar to the <b>--exclude-from</b> the GNU tar command.</dd> 
<dt><b>--Include &lt;pattern&gt;</b></dt> 
<dd>Instruct gpgdir to only include files that match <b>pattern</b> as a regex match against each filename.</dd> 
<dt><b>--Include-from &lt;file&gt;</b></dt> 
<dd>Instruct gpgdir to only include files matched by patterns listed in <b>file.</b></dd> 
<dt><b>-W</b>, <b>--Wipe</b></dt> 
<dd>Use the <b>wipe</b> program to securely delete files after they have been successfully encrypted.</dd> 
<dt><b>-O</b>, <b>--Obfuscate-filename</b></dt> 
<dd>Tell <b>gpgdir</b> to obfuscate the file names of files that it encrypts (in -e mode). The names of each file are stored within the file .gpgdir_map_file for every sub-directory, and this file is itself encrypted. In decryption mode (-d), the -O argument reverses the process so that the original files are restored.</dd> 
<dt><b>--overwrite-encrypted</b></dt> 
<dd>Overwrite encrypted files even if a previous &lt;file&gt;.gpg file already exists.</dd> 
<dt><b>--overwrite-decrypted</b></dt> 
<dd>Overwrite decrypted files even if the previous unencrypted file already exists.</dd> 
<dt><b>-K</b>, <b>--Key-id &lt;id&gt;</b></dt> 
<dd>Manually specify a GnuPG key ID from the command line. Because GnuPG supports matching keys with a string, <b>id</b> does not strictly have to be a key ID; it can be a string that uniquely matches a key in the GnuPG key ring.</dd> 
<dt><b>-D</b>, <b>--Default-key</b></dt> 
<dd>Use the key that GnuPG defines as the default, i.e. the key that is specified by the <b>default-key</b> variable in ~/.gnupg/options. If the default-key variable is not defined within ~/.gnupg/options, then GnuPG tries to use the first suitable key on its key ring (the initial encrypt/decrypt test makes sure that the user knows the corresponding password for the key).</dd> 
<dt><b>-a</b>, <b> --agent</b></dt> 
<dd>Instruct <b>gpgdir</b> to acquire gpg key password from a running <b>gpg-agent</b> instance.</dd> 
<dt><b>-A</b>, <b>--Agent-info &lt;connection info&gt;</b></dt> 
<dd>Specify the value of the GPG_AGENT_INFO environment variable as returned by the <b>gpg-agent --daemon</b> command. If the <b>gpgdir --agent</b> command line argument is used instead of <b>--Agent-info,</b> then gpgdir assumes that the GPG_AGENT_INFO environment variable has already been set in the current shell.</dd> 
<dt><b>-s</b>, <b> --skip-test</b></dt> 
<dd>Skip encryption and decryption test. This will allow <b>gpgdir</b> to be used to encrypt a directory without specifying a password (which normally gets used in encryption mode to test to make sure decryption against a dummy file works properly).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print as little as possible to the screen when encrypting or decrypting a directory.</dd> 
<dt><b>--no-recurse</b></dt> 
<dd>Instruct gpgdir to not recurse through any subdirectories of the directory that is being encrypted or decrypted.</dd> 
<dt><b>--no-password</b></dt> 
<dd>Instruct gpgdir to not ask the user for a password. This is only useful when a gpg key literally has no associated password (this is not common).</dd> 
<dt><b>--no-delete</b></dt> 
<dd>Instruct gpgdir to not delete original files at encrypt time.</dd> 
<dt><b>--no-preserve</b>times</dt> 
<dd>Instruct gpgdir to not preserve original file mtime and atime values upon encryption or decryption.</dd> 
<dt><b>-l</b>, <b> --locale &lt;locale&gt;</b></dt> 
<dd>Provide a locale setting other than the default &quot;C&quot; locale.</dd> 
<dt><b>--no-locale</b></dt> 
<dd>Do not set the locale at all so that the default system locale will apply.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run in verbose mode.</dd> 
<dt><b>-V</b>, <b>--Version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.</dd>
</dl> <h2>FILES</h2>
<p><b>~/.gpgdirrc</b></p>
<p>Contains the key id of the user gpg key that will be used to encrypt or decrypt the files within a directory.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>Set the default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>Set the gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>Set the default working directory for gpg. Default: &quot;~/.gnupg&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples illustrate the command line arguments that could be supplied to gpgdir in a few situations:</p>
<p>To encrypt a directory:</p>
<p><b>$ gpgdir -e /some/dir</b></p>
<p>To encrypt a directory, and use the wipe command to securely delete the original unencrypted files:</p>
<p><b>$ gpgdir -W -e /some/dir</b></p>
<p>To encrypt a directory with the default GnuPG key defined in ~/.gnupg/options:</p>
<p><b>$ gpgdir -e /some/dir --Default-key</b></p>
<p>To decrypt a directory with a key specified in ~/.gpgdirrc:</p>
<p><b>$ gpgdir -d /some/dir</b></p>
<p>To encrypt a directory but skip all filenames that contain the string &quot;host&quot;:</p>
<p><b>$ gpgdir -e /some/dir --Exclude host</b></p>
<p>To encrypt a directory but only encrypt those files that contain the string &quot;passwd&quot;:</p>
<p><b>$ gpgdir -e /some/dir --Include passwd</b></p>
<p>To acquire the GnuPG key password from a running gpg-agent daemon in order to decrypt a directory (this requires that gpg-agent has the password):</p>
<p><b>$ gpgdir -A /tmp/gpg-H4DBhc/S.gpg-agent:7046:1 -d /some/dir</b></p>
<p>To encrypt a directory but skip the encryption/decryption test (so you will not be prompted for a decryption password):</p>
<p><b>$ gpgdir -e /some/dir -s</b></p>
<p>To encrypt a directory and no subdirectories:</p>
<p><b>$ gpgdir -e /some/dir --no-recurse</b></p>
<p>To encrypt root's home directory, but use the GnuPG keys associated with the user &quot;bob&quot;:</p>
<p><b># gpgdir -e /root -g /home/bob/.gnupg</b></p> <h2>DEPENDENCIES</h2>
<p><b>gpgdir</b> requires that gpg, the Gnu Privacy Guard (http://www.gnupg.org) is installed. <b>gpgdir</b> also requires the GnuPG::Interface perl module from CPAN, but it is bundled with <b>gpgdir</b> and is installed in /usr/lib/gpgdir at install-time so it does not pollute the system perl library tree.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Michael Rash &lt;mbr@cipherdyne.org&gt;</p>
 <h2>CONTRIBUTORS</h2>
<p>Many people who are active in the open source community have contributed to gpgdir; see the <b>CREDITS</b> file in the gpgdir sources.</p>

 <h2>BUGS</h2>
<p>Send bug reports to mbr@cipherdyne.org. Suggestions and/or comments are always welcome as well.</p>
 <h2>DISTRIBUTION</h2>
<p><b>gpgdir</b> is distributed under the GNU General Public License (GPL), and the latest version may be downloaded from <b>http://www.cipherdyne.org</b></p>
