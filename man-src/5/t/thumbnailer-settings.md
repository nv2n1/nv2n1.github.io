---
title: "thumbnailer-settings(5)"
name: "thumbnailer-settings"
section: "5"
letter: "t"
url: "/docs/linux/man/5-thumbnailer-settings/"
description: "thumbnailer-settings – Configuration settings for thumbnailer-service(1)."
---

<p>thumbnailer-settings – Configuration settings for <b>thumbnailer-service</b>(1).</p>
 <h2>DESCRIPTION</h2>
<p>The <b>thumbnailer-service</b> program uses <b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7) for its configuration. Configuration values are read once only, on start-up of the service.</p>
<p>The following settings are used:</p>
<dl> 
<dt><b>dash-ubuntu-com-key (string)</b></dt> 
<dd>The API key for the remote artwork service.</dd> 
<dt><b>full-size-cache-size (int)</b></dt> 
<dd>The size (in megabytes) of the image cache that stores original artwork. The default is 50 MB.</dd> 
<dt><b>thumbnail-size-cache-size (int)</b></dt> 
<dd>The size (in megabytes) of the thumbnail cache that stores scaled thumbnails. The default is 100 MB.</dd> 
<dt><b>thumbnail-size-cache-size (int)</b></dt> 
<dd>The size (in megabytes) of the failure cache that stores media keys for media without an image. The default is 2 MB.</dd> 
<dt><b>max-thumbnail-size (int)</b></dt> 
<dd>Requests for thumbnails larger than this will automatically reduce the thumbnail to <b>max-thumbnail-size</b> (in pixels) in the larger dimension. Requests for thumbnails with size zero are interpreted as requests for <b>max-thumbnail-size</b>. The default is 1920 pixels.</dd> 
<dt><b>retry-not-found-hours (int)</b></dt> 
<dd>If artwork cannot be retrieved because the remote server authoritatively confirmed that no artwork exists for an artist or album, this parameter defines how long (in hours) the thumbnailer waits before trying to download the same image again. The default is 168 hours (one week).</dd> 
<dt><b>retry-error-hours (int)</b></dt> 
<dd>If artwork cannot be retrieved from the remote server due to an unexpected error (such as the server not responding), the thumbnailer does not attempt to contact the server again for some period, using exponential backoff if the failure persists. This parameter defines the maximum wait time (in hours) before trying to contact the server again. The default is two hours. (The initial wait time is 2 * <b>max-extraction-timeout</b>.)</dd> 
<dt><b>max-downloads (int)</b></dt> 
<dd>Controls the maximum number of concurrent downloads for remote artwork. The default value is 8.</dd> 
<dt><b>max-extractions (int)</b></dt> 
<dd>Controls the maximum number of concurrent image extractions from local video files. The default value is zero, which sets the value according to the number of CPU cores.</dd> 
<dt><b>max-extraction-timeout (int)</b></dt> 
<dd>Sets the amount of time (in seconds) to wait for a remote image download or a thumbnail extraction before giving up. The default is 10 seconds.</dd> 
<dt><b>max-backlog (int)</b></dt> 
<dd>Controls the number of DBus requests that will be sent before queueing the requests internally. The default is 10.</dd> 
<dt><b>trace-client (bool)</b></dt> 
<dd>If true, thumbnail and cancel requests are logged. Log messages are written to the calling application's log via <b>qdebug</b>(). The default value is false.</dd> 
<dt><b>log-level (int)</b></dt> 
<dd>At the default setting (1), cache misses are logged, but no messages are written for cache hits. At setting 2, cache hits are logged as well. At setting 0, most messages that are part of normal operation are suppressed. Errors and other unusual operating conditions are always logged, regardless of the logging level. The default value is 1. The environment variable <b>THUMBNAILER_LOG_LEVEL</b> overrides this setting.  </dd>
</dl> <h2>FILES</h2>
<p>/usr/share/glib-2.0/schemas/com.lomiri.Thumbnailer.gschema.xml</p>
 <h2>SEE ALSO</h2>
<p><b>thumbnailer-service(1), <a href="/docs/linux/man/7-dconf/">dconf</a>(7), <a href="/docs/linux/man/1-gsettings/">gsettings</a>(1)</b></p>
