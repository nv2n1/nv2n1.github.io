---
title: "backup-manager-upload(8)"
name: "backup-manager-upload"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup-manager-upload/"
description: "backup-manager-upload – Multiprotocol uploader for backup-manager."
---

<p>backup-manager-upload – Multiprotocol uploader for backup-manager.</p> <h2>SYNOPSIS</h2>
<pre><code>backup-manager-upload [options] date</code></pre><h2>DESCRIPTION</h2>
<p><b>backup-manager-upload</b> will upload all the archives generated on the given date to the specified host with either ftp or scp. It's also possible to use this program for uploading data to an Amazon S3 account. Some metadates are available like &quot;today&quot; or &quot;yesterday&quot;.</p> <h2>REQUIRED ARGS</h2>
<dl> 
<dt><b>--mode=</b><i>transfer-mode</i></dt> 
<dd>Select the transfer mode to use : ftp, scp, or s3.</dd> 
<dt><b>--host=</b><i>hostname1,hostname2,...,hostnameN</i></dt> 
<dd>Select a list of remote hosts to connect to.</dd> 
<dt><b>--user=</b><i>username</i></dt> 
<dd>Select the user to use for connection.</dd>
</dl> <h2>OPTIONAL ARGS</h2>
<dl> 
<dt><b>--password=</b><i>password</i></dt> 
<dd>Select the ftp user's password (only needed for ftp transfers).</dd> 
<dt><b>--key=</b><i>path_to_private_key</i></dt> 
<dd>Select the ssh private key file to use when opening the ssh session for scp transfer. Obviously, this is only needed for scp transfer mode. If you don't specify a key file, the user's default private key will be used.</dd> 
<dt><b>--directory=</b><i>directory</i></dt> 
<dd>Select the location on the remote host where files will be uploaded. Default is /backup/uploads.</dd> 
<dt><b>--bucket=</b><i>bucket</i></dt> 
<dd>Sets the bucket name for the Amazon S3 service backup into.</dd> 
<dt><b>--root=</b><i>directory</i></dt> 
<dd>Select the local directory where files are. Default is /var/archives</dd> 
<dt><b>--gpg-recipient=</b><i>gpg-recipient</i></dt> 
<dd>Select the gpg public key for encryptiong the archives when uploading with the method ssh-gpg. This can be a short or long key id or a descriptive name. The precise syntax is described in the gpg man page.</dd> 
<dt><b>--list</b></dt> 
<dd>Just list the files to upload.</dd> 
<dt><b>--ftp-purge</b></dt> 
<dd>Purge the remote directory before uploading files in FTP mode.</dd> 
<dt><b>--s3-purge</b></dt> 
<dd>Purge the remote directory before uploading files in FTP mode.</dd> 
<dt><b>--ssh-purge</b></dt> 
<dd>Purge the remote directory before uploading files in SSH mode.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Flag to enable verbose mode.</dd> 
<dt><b>date</b></dt> 
<dd>Date pattern to select some files to upload, can be a valid date (YYYYMMDD) or 'today' or 'yesterday'.</dd>
</dl> <h2>ERROR CODES</h2>
<p>If something goes wrong during an upload, backup-manager-upload will exit with a non null value. In such a case every error messages are sent to STDERR.</p>
<p>Here are the possible error codes:</p>
<dl> 
<dt>bad command line (wrong arguments) : 10</dt> 
 
<dt>FTP transfer failure : 20</dt> 
 
<dt>SCP transfer failure : 21</dt> 
 
<dt>S3 transfer failure : 22</dt> 
 
<dt>Unknown upload method: 23</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>backup-manager</b>(3)</p> <h2>AUTHORS</h2>
<p>Alexis Sukrieh - main code and design</p>
<p>Brad Dixon - Amazon S3 upload method</p>
<p>Jan Metzger - ssh-gpg upload method</p>
