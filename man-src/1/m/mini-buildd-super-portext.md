---
title: "mini-buildd-super-portext(1)"
name: "mini-buildd-super-portext"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-super-portext/"
description: "mini-buildd-super-portext – EXPERIMENTAL: Portext a source package including all dependencies."
---

<p>mini-buildd-super-portext – EXPERIMENTAL: Portext a source package including all dependencies.</p> <h2>DESCRIPTION</h2>
<p>usage: mbu-super-portext [-h] [--version] [-l LOG_LEVEL] [-M MIRROR] [-U]</p>
<dl> 
 
<dd>ENDPOINT SOURCE DISTRIBUTION</dd>
</dl>
<p>EXPERIMENTAL: Portext a source package including all dependencies.</p> <h3>positional arguments:</h3>
<dl> 
<dt>ENDPOINT</dt> 
<dd>HTTP target endpoint: Twisted-style Network Client Endpoint</dd>
<dd>See: https://twistedmatrix.com/documents/current/core/howto/endpoints.html#clients</dd> 
 
<dd>Notation Examples::</dd></dl>
<dl> 
<dt>'tcp:host=localhost:port=8066': Connect to localhost, unencrypted.</dt> 
<dd>'tls:host=localhost:port=8066': Connect to localhost, encrypted. 'http://localhost:8066' : Extra URL-style syntax (prefer twisted-style in saved configs, though). 'localhost:8066' : Compatibility host:port syntax (don't use <b>--</b> might eventually go away).</dd> 
<dt>SOURCE</dt> 
<dd>Pattern or DSC URL</dd> 
<dt>DISTRIBUTION</dt> 
<dd>distribution to portext to</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-M</b>, <b>--mirror</b> MIRROR</dt> 
<dd>Debian mirror to use (default: http://localhost:3142/debian/)</dd> 
<dt><b>-U</b>, <b>--upload</b></dt> 
<dd>Non-dry run: Actually upload packages (default: False)</dd>
</dl>
<p>EXPERIMENTAL: Portext a source package including all dependencies.</p>
<p>Intended to help porting larger 'projects' (f.e. desktop environments) with a lot of source packages and inter-package build dependencies.</p>
<p>This still has a lot of rough edges. Use with care.</p>
<p>This tool uses the apt cache of the system it is run on. This needs to be set up pior to running. For example:</p>
<p>1. Run this in on system you want to PORT TO (f.e..: buster, 'deb' apt lines for buster). 2. Add 'deb-src' apt lines for the system you want to PORT FROM (f.e.: bullseye, 'deb-src' apt lines for bullseye). 3. sudo apt-get update 4. mini-buildd-super-portext <b>-v</b> http://admin@localhost:8066 http://localhost:3142/debian//pool/main/k/kguiaddons/kguiaddons_5.70.0-2.dsc buster-test-unstable</p>
<p>Per default, this will just print a list of DSC URLs it would portext (in this order). Use <b>--upload</b> to actually run 'the portexts'.</p>
