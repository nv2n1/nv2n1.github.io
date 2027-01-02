---
title: "immich-go-upload-from-immich(1)"
name: "immich-go-upload-from-immich"
section: "1"
letter: "i"
url: "/docs/linux/man/1-immich-go-upload-from-immich/"
description: "immich-go-upload-from-immich – Get photos from an Immich server"
---

<p>immich-go-upload-from-immich – Get photos from an Immich server</p>

 <h2>SYNOPSIS</h2>
<pre><code>immich-go upload from-immich [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get photos from an Immich server</p>

 <h2>OPTIONS</h2>
<p><b>--from-admin-api-key</b>=&quot;&quot; 	Admin's API Key for managing server's jobs</p>

<p><b>--from-albums</b>=[] 	Get assets only from those albums, can be used multiple times</p>

<p><b>--from-api-key</b>=&quot;&quot; 	API Key</p>

<p><b>--from-api-trace</b>[=false] 	Enable trace of api calls</p>

<p><b>--from-archived</b>[=false] 	Get only archived assets</p>

<p><b>--from-city</b>=&quot;&quot; 	Get only assets from this city</p>

<p><b>--from-client-timeout</b>=20m0s 	Set server calls timeout</p>

<p><b>--from-country</b>=&quot;&quot; 	Get only assets from this country</p>

<p><b>--from-date-range</b>=unset 	Only import photos taken within the specified date range</p>

<p><b>--from-device-uuid</b>=&quot;framework&quot; 	Set a device UUID</p>

<p><b>--from-dry-run</b>[=false] 	Simulate all actions</p>

<p><b>--from-exclude-extensions</b>= 	Comma-separated list of extension to exclude. (e.g. .gif,.PM) (default: none)</p>

<p><b>--from-favorite</b>[=false] 	Get only favorite assets</p>

<p><b>--from-include-extensions</b>= 	Comma-separated list of extension to include. (e.g. .jpg,.heic) (default: all)</p>

<p><b>--from-include-type</b>= 	Single file type to include. (VIDEO or IMAGE) (default: all)</p>

<p><b>--from-make</b>=&quot;&quot; 	Get only assets with this make</p>

<p><b>--from-minimal-rating</b>=0 	Get only assets with a rating greater or equal to this value</p>

<p><b>--from-model</b>=&quot;&quot; 	Get only assets with this model</p>

<p><b>--from-no-album</b>[=false] 	Get only assets that are not in any album</p>

<p><b>--from-partners</b>[=false] 	Get partner's assets as well</p>

<p><b>--from-pause-immich-jobs</b>[=true] 	Pause Immich background jobs during upload operations</p>

<p><b>--from-people</b>=[] 	Get assets only with those people, can be used multiple times</p>

<p><b>--from-server</b>=&quot;&quot; 	Immich server address (example http://your-ip:2283 or https://your-domain)</p>

<p><b>--from-skip-verify-ssl</b>[=false] 	Skip SSL verification</p>

<p><b>--from-state</b>=&quot;&quot; 	Get only assets from this state</p>

<p><b>--from-tags</b>=[] 	Get assets only with those tags, can be used multiple times</p>

<p><b>--from-time-zone</b>=&quot;&quot; 	Override the system time zone</p>

<p><b>--from-trash</b>[=false] 	Get only trashed assets</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for from-immich</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--admin-api-key</b>=&quot;&quot; 	Admin's API Key for managing server's jobs</p>

<p><b>-k</b>, <b>--api-key</b>=&quot;&quot; 	API Key</p>

<p><b>--api-trace</b>[=false] 	Enable trace of api calls</p>

<p><b>--client-timeout</b>=20m0s 	Set server calls timeout</p>

<p><b>--concurrent-tasks</b>=16 	Number of concurrent tasks (1-20)</p>

<p><b>--config</b>=&quot;&quot; 	config file (default is ./immich-go.yaml)</p>

<p><b>--device-uuid</b>=&quot;framework&quot; 	Set a device UUID</p>

<p><b>--dry-run</b>[=false] 	Simulate all actions</p>

<p><b>-l</b>, <b>--log-file</b>=&quot;&quot; 	Write log messages into the file</p>

<p><b>--log-level</b>=&quot;INFO&quot; 	Log level (DEBUG|INFO|WARN|ERROR), default INFO</p>

<p><b>--log-type</b>=&quot;text&quot; 	Log formatted as text of JSON file</p>

<p><b>--manage-burst</b>=NoStack 	Manage burst photos. Possible values: NoStack, Stack, StackKeepRaw, StackKeepJPEG</p>

<p><b>--manage-epson-fastfoto</b>[=false] 	Manage Epson FastFoto file (default: false)</p>

<p><b>--manage-heic-jpeg</b>=NoStack 	Manage coupled HEIC and JPEG files. Possible values: NoStack, KeepHeic, KeepJPG, StackCoverHeic, StackCoverJPG</p>

<p><b>--manage-raw-jpeg</b>=NoStack 	Manage coupled RAW and JPEG files. Possible values: NoStack, KeepRaw, KeepJPG, StackCoverRaw, StackCoverJPG</p>

<p><b>--no-ui</b>[=false] 	Disable the user interface</p>

<p><b>--on-errors</b>=stop 	What to do when an error occurs (stop, continue, accept N errors at max)</p>

<p><b>--overwrite</b>[=false] 	Always overwrite files on the server with local versions</p>

<p><b>--pause-immich-jobs</b>[=true] 	Pause Immich background jobs during upload operations</p>

<p><b>--save-config</b>[=false] 	Save the configuration to immich-go.yaml</p>

<p><b>-s</b>, <b>--server</b>=&quot;&quot; 	Immich server address (example http://your-ip:2283 or https://your-domain)</p>

<p><b>--session-tag</b>[=false] 	Tag uploaded photos with a tag &quot;{immich-go}/YYYY-MM-DD HH-MM-SS&quot;</p>

<p><b>--skip-verify-ssl</b>[=false] 	Skip SSL verification</p>

<p><b>--tag</b>=[] 	Add tags to the imported assets. Can be specified multiple times. Hierarchy is supported using a / separator (e.g. 'tag1/subtag1')</p>

<p><b>--time-zone</b>=&quot;&quot; 	Override the system time zone</p>

 <h2>SEE ALSO</h2>
<p><b>immich-go-upload(1)</b></p>

 <h2>HISTORY</h2>
<p>28-Mar-2026 Auto generated by spf13/cobra</p>
