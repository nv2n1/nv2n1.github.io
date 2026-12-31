---
title: "backup-manager(8)"
name: "backup-manager"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup-manager/"
description: "backup-manager – An easy to use backup tool for your Linux box."
---

<p>backup-manager – An easy to use backup tool for your Linux box.</p> <h2>SYNOPSIS</h2>
<pre><code>backup-manager [options]</code></pre><h2>DESCRIPTION</h2>
<p>Backup Manager is an easy-to-use tool for generating archives.</p>
<p>It is designed with simplicity in mind for those who don't want an obfuscated tool for making tarballs.</p>
<p>There are different methods for building archives: tarballs, incremental tarballs, mysql dumps, svn dump. You can also write your own method with a generic method that will execute a command and will archive its output.</p>
<p>Every times you run Backup Manager, you can upload archives thanks to a couple of upload methods: through FTP, SSH or even with RSYNC.</p>
<p>It's also possible to export your archives to removable media like CDR or DVD.</p> <h2>CONFIGURATION FILES</h2>
<p>Backup Manager's behavior is defined in configuration files. You can use different configuration files at the same time. The default configuration file is `/etc/backup-manager.conf'.</p>
<p>An example should have been provided with the program, most of the time it's installed in `/usr/share/backup-manager/backup-manager.conf.tpl'.</p>
<p>If you want exhaustive details about how to write your own configuration files, please refer to the Backup Manager User Guide.</p> <h2>OPTIONS</h2>
<p><b>--version</b> Show the version number.</p>
<p><b>--verbose|-v</b> Print what happens to STDOUT.</p>
<p><b>--no-warnings</b> Disable warnings.</p>
<p><b>--help|-h</b> Print a short help message.</p>
<p><b>--upload|-u</b> Just upload the files.</p>
<p><b>--purge|-p</b> Just purge old archives.</p>
<p><b>--burn|-b</b> Just burn the archives.</p>
<p><b>--md5check|-m</b> Just perform the MD5 checkup on the CDR/CDRW.</p>
<p><b>--conffile|-c file</b> Use an alternate config file.</p>
<p><b>--force|-f</b> Force overwrite of existing archives.</p>
<p><b>--no-upload</b> Disable the uploading process.</p>
<p><b>--no-burn</b> Disable the burning process.</p>
<p><b>--no-purge</b> Disable the purging process.</p> <h2>BUGS</h2>
<p>If you find a bug or want to submit a wish-list to the development team, feel free to create a new issue at https://github.com/sukria/Backup-Manager/issues</p> <h2>WEBSITE</h2>
<p>To find latest news and releases, come to the official website: https://github.com/sukria/Backup-Manager</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-backup-manager-upload/">backup-manager-upload</a></b>(8), <b><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Alexis Sukrieh &lt;sukria@gmail.com&gt;</p>
