---
title: "dput(1)"
name: "dput"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dput/"
description: "dput – Debian package upload tool"
---

<p>dput – Debian package upload tool</p> <h2>SYNOPSIS</h2>
<pre><code>dput [-h] [-d] [-c FILE] [-D] [-e DAYS] [-F] [-f] [-l] [-U] [-o] [-O OVERRIDE] [-S UNSET] [-P] [-s] [-u] [-v] [-V] [HOST] CHANGES-FILE [CHANGES-FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>dput-ng is a Debian package upload tool which provides an easy to use interface to Debian (like) package archive hosting facilities. It allows anyone who works with Debian packages to upload their work to a remote service, including Debian’s ftp-master, mentors.debian.net, Launchpad or other package hosting facilities for Debian package maintainers.</p>
<p><i>HOST</i> may optionally specify a target stanza from any configured configured profile which is selected as a upload target. If <i>HOST</i> is omitted a default host using the heuristic described below is selected.</p>
<p>The only mandatory argument is a <i>CHANGES-FILE</i> which is interpreted as a Debian package.changes file denoting the desired package to be uploaded.</p>
<p>Packages being uploaded already, but not processed yet can be removed later from the destination using <b>dcut</b>.</p> <h2>OPTIONS</h2>
<p><b>-c, --config</b>=FILE</p>
<p>Configuration file to parse. This option will override all other configuration files.</p>
<p><b>-d, --debug</b></p>
<p>Enable debug messages. Repeat twice to increase the verbosity level.</p>
<p><b>-D, --dinstall</b></p>
<p>Ignored silently for compatibility with old-style dput command lines. Please use a post-upload hook or similar to reproduce this functionality.</p>
<p><b>-e, --delayed</b>=DAYS</p>
<p>Upload to the delayed queue, instead of the usual incoming directory. This option takes an argument from 0 to 15 corresponding to the respective DELAYED queue.</p>
<p><b>-F, --full-upload-log</b></p>
<p>Write more verbose .upload logs. When set to, upload logs will include more details. This setting overrides profile defaults when provided.</p>
<p><b>-f, --force</b></p>
<p>Force an upload, even if the upload log exists already.</p>
<p><b>-l, --lintian</b></p>
<p>Run Lintian before uploading the package. Note, this option is deprecated. Profile targets have the ability to properly handle invoking lintian before pushing it to the remote host, such as the <b>run_lintian</b> key.</p> <pre>This option is a shortcut for --override &quot;run_lintian=true&quot;</pre> <p><b>-o, --check-only</b></p>
<p>Only run pre-upload checks for the package, do not actually upload. This is useful to help in testing new checks, or verifying the profile will work as expected.</p>
<p><b>-O, --override</b>=OVERRIDE</p>
<p>Override profile key. This option takes the highest precedence and replaces any profile setting. Use this switch if you want to change a configured profile value without changing the profile itself.</p> <pre>This option accepts any key which can be configured in a profile (see
*dput(5)*). Sub keys are addressed using a dot notation. Keys are separated
using a equals sign (&quot;=&quot;).</pre>  <pre>For example, to override the 'allow_dcut' you may do:</pre>  <pre>--override &quot;allow_dcut=true&quot;</pre>  <pre>The '--override' option may be repeated:</pre>  <pre>--override &quot;check-debs.enforce=debs&quot; --override &quot;check-debs.skip=false&quot;</pre>  <pre>Providing the same key on the command line several times will be additive.</pre>  <pre>Un-setting a key entirely can be achieved using the '-S' option. Such
overrides take no argument. Thus, the command line</pre>  <pre>--override &quot;allow_dcut=true&quot; --unset &quot;run_lintian&quot;</pre>  <pre>will set 'allow_dcut' to 'TRUE' and revert the 'run_lintian' key to
whatever the internal default value is set.</pre> <p><b>-P, --passive</b></p>
<p>Force FTP passive mode when uploading the package through FTP. This option is deprecated - please declare this in the target profile.</p> <pre>This option is a shortcut for --override &quot;passive_ftp=true&quot;</pre> <p><b>-s, --simulate</b></p>
<p>Simulate the upload only. This runs all pre-upload checks, initializes the upload handler but does not actually push any files to the remote host.</p> <pre>This argument can be repeated twice in which case also the network
connection is set-up (for example logging in through the FTP or SFTP
protocol) and tested for its functionality.</pre> <p><b>-S,--unset</b>=OVERRIDE</p>
<p>Override the configured profile key by unsetting its value. See <b>-O</b> for a full explanation of the behavior.</p>
<p><b>-U, --no-upload-log</b></p>
<p>Do not write a .upload log file after uploading.</p>
<p><b>-u, --unchecked</b></p>
<p>Do not check GnuPG signature. You may also set this in your profile with the <b>allow_unsigned_uploads</b> key.</p>
<p><b>-v, --version</b></p>
<p>Ignored silently for compatibility with old-style dput command lines.</p>
<p><b>-V, --check-version</b></p>
<p>Ignored silently for compatibility with old-style dput command lines.</p>
<p><b>HOST</b></p>
<p>Target host to upload a package. This refers to any existing upload site, which either can be a section in old-style <b>dput.cf</b> files, or alternatively any profile in a read <b>dput.d</b> directory. If <b>HOST</b> was not supplied, the (first) profile having the default_host_main flag set to a non-empty string will be selected. If neither, <i>HOST</i> was present, nor any profile setting the upload host, dput-ng scans for a profile called <i>ftp-master</i> which will be used on a successful look-up.</p>
<p><b>CHANGES-FILE</b></p>
<p>A Debian package.changes file. Arguments may be repeated several times to upload more than one package at once.</p> <h2>PROFILES</h2>
<p>Profiles may define upload <i>HOST</i> names, log-in details and their required upload methods used to upload packages. Moreover, profiles define checks which are running before and after uploading. Their format is described in <b>dput(5)</b>.</p>
<p>Additionally, <b>dput</b> reads old-style configuration files from INI style configuration files. This format is deprecated for use in dput-ng and described in <b>dput.cf(5)</b>. In particular this configuration file format does not support all configurable settings which are specific to dput-ng.</p>
<p>It is possible to run <b>dput</b> with any combination of new-style and old-style configuration files. When both types of files are present,</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>A runtime check returned an error</p>
<p><b>2</b></p>
<p>An internal error was detected, for example while loading configuration files</p>
<p><b>3</b></p>
<p>An upload error was detected, for example a permission or authentication problem while uploading files</p> <h2>BUGS</h2>
<p>Report bugs to http://bugs.debian.org/cgi-bin/pkgreport.cgi?pkg=dput-ng</p> <h2>EXAMPLES</h2> <pre>$ dput ppa:paultag/fluxbox fluxbox_1.3.2-4~ppa1_source.changes</pre>  <pre>$ dput ftp-master fbautostart_2.718281828-1_amd64.changes</pre>  <pre>$ dput dput-ng_0.9.5_amd64.changes</pre>  <pre>$ dput -d -d localhost node-jslint_0.1.8-1~wicked1_amd64.changes</pre> <h2>AUTHOR</h2>
<p>dput-ng was originally written by Arno Töll &lt;arno(a)debian.org&gt; and Paul Richard I by the Grace of God of the United Kingdom of Debian and Ubuntu and of his other realms and territories King Head of the Fluxbox Window Manager Defender of the Faith Tagliamonte &lt;paultag(a)debian.org&gt;.</p> <h2>RESOURCES</h2>
<p><b>dput(5)</b>, <b>dput.cf(5)</b>, <b>dcut(1)</b>, <b>dirt(1)</b></p> <h2>COPYING</h2>
<p>Copyright © 2012 dput-ng authors. Free use of this software is granted under the terms of the GNU General Public License (GPL) Version 2 or later.</p>
