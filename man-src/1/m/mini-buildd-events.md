---
title: "mini-buildd-events(1)"
name: "mini-buildd-events"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-events/"
description: "mini-buildd-events – Monitor events. Optionally exit when criteria is met."
---

<p>mini-buildd-events – Monitor events. Optionally exit when criteria is met.</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-events [-h] [--version] [-l LOG_LEVEL] [-A AFTER]</p>
<dl> 
<dt>[-T {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]]</dt> 
<dd>[-D DISTRIBUTION] [-S SOURCE] [-V SOURCE_VERSION] [-M MINIMAL_VERSION] [-E {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]] [-F {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]] ENDPOINT</dd>
</dl>
<p>Monitor events. Optionally exit when criteria is met.</p> <h3>positional arguments:</h3>
<dl> 
<dt>ENDPOINT</dt> 
<dd>HTTP target endpoint: Twisted-style Network Client Endpoint</dd>
<dd>See: https://twistedmatrix.com/documents/current/core/howto/endpoints.html#clients</dd> 
 
<dd>Notation Examples::</dd></dl>
<dl> 
<dt>'tcp:host=localhost:port=8066': Connect to localhost, unencrypted.</dt> 
<dd>'tls:host=localhost:port=8066': Connect to localhost, encrypted. 'http://localhost:8066' : Extra URL-style syntax (prefer twisted-style in saved configs, though). 'localhost:8066' : Compatibility host:port syntax (don't use <b>--</b> might eventually go away).</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-A</b>, <b>--after</b> AFTER</dt> 
<dd>Also show past events after this date. Use keyword 'epoch' for a big-bang timestamp. Otherwise most formats should work (like '2 weeks ago'). (default: None)</dd> 
<dt><b>-T</b>, <b>--types</b> {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]</dt> 
<dd>Types filter (default: None)</dd> 
<dt><b>-D</b>, <b>--distribution</b> DISTRIBUTION</dt> 
<dd>Distribution filter (default: None)</dd> 
<dt><b>-S</b>, <b>--source</b> SOURCE</dt> 
<dd>Source package name filter (default: None)</dd> 
<dt><b>-V</b>, <b>--source-version</b> SOURCE_VERSION</dt> 
<dd>Version filter (default: None)</dd> 
<dt><b>-M</b>, <b>--minimal-version</b> MINIMAL_VERSION</dt> 
<dd>Minimal version filter (default: None)</dd> 
<dt><b>-E</b>, <b>--exit-on</b> {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]</dt> 
<dd>Types to exit on (default: None)</dd> 
<dt><b>-F</b>, <b>--fail-on</b> {REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} [{REJECTED,BUILDING,BUILT,PACKAGING,INSTALLED,FAILED,MIGRATED,REMOVED} ...]</dt> 
<dd>Types to (return and) fail on (default: None)</dd>
</dl>
