---
title: "fwupd-remotes.d(5)"
name: "fwupd-remotes-d"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fwupd-remotes-d/"
description: "fwupd-remotes.d – remotes used for the fwupd daemon."
---

<p><b>fwupd-remotes.d</b> - remotes used for the fwupd daemon.</p> <h2>SYNOPSIS</h2>
<p>The /etc/fwupd/remotes.d and /var/fwupd/remotes.d directories are used to read information about remote metadata sources. The complete description of the file format and possible parameters are documented here for reference purposes.</p><h2>FILE FORMAT</h2>
<p>The file consists of a multiple sections with optional parameters. Parameters are of the form:</p>

<pre><b></b><b></b></pre>
<pre>[section]</pre>
<pre>key = value</pre><p><b></b></p><p>The file is line-based, each newline-terminated line represents either a comment, a section name or a parameter.</p>
<p>Section and parameter names are case sensitive.</p>
<p>Only the first equals sign in a parameter is significant. Whitespace before or after the first equals sign is discarded as is leading and trailing whitespace in a parameter value. Internal whitespace within a parameter value is retained.</p>
<p>Any line beginning with a hash (<b>#</b>) character is ignored, as are lines containing only whitespace.</p>
<p>The values following the equals sign in parameters are all either a string (no quotes needed), unsigned integers, or a boolean, which may be given as <b>true</b> or <b>false</b>. Case is not significant in boolean values, but is preserved in string values.</p>
<p>For per-user credential storage, the remote <b>Username</b> and <b>Password</b> can also be stored in <b>XDG_CONFIG_HOME</b> rather than in <b>/etc</b>, for example in <b>~/.config/fwupd/remotes.d/lvfs-embargo.conf</b>.</p> <h2>REMOTE PARAMETERS</h2>
<p>The <b>[fwupd Remote]</b> section can contain the following parameters:</p>
<p><b>Enabled=false</b></p>
<p> <br/> If the remote should be considered when finding releases for devices. Only enabled remotes are refreshed when using <b>fwupdmgr refresh</b> and when considering what updates are available for each device. This value can be modified using <b>fwupdmgr enable-remote</b>.</p>
<p><b>Title=</b></p>
<p> <br/> The single line description to show in any UI tools.</p>
<p><b>MetadataURI=</b></p>
<p> <br/> The URL of AppStream metadata to download and use. This should have a suffix of <b>.xml.gz</b> for legacy metadata and <b>.xml.xz</b> for the more modern format. Only prefixes of <b>http://</b>, <b>https://</b> and <b>file://</b> are supported here.</p>
<p><b>FirmwareBaseURI=</b></p>
<p> <br/> The optional base URL of the cabinet archives to download. If not specified the <b>MetadataURI</b> base URL is used. Only prefixes of <b>http://</b>, <b>https://</b> and <b>file://</b> are supported here.</p>
<p><b>ApprovalRequired=false</b></p>
<p> <br/> If set to <b>true</b> then only releases allow-listed with <b>fwupdmgr set-approved-firmware</b> will show in CLI and GUI tools.</p>
<p><b>ReportURI=</b></p>
<p> <br/> The endpoint to use for sending success reports for firmware obtained from this remote, or blank to disable this feature.</p>
<p><b>AutomaticReports=false</b></p>
<p> <br/> If <b>true</b>, automatically sent success reports for firmware obtained from this remote after the firmware update has completed.</p>
<p><b>AutomaticSecurityReports=false</b></p>
<p> <br/> If <b>true</b>, automatically sent HSI platform security reports when running <b>fwupdmgr security</b>.</p>
<p><b>NoPhasedUpdates=false</b></p>
<p> <br/> If <b>true</b>, disregard the requirement check for random client phased deployment.</p>
<p> <br/> A systems eligibility to a phased update is determined by seeding random number generator with /etc/machine-id, the archive filename, and the remote cache mtime. If the seed divides by the metadata-provided <b>phased_update</b> value with no remainder then the release is considered. This also implies that the seed will be different on a different machine, for a different update or if the metadata is refreshed.</p>
<p><b>OrderBefore=</b></p>
<p> <br/> This remote will be ordered before any remotes listed here, using commas as the delimiter.</p>
<p> <br/> <b>NOTE:</b> When the same firmware release is available from multiple remotes, the one with the highest priority will be used.</p>
<p><b>OrderAfter=</b></p>
<p> <br/> This remote will be ordered after any remotes listed here, using commas as the delimiter.</p>
<p><b>Username=</b></p>
<p> <br/> The username to use for BASIC authentication when downloading metadata and firmware from this remote, and for uploading success reports.</p>
<p><b>Password=</b></p>
<p> <br/> The password (although, in practice this will be a user *token*) to use for BASIC authentication when downloading both metadata and firmware from this remote, and for uploading success reports.</p>
<p><b>RefreshInterval=</b></p>
<p> <br/> The time in seconds after which the front end tools should re-download the metadata signature, or <b>0</b> to re-download every time.</p> <h2>NOTES</h2>
<p>The basename of the path without the extension is used for the remote ID. For instance, the <b>/etc/fwupd/remotes.d/lvfs.conf</b> remote file will have ID of <b>lvfs</b>.</p> <h2>SEE ALSO</h2>
<p>&lt;fwupd.conf(5)&gt;</p>
