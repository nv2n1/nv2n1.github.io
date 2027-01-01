---
title: "httpie(1)"
name: "httpie"
section: "1"
letter: "h"
url: "/docs/linux/man/1-httpie/"
description: "httpie"
---

<p>httpie</p> <h2>SYNOPSIS</h2>
<pre><code>httpie</code></pre><h2>DESCRIPTION</h2>
<p>Managing interface for the HTTPie itself. &lt;https://httpie.io/docs#manager&gt;</p>
<p>Be aware that you might be looking for http/https commands for sending HTTP requests. This command is only available for managing the HTTTPie plugins and the configuration around it.</p>

<p>If you are looking for the man pages of http/https commands, try one of the following: <br/> $ man http <br/> $ man https</p>

 <h2>httpie cli export-args</h2>
<p>Export available options for the CLI</p>
<dl> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd> <p>Format to export in.</p>  </dd>
</dl> <h2>httpie cli check-updates</h2>
<p>Check for updates</p> <h2>httpie cli sessions upgrade</h2>
<p>Upgrade the given HTTPie session with the latest layout. A list of changes between different session versions can be found in the official documentation.</p>
<dl> 
<dt><b>HOSTNAME</b></dt> 
<dd> <p>The host this session belongs.</p>  </dd> 
<dt><b>SESSION_NAME_OR_PATH</b></dt> 
<dd> <p>The name or the path for the session that will be upgraded.</p>  </dd> 
<dt><b>--bind-cookies</b></dt> 
<dd> <p>Bind domainless cookies to the host that session belongs.</p>  </dd>
</dl> <h2>httpie cli sessions upgrade-all</h2>
<p>Upgrade all named sessions with the latest layout. A list of changes between different session versions can be found in the official documentation.</p>
<dl> 
<dt><b>--bind-cookies</b></dt> 
<dd> <p>Bind domainless cookies to the host that session belongs.</p>  </dd>
</dl> <h2>httpie cli plugins install</h2>
<p>Install the given targets from PyPI or from a local paths.</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to install</p>  </dd>
</dl> <h2>httpie cli plugins upgrade</h2>
<p>Upgrade the given plugins</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to upgrade</p>  </dd>
</dl> <h2>httpie cli plugins uninstall</h2>
<p>Uninstall the given HTTPie plugins.</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to install</p>  </dd>
</dl> <h2>httpie cli plugins list</h2>
<p>List all installed HTTPie plugins.</p> <h2>httpie plugins install</h2>
<p>Install the given targets from PyPI or from a local paths.</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to install</p>  </dd>
</dl> <h2>httpie plugins upgrade</h2>
<p>Upgrade the given plugins</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to upgrade</p>  </dd>
</dl> <h2>httpie plugins uninstall</h2>
<p>Uninstall the given HTTPie plugins.</p>
<dl> 
<dt><b>TARGET</b></dt> 
<dd> <p>targets to install</p>  </dd>
</dl> <h2>httpie plugins list</h2>
<p>List all installed HTTPie plugins.</p>
