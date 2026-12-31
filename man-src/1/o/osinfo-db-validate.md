---

title: "osinfo-db-validate(1)"
name: "osinfo-db-validate"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-db-validate/"
description: "osinfo-db-validate – Validate libosinfo XML data files"
---

<p>osinfo-db-validate – Validate libosinfo XML data files</p> <h2>SYNOPSIS</h2>
<p>osinfo-db-validate [OPTIONS...]</p><p>osinfo-db-validate [OPTIONS...] LOCAL-PATH1 [LOCAL-PATH2...]</p><p>osinfo-db-validate [OPTIONS...] URI1 [URI2...]</p><h2>DESCRIPTION</h2>
<p>The <b>osinfo-db-validate</b> tool is able to validate XML files in one of the osinfo database locations for compliance with the RNG schema.</p>
<dl> 
<dt><b>system</b></dt> 
<dd>This is the primary system-wide database location, intended for use by operating system vendors distributing database files in the native package format. The RNG schema is expected to be present in this location.</dd> 
<dt><b>local</b></dt> 
<dd>This is the secondary system-wide database location, intended for use by system administrators wishing to provide an updated database for all users. This location may provide an RNG schema override, otherwise the RNG schema from the system location will be used.</dd> 
<dt><b>user</b></dt> 
<dd>This is the user private database location, intended for use by unprivileged local users wishing to provide applications they use with an updated database. This location may provide an RNG schema override, otherwise the RNG schema from the local location will be used, or failing that the system location.</dd>
</dl>
<p>If run by a privileged account (ie root), the <b>local</b> database location will be validate by default, otherwise the <b>user</b> location will be validated.</p>
<p>Alternatively it is possible to directly provide a list of files to be validated using the (&quot;LOCAL-PATH1&quot; or &quot;URI1&quot;) arguments.</p>
<p>Any validation errors will be displayed on the console when detected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--user</b></dt> 
<dd>Override the default behaviour to force validating files from the <b>user</b> database location.</dd> 
<dt><b>--local</b></dt> 
<dd>Override the default behaviour to force validating files from the <b>local</b> database location.</dd> 
<dt><b>--system</b></dt> 
<dd>Override the default behaviour to force validating files from the <b>system</b> database location.</dd> 
<dt><b>--dir=PATH</b></dt> 
<dd>Override the default behaviour to force validating files from the custom directory <b>PATH</b>.</dd> 
<dt><b>--root=PATH</b></dt> 
<dd>Prefix the database location with the root directory given by &quot;PATH&quot;. This is useful when wishing to validate files that are in a chroot environment or equivalent.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose progress information when validating files</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if all files passed validation, or 1 if a validation error was hit.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-osinfo-db-path/">osinfo-db-path</a>(1)&quot;</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2016 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-db-validate&quot; is distributed under the terms of the GNU LGPL v2+ license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
