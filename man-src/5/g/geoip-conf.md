---
title: "GeoIP.conf(5)"
name: "geoip-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-geoip-conf/"
description: "GeoIP.conf – Configuration file for geoipupdate"
---

<p>GeoIP.conf – Configuration file for geoipupdate</p> <h2>SYNOPSIS</h2>
<pre><code>This file allows you to configure your geoipupdate program to download GeoIP2 and GeoLite2 databases.</code></pre><h2>DESCRIPTION</h2>
<p>The file consists of one setting per line. Lines starting with # are comments and will not be processed. All setting keywords are case sensitive.</p> <h3>Required settings:</h3>
<dl> 
<dt>AccountID</dt> 
<dd>Your MaxMind account ID. This was formerly known as UserId. This can be overridden at run time by either the GEOIPUPDATE_ACCOUNT_ID or the GEOIPUPDATE_ACCOUNT_ID_FILE environment variables.</dd> 
<dt>LicenseKey</dt> 
<dd>Your case-sensitive MaxMind license key. This can be overridden at run time by either the GEOIPUPDATE_LICENSE_KEY or GEOIPUPDATE_LICENSE_KEY_FILE environment variables.</dd> 
<dt>EditionIDs</dt> 
<dd>List of space-separated database edition IDs. Edition IDs may consist of letters, digits, and dashes. For example, GeoIP2-City would download the GeoIP2 City database (GeoIP2-City). This can be overridden at run time by the GEOIPUPDATE_EDITION_IDS environment variable. Note: this was formerly called ProductIds.</dd>
</dl> <h3>Optional settings:</h3>
<dl> 
<dt>DatabaseDirectory</dt> 
<dd>The directory to store the database files. If not set, the default is /var/lib/GeoIP. This can be overridden at run time by the GEOIPUPDATE_DB_DIR environment variable or the -d command line argument.</dd> 
<dt>Host</dt> 
<dd>The host name of the server to use. The default is https://updates.maxmind.com. This can be overridden at run time by the GEOIPUPDATE_HOST environment variable.</dd> 
<dt>Proxy</dt> 
<dd>The proxy host name or IP address. You may optionally specify a port number, e.g., 127.0.0.1:8888. If no port number is specified, 1080 will be used. This can be overridden at run time by the GEOIPUPDATE_PROXY environment variable.</dd> 
<dt>ProxyUserPassword</dt> 
<dd>The proxy user name and password, separated by a colon. For instance, username:password. This can be overridden at run time by the GEOIPUPDATE_PROXY_USER_PASSWORD environment variable.</dd> 
<dt>PreserveFileTimes</dt> 
<dd>Whether to preserve modification times of files downloaded from the server. This option is either 0 or 1. The default is 0. This can be overridden at run time by the GEOIPUPDATE_PRESERVE_FILE_TIMES environment variable.</dd> 
<dt>LockFile</dt> 
<dd>The lock file to use. This ensures only one geoipupdate process can run at a time. Note: Once created, this lockfile is not removed from the filesystem. The default is .geoipupdate.lock under the DatabaseDirectory. This can be overridden at run time by the GEOIPUPDATE_LOCK_FILE environment variable.</dd> 
<dt>RetryFor</dt> 
<dd>The amount of time to retry for when errors during HTTP transactions are encountered. It can be specified as a (possibly fractional) decimal number followed by a unit suffix. Valid time units are ns, us (or µs), ms, s, m, h. The default is 5m (5 minutes). This can be overridden at run time by the GEOIPUPDATE_RETRY_FOR environment variable.</dd> 
<dt>Parallelism</dt> 
<dd>The maximum number of parallel database downloads. The default is 1, which means that databases will be downloaded sequentially. This can be overridden at run time by the GEOIPUPDATE_PARALLELISM environment variable or the --parallelism command line argument.</dd>
</dl> <h3>Deprecated settings:</h3>
<p>The following are deprecated and will be ignored if present:</p>
<p>Protocol</p>
<p>SkipPeerVerification</p>
<p>SkipHostnameVerification</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-geoipupdate/">geoipupdate</a>(1)</p>
