---
title: "barman-diagnose(1)"
name: "barman-diagnose"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-diagnose/"
description: "barman-diagnose – Barman Sub-Commands"
---

<p>barman-diagnose – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>diagnose
    [ { -h | --help } ]
    [ --show-config-source ]</code></pre><h2>DESCRIPTION</h2>
<p>Display diagnostic information about the Barman node, which is the server where Barman is installed, as well as all configured Postgres servers. This includes details such as global configuration, SSH version, Python version, rsync version, the current configuration and status of all servers, and many more.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--show-config-source</b></b></dt> 
<dd>Include the source file which provides the effective value for each configuration option.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
