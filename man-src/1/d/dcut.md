---
title: "dcut(1)"
name: "dcut"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcut/"
description: "dcut – Debian archive command file upload tool"
---

<p>dcut – Debian archive command file upload tool</p> <h2>SYNOPSIS</h2>
<p>dcut [-h] [-d] [-c FILE] [-m MAINTAINER] [-k KEYID] [-O FILENAME] [-P] [-s] [-U FILENAME] [-i FILENAME] [-v] [HOST] SUBCOMMAND ...</p><p>dcut [OPTIONS] [HOST] SUBCOMMAND [SUB-COMMAND OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>dcut</b> can create and/or upload command files understood by the debian archive kit (&quot;dak&quot;) software. It provides an extensible interface so that third party authors can easily integrate more sub-commands. Hence, your running instance of <b>dcut</b> may understand more commands than these documented here. Refer to the respective documentations for these commands.</p>
<p>Similar to <b>dput</b>, a <i>HOST</i> can be specified as a target site for the command file. Likewise, the same default host selection criteria apply. It also parses the same configuration files described there.</p>
<p>It should be noted that this does not support the same interface as the old dput binary. Please be sure to double-check scripts that depend on old-style dput’s interface.</p> <h2>OPTIONS</h2>
<p><b>-c, --config</b>=FILE</p>
<p>Configuration file to parse.</p>
<p><b>-d, --debug</b></p>
<p>Enable debug messages. Repeat twice to increase the verbosity level.</p>
<p><b>-f, --force</b></p>
<p>Bypass all sanity checks and upload the commands file as is. Use with caution.</p>
<p><b>-m, --maintainer</b>=MAINTAINER</p>
<p>Use <i>MAINTAINER</i> for the uploader field and GnuPG key selection. Provide it as a full identity, that is in &quot;J Uploader &lt;yourid@example.com&gt;&quot; format. This has no effect when the <b>upload</b> command is used.</p>
<p><b>-k, --keyid</b>=KEYID</p>
<p>Use <i>KEYID</i> as a key for signing. Default is to use DEBEMAIL and DEBFULLNAME, or whatever identity was provided with <b>--maintainer</b>. This has no effect when the <b>upload</b> command is used.</p>
<p><b>-O, --output</b>=FILENAME</p>
<p>Write the resulting commands file to <i>FILENAME</i> instead of uploading it. This option should not be used with the <b>upload</b> command. The selected <i>FILENAME</i> won’t be overwritten if it exists already. This is very helpful for testing that things work correctly.</p>
<p><b>-P, --passive</b></p>
<p>Force FTP passive mode when uploading the package through FTP. This option is deprecated - use profiles instead.</p>
<p><b>-s, --simulate</b></p>
<p>Simulate the upload only. This runs all pre-upload checks, initializes the upload handler but does not actually store any file.</p>
<p><b>-i, --input</b>=FILENAME</p>
<p>Ignored silently for compatibility with old-style dput command lines.</p>
<p><b>-v, --version</b></p>
<p>Print version information and exit</p>
<p><b>HOST</b></p>
<p>Target host to upload a package. It has the same behavior and semantics as <b>dput(1)</b><i>s 'HOST</i> argument. It also uses the same profiles from it.</p> <h2>SUB-COMMANDS</h2>
<p>Sub-commands are actually implementing commands understood by be archive software. They can take individual arguments which must appear after specifying the actual desired sub-command.</p> <h3>cancel</h3>
<p>Cancel an upload entirely. The upload is referred to as a changes file name existing <b>remote</b> in the incoming or deferred queues.</p>
<p><b>OPTIONS</b> <br/>
</p> <p>Takes one argument</p>
<p><b>-f</b>, <b>--file</b>=<i>FILENAME</i></p>
<p>The changes file name which refers to the upload to be cancelled.</p> <h3>migrate</h3>
<p>Accept or reject an upload from a policy queue into the underlying suite. Underneath, this issues a <i>.dak-commands</i> file with command <i>process-upload</i>. The upload is selected via two arguments identifying the source package name and the source version.</p>
<p>For migrating source package foobar in version 1.2.3-4+deb42u1, you might use:</p>
 <pre>dcut security-master migrate foobar 1.2.3-4+deb42u1</pre> <p><b>OPTIONS</b> <br/>
</p> <p><b>--reject</b></p>
<p>Rather than accepting and thus migrating the upload, remove the associated packages from the policy queue without transferring them to the underlying suite.</p> <h3>rm</h3>
<p>Remove a lost or wrongly uploaded file from the incoming directory. The argument is interpreted as a path fragment by the archive software. Therefore, to delete a filename from a deferred queue, refer to it by using the full path</p>
<p>For example, to delete a broken upload in the DELAYED queue, use the command</p>
 <pre>dcut rm -f DELAYED/X-day/foobar.deb</pre> <p>Alternatively, the <i>--searchdirs</i> argument instructs the archive software to search for a file name in all directory. Hence, this command is equivalent to the command before:</p>
 <pre>dcut rm --searchdirs -f foobar.deb</pre> <p><b>OPTIONS</b> <br/>
</p> <p>Takes at least one argument</p>
<p><b>-f</b>, <b>--file</b>=<i>FILENAME</i></p>
<p>The file name to be removed. This argument can be repeated, and also knows about the shell wildcards *, ?, and []. However, please keep your local shell replacements in mind when supplying shell meta characters. You may need to escape them or provide them within quotes.</p>
<p><b>--searchdirs</b></p>
<p>Search in all directories for the given file. Only supported for files in the DELAYED queue.</p> <h3>dm</h3>
<p>Manage Debian Maintainer (DM) upload permissions. Debian Developers can grant or revoke them package upload permissions using this command. Takes the Debian Maintainer and the action to perform as argument.</p>
<p>Note, dcut will not perform any validation for conflicting arguments within <b>--allow</b> and <b>--deny</b> below. This handling is left to the archive software, which is currently processing <b>--allow</b> before <b>--deny</b> as an implementation detail.</p>
<p><b>OPTIONS</b> <br/>
</p> <p><b>--uid</b></p>
<p>Any searchable, unique identity to identify an existing Debian Maintainer. This can be a (full) name an e-mail address or a GnuPG fingerprint of any existing Debian Maintainer. Note, the identity provided must be known in the DM keyring installed on your local system. The keyring is used to validate the supplied argument and makes sure the identity hint supplied matches <b>exactly</b> one DM. If the user you want to change ACLs on is not known to the local DM keyring, you can provide the <b>full</b> GPG user ID as argument, and pass --force, to cause dcut to bypass any argument checking/translation. Please note, this will generate a commands file which will be uploaded literally as is. Use with caution.</p>
<p><b>--allow</b>=PACKAGE</p>
<p><b>--allow</b> PACKAGE LIST</p>
<p>Source package(s) where permissions to upload should be granted. Give a space-separated list of packages to apply permissions to more than one package at once. If multiple <i>--allow</i> options are given, the last one takes precedence.</p>
<p><b>--deny</b>=PACKAGE</p>
<p><b>--deny</b> PACKAGE LIST</p>
<p>Source package(s) where permissions to upload should be denied. Give a space-separated list of packages to apply permissions to more than one package at once. If multiple <i>--deny</i> options are given, the last one takes precedence.</p> <h3>reschedule</h3>
<p>Reschedule an upload. This command can move a deferred upload to any other deferred queue.</p>
<p><b>OPTIONS</b> <br/>
</p> <p>Takes two arguments</p>
<p><b>-f</b>, <b>--file</b>=<i>FILENAME</i></p>
<p>file name to be rescheduled</p>
<p><b>-d</b>, <b>--days</b>=<i>DAYS</i></p>
<p>Reschedule the upload to DAYS days. Takes a numeric argument from 0 to 15 corresponding to the respective delayed queues. Note, 0-day is not the same as uploading to incoming straight.</p> <h3>upload</h3>
<p>This is a pseudo-command (that is, it is handled within dcut and not forwarded to the archive kit) which uploads a locally existing commands file as is.</p>
<p>However, no checks are performed for this file. Use with caution.</p>
<p><b>OPTIONS</b> <br/>
</p> <p>Takes one argument</p>
<p><b>-f</b>, <b>--file</b>=<i>FILENAME</i></p>
<p>A local file name which is uploaded as is to the archive software.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>A runtime check returned an error</p>
<p><b>2</b></p>
<p>An internal error was detected, for example while loading configuration files</p>
<p><b>3</b></p>
<p>An upload error was detected, for example a permission or authentication problem while uploading files</p> <h2>BUGS</h2>
<p>Report bugs to http://bugs.debian.org/cgi-bin/pkgreport.cgi?pkg=dput-ng</p> <h2>EXAMPLES</h2> <pre>$ dcut dm --uid &quot;Paul Tagliamonte&quot; --allow glibc</pre>  <pre>$ dcut dm --uid 0DEFACED --allow linux --deny kfreebsd9</pre>  <pre>$ dcut dm --uid paul@example.com --allow eglibc linux</pre>  <pre>$ dcut rm --searchdirs -f udj-desktop-client_0.5.1-2_amd64.deb</pre>  <pre>$ dcut cancel -f foo_1.0-2.1_amd64.changes</pre>  <pre>$ dcut ftp-master rm -f 'linux*.deb'</pre> <h2>AUTHOR</h2>
<p>dput-ng was originally written by Arno Töll &lt;arno(a)debian.org&gt; and Paul Richard I by the Grace of God of the United Kingdom of Debian and Ubuntu and of his other realms and territories King Head of the Fluxbox Window Manager Defender of the Faith Tagliamonte &lt;paultag(a)debian.org&gt;.</p> <h2>RESOURCES</h2>
<p><b>dput(5)</b>, <b>dput.cf(5)</b>, <b>dcut(1)</b>, <b><a href="/docs/linux/man/1-gpg/">gpg</a>(1)</b>, <b>dirt(1)</b></p> <h2>COPYING</h2>
<p>Copyright © 2012 dput-ng authors. Free use of this software is granted under the terms of the GNU General Public License (GPL) Version 2 or later.</p>
