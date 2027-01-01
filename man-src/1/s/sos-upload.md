---
title: "sos-upload(1)"
name: "sos-upload"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sos-upload/"
description: "sos_upload – Upload files like previously generated sos reports or logs to a policy specific location"
---

<p>sos_upload – Upload files like previously generated sos reports or logs to a policy specific location</p> <h2>SYNOPSIS</h2>
<pre><code>sos upload FILE [options]
[--case-id id]
[--upload-url url]
[--upload-user user]
[--upload-pass pass]
[--upload-directory dir]
[--upload-method]
[--upload-no-ssl-verify]
[--upload-protocol protocol]
[--upload-target target]
[--upload-s3-endpoint endpoint]
[--upload-s3-region region]
[--upload-s3-bucket bucket]
[--upload-s3-access-key key]
[--upload-s3-secret-key key]
[--upload-s3-object-prefix prefix]</code></pre><h2>DESCRIPTION</h2>
<p>upload is an sos subcommand to upload sos reports, logs, vmcores, or other files to a policy defined remote location, or a user defined one.</p> <h2>REQUIRED ARGUMENTS</h2>
<p><b>FILE</b></p>
<dl> 
<dt>The path to the archive that is to be uploaded.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--case-id NUMBER</b></dt> 
<dd>Specify a case identifier to associate with the archive. Identifiers may include alphanumeric characters, commas and periods ('.'). This applies only to Red Hat uploads.</dd> 
<dt><b>--upload-url URL</b></dt> 
<dd>If a vendor does not provide a default upload location, or if you would like to upload the archive to a different location, specify the address here. <p>An upload protocol MUST be specified in this URL. Currently uploading is supported for HTTPS, SFTP, and FTP protocols.</p> <p>If your destination server listens on a non-standard port, specify the listening port in the URL.</p> </dd> 
<dt><b>--upload-user USER</b></dt> 
<dd>If a vendor does not provide a default user for uploading, specify the username here. <p>If --batch is used and this option is omitted, no username will be collected and thus uploads will fail if no vendor default is set.</p> <p>You also have the option of providing this value via the SOSUPLOADUSER environment variable. If this variable is set, then no username prompt will occur and --batch may be used provided all other required values (case number, upload password) are provided.</p> </dd> 
<dt><b>--upload-pass PASS</b></dt> 
<dd>Specify the password to use for authentication with the destination server. <p>If this option is omitted and upload is requested, you will be prompted for one.</p> <p>If --batch is used, this prompt will not occur, so any uploads are likely to fail unless this option is used.</p> <p>Note that this will result in the plaintext string appearing in `ps` output that may be collected by sos and be in the archive. If a password must be provided by you for uploading, it is strongly recommended to not use --batch and enter the password when prompted rather than using this option.</p> <p>You also have the option of providing this value via the SOSUPLOADPASSWORD environment variable. If this variable is set, then no password prompt will occur and --batch may be used provided all other required values (case number, upload user) are provided.</p> </dd> 
<dt><b>--upload-directory DIR</b></dt> 
<dd>Specify a directory to upload to, if one is not specified by a vendor default location or if your destination server does not allow writes to '/'.</dd> 
<dt><b>--upload-method METHOD</b></dt> 
<dd>Specify the HTTP method to use for uploading to the provided --upload-url. Valid values are 'auto' (default), 'put', or 'post'. The use of 'auto' will default to the method required by the policy-default upload location, if one exists. <p>This option has no effect on upload protocols other than HTTPS.</p> </dd> 
<dt><b>--upload-no-ssl-verify</b></dt> 
<dd>Disable SSL verification for HTTPS uploads. This may be used to allow uploading to locations that have self-signed certificates, or certificates that are otherwise untrusted by the local system. <p>Default behavior is to perform SSL verification against all upload locations.</p> </dd> 
<dt><b>--upload-protocol PROTO</b></dt> 
<dd>Manually specify the protocol to use for uploading to the target <b>upload-url</b>. <p>Normally this is determined via the upload address, assuming that the protocol is part of the address provided, e.g. 'https://example.com'. By using this option, sos will skip the protocol check and use the method defined for the specified PROTO.</p> <p>For RHEL systems, setting this option to <b>sftp</b> will skip the initial attempt to upload to the Red Hat Customer Portal, and only attempt an upload to Red Hat's SFTP server, which is typically used as a fallback target.</p> <p>Valid values for PROTO are: 'auto' (default), 'https', 'ftp', 'sftp', 's3'.</p>  </dd> 
<dt><b>--upload-target TARGET</b></dt> 
<dd>Manually specify the upload target to use for uploading. Possible targets are: redhat, canonical, generic, local. If this option is not called, sos will try to determine the local target and use it for uploads.  </dd> 
<dt><b>---upload-s3-endpoint ENDPOINT</b></dt> 
<dd>Endpoint to upload to for S3 bucket  </dd> 
<dt><b>---upload-s3-region REGION</b></dt> 
<dd>Region to upload to for S3 bucket  </dd> 
<dt><b>---upload-s3-bucket BUCKET</b></dt> 
<dd>Name of the S3 bucket to upload to  </dd> 
<dt><b>---upload-s3-access-key KEY</b></dt> 
<dd>Access key for the S3 bucket  </dd> 
<dt><b>- --upload-s3-secret-key KEY</b></dt> 
<dd>Secret key for the S3 bucket  </dd> 
<dt><b>- --upload-s3-object-prefix PREFIX</b></dt> 
<dd>Prefix for the S3 object/key  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sos</b>(1) <b>sos-report</b>(1) <b>sos-clean</b>(1) <b><a href="/docs/linux/man/5-sos-conf/">sos.conf</a></b>(5) <b>sos-collect</b>(1)</p>
 <h2>MAINTAINER</h2>
<pre>Maintained on GitHub at https://github.com/sosreport/sos</pre> <h2>AUTHORS &amp; CONTRIBUTORS</h2>
<p>See <b>AUTHORS</b> file in the package documentation.</p>
